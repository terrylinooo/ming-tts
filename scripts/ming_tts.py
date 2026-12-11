#!/usr/bin/env python3
"""ming-tts CLI: read text aloud on your own computer with inclusionAI's Ming 3.0 TTS 0.5B (audio.cpp + GGUF).

Subcommands
  doctor        Read-only check: system, tools, GPU, what is installed.
  setup         Show the install plan; with --yes, build audio.cpp and download the model.
  say           Read text with a built-in voice (emotion, dialect, English speakers).
  design        Read text in a voice described in words.
  clone         Read text in the voice of a reference recording.
  codex-rule    Print a Codex rule so the GPU works inside Codex.

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
Generation runs the audio.cpp binary (or the official Python release in its own venv); ffmpeg post-processes.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SKILL = "ming-tts"
SKILL_VERSION = "0.2.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("MING_TTS_HOME", Path.home() / ".local/share/ming-tts")).expanduser()
AUDIOCPP = Path(os.environ.get("AUDIOCPP_HOME", HOME / "audio.cpp")).expanduser()
AUDIOCPP_REPO = os.environ.get("AUDIOCPP_REPO", "https://github.com/0xShug0/audio.cpp.git")
FAMILY = "ming3_tts"                    # model name inside audio.cpp
PACKAGE = "ming_3_0_tts_0_5b_q8_0"      # audio.cpp model package (Hugging Face audio-cpp/Ming-3.0-TTS-0.5B-GGUF)
MODEL_GLOB = "Ming-3.0-TTS-0.5B-GGUF/*.gguf"
MODEL_GB = 1.74
MODEL_ENV = "MING_MODEL"
WHISPER_PY = Path(os.environ.get("WHISPER_PYTHON", HOME / "venv-whisper" / "bin" / "python")).expanduser()
WHISPER_MODEL = os.environ.get("WHISPER_MODEL", "large-v3")
BACKENDS = ("cuda", "vulkan", "cpu", "metal")
T2S_LANGS = ("zh",)                     # Chinese text is converted to Simplified before it is sent
LANGS = ("zh", "en", "ja", "ko", "de", "fr", "es")
SPEAKERS = ("US_Emma", "US_James", "UK_George", "UK_Charlotte")
EMOTIONS = ("高兴", "悲伤", "愤怒", "恐惧", "厌恶", "惊讶", "中性")
EMOTION_EN = {"happy": "高兴", "sad": "悲伤", "angry": "愤怒", "afraid": "恐惧", "fear": "恐惧", "scared": "恐惧",
              "disgusted": "厌恶", "disgust": "厌恶", "surprised": "惊讶", "surprise": "惊讶", "neutral": "中性"}
DIALECTS = {"cantonese": "cantonese", "yue": "cantonese", "粤语": "cantonese", "粵語": "cantonese",
            "chuanyu": "chuanyu dialect", "chuanyu dialect": "chuanyu dialect", "sichuan": "chuanyu dialect",
            "sichuanese": "chuanyu dialect", "四川话": "chuanyu dialect", "四川話": "chuanyu dialect"}
# official Python release (optional engine)
PY_REPO_URL = "https://github.com/inclusionAI/Ming-3.0-tts"
PY_HF_REPO = "inclusionAI/Ming-3.0-tts-0.5b"
PY_REPO = Path(os.environ.get("MING_PY_REPO", HOME / "Ming-3.0-tts")).expanduser()
PY_MODEL = Path(os.environ.get("MING_PY_MODEL", HOME / "models" / "Ming-3.0-tts-0.5b")).expanduser()
PY_PYTHON = Path(os.environ.get("MING_PY_PYTHON", HOME / "venv-py" / "bin" / "python")).expanduser()
# trim leading/trailing silence, 30 ms fade-out, -16 LUFS
AF = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
      "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse,"
      "loudnorm=I=-16:TP=-1.5:LRA=11")


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd, **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def slugify(text: str, fallback: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:40].strip("-") or fallback


def detect_lang(text: str) -> str:
    if re.search(r"[぀-ヿ]", text):
        return "ja"
    if re.search(r"[가-힯]", text):
        return "ko"
    if re.search(r"[一-鿿]", text):
        return "zh"
    return "en"


def make_t2s():
    """Traditional -> Simplified Chinese converter (OpenCC module or command), or None."""
    try:
        import opencc  # type: ignore
        return opencc.OpenCC("t2s").convert
    except Exception:
        pass
    if shutil.which("opencc"):
        return lambda s: run(["opencc", "-c", "t2s"], input=s, capture_output=True, check=True).stdout.rstrip("\n")
    return None


def opencc_available() -> bool:
    return make_t2s() is not None


# ---------------------------------------------------------------- what is installed
def is_mac() -> bool:
    return platform.system() == "Darwin"


def build_dir(backend: str) -> Path:
    """Build folder of audio.cpp's build_linux.sh / build_metal.sh."""
    return AUDIOCPP / ("build/macos-metal-release" if backend == "metal" else f"build/linux-{backend}-release")


def brew_cli() -> Path | None:
    """audiocpp_cli installed by Homebrew (brew install audio-cpp, a full Metal build)."""
    w = shutil.which("audiocpp_cli") if is_mac() else None
    return Path(w) if w else None


def builds() -> dict:
    """{backend: path to audiocpp_cli} for every audio.cpp build found."""
    found = {}
    if os.environ.get("AUDIOCPP_CLI"):
        found[os.environ.get("AUDIOCPP_BACKEND", "metal" if is_mac() else "vulkan")] = Path(os.environ["AUDIOCPP_CLI"])
    for b in BACKENDS:
        p = build_dir(b) / "bin/audiocpp_cli"
        if p.exists() and b not in found:
            found[b] = p
    if "metal" not in found and brew_cli():
        found["metal"] = brew_cli()
    return found


def has_family(backend: str, cli: Path | None) -> bool:
    return (FAMILY in compiled_models(backend) or bool(os.environ.get("AUDIOCPP_CLI"))
            or (cli is not None and cli == brew_cli()))


def compiled_models(backend: str) -> list[str]:
    cache = build_dir(backend) / "CMakeCache.txt"
    try:
        for line in cache.read_text(errors="ignore").splitlines():
            if line.startswith("AUDIOCPP_MODELS:"):
                return [m for m in re.split(r"[;,\s]+", line.split("=", 1)[1]) if m]
    except OSError:
        pass
    return []


def find_model() -> Path | None:
    if os.environ.get(MODEL_ENV):
        return Path(os.environ[MODEL_ENV]).expanduser()
    g = sorted((AUDIOCPP / "models").glob(MODEL_GLOB))
    return g[0] if g else None


def pick_backend(requested: str | None) -> tuple[str, Path] | None:
    b = builds()
    if requested:
        return (requested, b[requested]) if requested in b else None
    for name in BACKENDS:
        if name in b:
            return name, b[name]
    return None


def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        r = run(["sysctl", "-n", "hw.memsize"], capture_output=True) if shutil.which("sysctl") else None
        info["ram_gb"] = round(int(r.stdout) / 1e9, 1) if r and r.returncode == 0 and r.stdout.strip().isdigit() else None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    gpu_tools = ("xcrun",) if info["os"] == "Darwin" else ("glslc", "nvcc")
    info["tools"] = {t: bool(shutil.which(t)) for t in ("git", "cmake", "ffmpeg", *gpu_tools)}
    info["tools"]["opencc"] = opencc_available()
    info["vulkan_headers"] = Path("/usr/include/vulkan/vulkan.h").exists() or bool(os.environ.get("VULKAN_SDK"))
    gpus = []
    if shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        vendors = {"0x8086": "intel", "0x1002": "amd", "0x10de": "nvidia"}
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            name = vendors.get(v.read_text().strip())
            if name and name not in gpus:
                gpus.append(name)
    if info["os"] == "Darwin":
        gpus.append("metal")
    info["gpus"] = gpus
    if info["os"] == "Darwin":
        info["recommended"] = "metal"
        info["why"] = "macOS: the metal backend runs on Apple Silicon and Intel Macs."
        if not ("metal" in builds() or (info["tools"]["xcrun"] and info["tools"]["cmake"])):
            info["why"] += (" To build it, install the Xcode Command Line Tools (xcode-select --install) and CMake "
                            "(brew install cmake), or install audio.cpp with Homebrew.")
    elif info["os"] != "Linux":
        info["recommended"] = "none"
        info["why"] = ("Setup builds audio.cpp on Linux or macOS. On Windows, install WSL2 (Ubuntu) and run "
                       "Claude Code or Codex inside Ubuntu.")
    elif "nvidia" in gpus and info["tools"].get("nvcc"):
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU and CUDA Toolkit found."
    elif gpus:
        info["recommended"] = "vulkan"
        info["why"] = f"GPU found ({', '.join(gpus)}). Vulkan runs on Intel and AMD integrated or dedicated GPUs."
    else:
        info["recommended"] = "cpu"
        info["why"] = "No GPU found."
    return info


def installed() -> dict:
    b = builds()
    m = find_model()
    return {"audiocpp": str(AUDIOCPP), "audiocpp_present": (AUDIOCPP / ".git").exists() or bool(b),
            "builds": {k: {"cli": str(v), "has_model": has_family(k, v)} for k, v in b.items()},
            "model": str(m) if m and m.exists() else None, "whisper": WHISPER_PY.exists()}


# ---------------------------------------------------------------- doctor
def cmd_doctor(a) -> int:
    info, inst = detect(), installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Runtime    {HOME}")
    say(f"audio.cpp  {inst['audiocpp']} ({'present' if inst['audiocpp_present'] else 'not installed'})")
    for k, v in inst["builds"].items():
        say(f"Build      {k}: {v['cli']} ({FAMILY} {'compiled in' if v['has_model'] else 'NOT compiled in'})")
    say(f"Model      {inst['model'] or 'not downloaded'}")
    say(f"Whisper    {'ready (' + str(WHISPER_PY) + ')' if inst['whisper'] else 'not installed (optional, for --verify)'}")
    py_ok = PY_PYTHON.exists() and PY_REPO.exists() and PY_MODEL.exists()
    say(f"Python     {'official release ready (' + str(PY_PYTHON) + ')' if py_ok else 'official release not installed (optional, --engine python)'}")
    ready = inst["model"] and any(v["has_model"] for v in inst["builds"].values()) and info["tools"]["ffmpeg"]
    if ready:
        say("Status     ready to generate")
    else:
        say(f"Status     not ready. Suggested backend {info['recommended']}: {info['why']} Run setup.")
    if not info["tools"]["opencc"]:
        say("Note       OpenCC is missing: Chinese text cannot be converted to Simplified (pip install opencc, "
            "or the opencc package of your distribution).")
    return 0


# ---------------------------------------------------------------- setup
def plan(backend: str, with_whisper: bool, py_device: str | None = None) -> dict:
    info = detect()
    p = {"backend": backend, "home": str(HOME), "audiocpp": str(AUDIOCPP), "steps": [], "downloads": [], "notes": [],
         "missing": []}
    cli = builds().get(backend)
    must_build = not (cli and cli.exists() and has_family(backend, cli))
    need = ["ffmpeg"] + (["git"] if not (AUDIOCPP / ".git").exists() else [])
    if must_build:
        need += ["git", "cmake"] + (["glslc"] if backend == "vulkan" else []) + (["nvcc"] if backend == "cuda" else []) \
            + (["xcrun"] if backend == "metal" else [])
    p["missing"] = sorted({t for t in need if not info["tools"].get(t)})
    if must_build and backend == "vulkan" and not info["vulkan_headers"]:
        p["missing"].append("Vulkan headers (vulkan-headers / libvulkan-dev, or set VULKAN_SDK)")
    if not info["tools"]["opencc"]:
        p["notes"].append("OpenCC is missing: install it (pip install opencc, or your distribution's opencc package) "
                          "so Chinese text can be converted to Simplified.")
    if (AUDIOCPP / ".git").exists():
        p["steps"].append(f"reuse the audio.cpp checkout in {AUDIOCPP}")
    else:
        p["steps"].append(f"git clone {AUDIOCPP_REPO} -> {AUDIOCPP}")
        p["downloads"].append({"what": "audio.cpp source", "approx_gb": 0.1})
    if not must_build:
        p["steps"].append(f"reuse the {backend} build {cli} ({FAMILY} compiled in)")
    else:
        models = build_model_list(backend)
        script = "build_metal.sh --deployment-build" if backend == "metal" else f"build_linux.sh --backend {backend}"
        p["steps"].append(f"build audiocpp_cli for {backend} ({script}) with models: {','.join(models)} (a few minutes)")
    if find_model():
        p["steps"].append(f"reuse the model {find_model()}")
    else:
        p["steps"].append(f"download model package {PACKAGE} into {AUDIOCPP / 'models'}")
        p["downloads"].append({"what": f"Ming 3.0 TTS 0.5B Q8 GGUF ({PACKAGE}, Hugging Face audio-cpp/Ming-3.0-TTS-0.5B-GGUF)",
                               "approx_gb": MODEL_GB})
    if with_whisper:
        if WHISPER_PY.exists():
            p["steps"].append(f"reuse the Whisper environment {WHISPER_PY}")
        else:
            p["steps"].append(f"create {HOME / 'venv-whisper'} with faster-whisper, av<16, opencc, pypinyin")
            p["downloads"].append({"what": "Python packages for faster-whisper", "approx_gb": 0.3})
            p["downloads"].append({"what": f"Whisper {WHISPER_MODEL} model (Hugging Face cache)", "approx_gb": 3.1})
    if py_device:
        if PY_PYTHON.exists() and PY_REPO.exists() and PY_MODEL.exists():
            p["steps"].append(f"reuse the official Python release ({PY_PYTHON})")
        else:
            p["steps"].append(f"git clone {PY_REPO_URL} -> {PY_REPO}")
            p["steps"].append(f"create {PY_PYTHON.parent.parent} (Python 3.11) with PyTorch for {py_device} and the "
                              "official requirements (their pinned torch==2.6.0 is replaced by the build for your device)")
            p["steps"].append(f"download {PY_HF_REPO} -> {PY_MODEL}")
            p["downloads"].append({"what": f"PyTorch ({py_device}) and the official Python packages", "approx_gb": 8.0})
            p["downloads"].append({"what": f"{PY_HF_REPO} weights (Hugging Face)", "approx_gb": 2.8})
            if not shutil.which("uv") and not shutil.which("python3.11"):
                p["missing"].append("uv or python3.11 (for the official Python release)")
        p["writes"] = sorted(set(p.get("writes", [])) | {str(HOME)})
    if backend == "cuda":
        p["notes"].append("The build uses the CUDA Toolkit (nvcc).")
    if backend == "vulkan":
        p["notes"].append("The build passes --backend vulkan explicitly, so a CUDA install on the same machine is ignored.")
    if backend == "metal":
        p["notes"].append("Metal builds need the Xcode Command Line Tools (xcode-select --install) and CMake "
                          "(brew install cmake). Homebrew alternative: brew tap 0xShug0/audio-cpp && "
                          "brew trust 0xShug0/audio-cpp && brew install audio-cpp")
    p["writes"] = sorted(set(p.get("writes", [])) | {str(HOME)} | ({str(AUDIOCPP)} if must_build or not find_model() else set()))
    if with_whisper and not WHISPER_PY.exists():
        p["writes"].append(str(Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface"))))
    return p


def build_model_list(backend: str) -> list[str]:
    """Keep the models an existing build already has (several TTS skills can share one audio.cpp)."""
    models = [FAMILY]
    for m in compiled_models(backend):
        if m not in models:
            models.append(m)
    return models


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:" if p["downloads"] else "Downloads: none")
    for d in p["downloads"]:
        say(f"  - {d['what']} (~{d['approx_gb']} GB)")
    if p["missing"]:
        say("Missing tools (install these first): " + ", ".join(p["missing"]))
    for n in p["notes"]:
        say(f"Note: {n}")


def build_env() -> dict:
    env = dict(os.environ)
    sdk = env.get("VULKAN_SDK")
    if sdk:
        env["CPATH"] = f"{sdk}/include" + (":" + env["CPATH"] if env.get("CPATH") else "")
        env["LIBRARY_PATH"] = f"{sdk}/lib" + (":" + env["LIBRARY_PATH"] if env.get("LIBRARY_PATH") else "")
        env["PATH"] = f"{sdk}/bin:" + env.get("PATH", "")
    return env


def setup_audiocpp(backend: str) -> None:
    if not (AUDIOCPP / ".git").exists():
        AUDIOCPP.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "clone", "--depth", "1", AUDIOCPP_REPO, str(AUDIOCPP)], check=True)
    cli = builds().get(backend)
    if not (cli and cli.exists() and has_family(backend, cli)):
        models = ",".join(build_model_list(backend))
        say(f"Building audiocpp_cli ({backend}, models {models}) ...")
        script = (["./scripts/build_metal.sh", "--deployment-build"] if backend == "metal"
                  else ["./scripts/build_linux.sh", "--backend", backend])
        r = run([*script, "--model-set", "custom", "--models", models, "--target", "audiocpp_cli"],
                cwd=AUDIOCPP, env=build_env())
        if r.returncode != 0:
            raise SystemExit("audio.cpp build failed (see output above)")
    if not find_model():
        say(f"Downloading {PACKAGE} ...")
        r = run([sys.executable, "tools/model_manager_v2.py", "install", PACKAGE, "--models-root", "models"], cwd=AUDIOCPP)
        if r.returncode != 0 or not find_model():
            raise SystemExit("model download failed (see output above); run setup again to resume")


def setup_whisper() -> None:
    if WHISPER_PY.exists():
        return
    venv = HOME / "venv-whisper"
    run([sys.executable, "-m", "venv", str(venv)], check=True)
    # faster-whisper 1.2 does not work with PyAV 16 or newer (open() rejects metadata_errors)
    run([str(venv / "bin/pip"), "install", "-q", "faster-whisper", "av<16", "opencc", "pypinyin"], check=True)
    run([str(venv / "bin/python"), "-c",
         f"from faster_whisper import WhisperModel; WhisperModel('{WHISPER_MODEL}', device='cpu', compute_type='int8')"],
        check=True)


def setup_python(device: str) -> None:
    """Official Python release. requirements.txt pins torch==2.6.0 (CUDA); other devices get their own torch build."""
    if PY_PYTHON.exists() and PY_REPO.exists() and PY_MODEL.exists():
        return
    if not (PY_REPO / ".git").exists():
        run(["git", "clone", "--depth", "1", PY_REPO_URL, str(PY_REPO)], check=True)
    venv = PY_PYTHON.parent.parent
    if not PY_PYTHON.exists():
        if shutil.which("uv"):
            run(["uv", "venv", "--seed", "-p", "3.11", str(venv)], check=True)
        else:
            run(["python3.11", "-m", "venv", str(venv)], check=True)
    pip = [str(PY_PYTHON), "-m", "pip", "install", "-q"]
    torch = {"xpu": ["torch", "torchaudio", "--index-url", "https://download.pytorch.org/whl/xpu"],
             "cpu": ["torch", "torchaudio", "--index-url", "https://download.pytorch.org/whl/cpu"],
             "cuda": ["torch==2.6.0", "torchaudio==2.6.0"]}[device]
    run(pip + torch, check=True)
    reqs = [ln for ln in (PY_REPO / "requirements.txt").read_text().splitlines()
            if not re.match(r"^(torch|torchaudio)==", ln.strip())]
    rfile = HOME / "requirements-notorch.txt"
    rfile.write_text("\n".join(reqs) + "\n")
    run(pip + ["-r", str(rfile), "soundfile", "huggingface_hub[cli]"], check=True)
    if not PY_MODEL.exists():
        run([str(PY_PYTHON.parent / "hf"), "download", PY_HF_REPO, "--local-dir", str(PY_MODEL)], check=True)


def cmd_setup(a) -> int:
    info = detect()
    backend = info["recommended"] if a.backend == "auto" else a.backend
    if backend == "none":
        raise SystemExit(info["why"])
    if (info["os"] == "Darwin") != (backend == "metal"):
        raise SystemExit("Use --backend metal on macOS; metal is for macOS only.")
    if a.python and is_mac():
        raise SystemExit("--python (the official Python release) runs on Linux only; on macOS use audio.cpp.")
    p = plan(backend, a.with_whisper, a.python)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    if p["missing"]:
        raise SystemExit("Install the missing tools first: " + ", ".join(p["missing"]))
    HOME.mkdir(parents=True, exist_ok=True)
    setup_audiocpp(backend)
    if a.with_whisper:
        setup_whisper()
    if a.python:
        setup_python(a.python)
    cli = builds().get(backend)
    out = run([str(cli), "--version"], capture_output=True).stdout if cli else ""
    say(out.strip())
    say(f"\nReady. {FAMILY} on {backend}: {cli}")
    return 0


# ---------------------------------------------------------------- generation
def read_text(a) -> str:
    if a.text_file:
        return Path(a.text_file).read_text(encoding="utf-8").strip()
    return (a.text or "").strip()


def load_jobs(a, name: str) -> list[dict]:
    if a.jobs:
        jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        if not isinstance(jobs, list) or not jobs:
            raise SystemExit("--jobs must be a JSON array of {\"id\": ..., \"text\": ...}")
        out = []
        for i, j in enumerate(jobs, 1):
            if not str(j.get("text", "")).strip():
                raise SystemExit(f"job {i} has no text")
            out.append({**j, "id": slugify(str(j.get("id") or ""), f"line-{i:02d}")})
        return out
    text = read_text(a)
    if not text:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    return [{"id": name, "text": text}]


def prep_ref(src: str, work: Path) -> str:
    if not Path(src).exists():
        raise SystemExit(f"reference recording not found: {src}")
    dst = work / "ref.wav"
    r = run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"could not read the reference recording: {r.stderr[-400:]}")
    return str(dst)


def norm_emotion(e: str, conv) -> str:
    v = EMOTION_EN.get(e.strip().lower(), conv(e.strip()))
    if v not in EMOTIONS:
        raise SystemExit(f"emotion must be one of {', '.join(EMOTIONS)} (or {', '.join(sorted(EMOTION_EN))})")
    return v


def norm_dialect(d: str, conv) -> str:
    v = DIALECTS.get(d.strip().lower()) or DIALECTS.get(conv(d.strip()))
    if not v:
        raise SystemExit("dialect must be cantonese or chuanyu (Sichuanese)")
    return v


def requests_for(cmd: str, jobs: list[dict], a, t2s, ref: str | None) -> list[dict]:
    """Group the lines into audio.cpp calls (same settings = one call, one model load).
    Each group: {task, label, args, py, jobs: [(job, sent_text)]}."""
    conv = (lambda s: s) if a.keep_traditional or not t2s else t2s
    ref_text = conv(a.ref_text.strip()) if a.ref_text else None
    groups: dict = {}

    for j in jobs:
        lang = (j.get("lang") or a.lang or detect_lang(j["text"])).lower()
        if lang not in LANGS:
            raise SystemExit(f"{j['id']}: Ming reads {', '.join(LANGS)} (dialects: --dialect cantonese|chuanyu)")
        j["lang"] = lang
        text = " ".join(j["text"].split())
        sent = conv(text) if lang in T2S_LANGS else text
        speaker = j.get("speaker") or a.speaker
        emotion = j.get("emotion") or a.emotion
        dialect = j.get("dialect") or a.dialect
        desc = (j.get("voice") or j.get("instruct") or a.voice) if cmd == "design" else None
        if cmd == "design" and not desc:
            raise SystemExit(f"{j['id']}: design needs a voice description (--voice)")
        if sum(bool(x) for x in (speaker, emotion, dialect, desc)) > 1:
            raise SystemExit(f"{j['id']}: use only one of speaker, emotion, dialect or a voice description per line")
        opts, label, py = [], [], {}
        if lang != "zh" and not dialect:
            opts.append(f"language={lang}")
        if emotion:
            emotion = norm_emotion(emotion, conv)
            opts += ["template_name=emotion", f"emotion={emotion}"]
            label.append(f"emotion {emotion}")
            py["emotion"] = emotion
            j["emotion"] = emotion
        if dialect:
            dialect = norm_dialect(dialect, conv)
            opts += ["template_name=dialect", f"dialect={dialect}"]
            label.append(dialect)
            j["dialect"] = dialect
        if speaker:
            if speaker not in SPEAKERS:
                raise SystemExit(f"speaker must be one of {', '.join(SPEAKERS)}")
            opts += ["template_name=ip", f"voice_id={speaker}"]
            label.append(speaker)
            j["speaker"] = speaker
        args = []
        if cmd == "clone":
            task = "clon"
            args += ["--voice-ref", ref]
            if ref_text:
                args += ["--request-option", f"reference_text={ref_text}"]
            label.insert(0, "clone" + (" + transcript" if ref_text else ""))
        elif cmd == "design":
            task = "vdes"
            opts.append(f"instruct={conv(desc.strip())}")
            j["voice"] = desc
            label.insert(0, "voice design")
        else:
            task = "tts"
            label.insert(0, "built-in voice")
        for o in opts:
            args += ["--request-option", o]
        key = (task, tuple(args))
        g = groups.setdefault(key, {"task": task, "label": ", ".join(label), "args": args, "py": py, "jobs": []})
        g["jobs"].append((j, sent))
    return list(groups.values())


def gpu_hint(err: str, backend: str) -> str:
    if backend != "cpu" and re.search(r"vulkan|vk_|no (gpu|device)|cuda", err, re.I):
        return ("GPU_NOT_VISIBLE: audio.cpp could not use the GPU. If an agent sandbox runs this command (common in "
                "Codex), it hides the GPU: run the same command outside the sandbox, or see `codex-rule`.")
    return ""


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def sample_rate(path: Path) -> str:
    r = run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", str(path)],
            capture_output=True)
    return (r.stdout.split() or ["48000"])[0]


def audio_secs(path: Path) -> float | None:
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
            capture_output=True)
    try:
        return round(float(r.stdout.strip()), 2)
    except ValueError:
        return None


def too_long(text: str, secs: float | None) -> bool:
    """A take far longer than the line needs is usually broken (noise or a long laugh after the words)."""
    if not secs:
        return False
    t = re.sub(r"\[[A-Za-z_ ]+\]", " ", text)
    cjk = len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", t))
    rest = re.sub(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af\s]", "", t)
    words = max(len(re.findall(r"[^\W_]+", re.sub(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", " ", t))), len(rest) / 6)
    return secs > 2 * (1.0 + 0.3 * cjk + 0.45 * words) + 1.0


def post(raw: Path, outdir: Path, stem: str, a) -> dict:
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if a.no_post or not shutil.which("ffmpeg"):
        return files
    sr = sample_rate(raw)  # loudnorm raises the rate to 192 kHz; -ar puts the original rate back
    wav = outdir / f"{stem}.wav"
    if not ff(["-i", str(raw), "-af", AF, "-ar", sr, str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def verify(items: list[dict], outdir: Path) -> None:
    """Transcribe each file back with Whisper and store the error rate (0 = every word right)."""
    todo = [it for it in items if it["ok"]]
    if not WHISPER_PY.exists():
        say("  verify skipped: Whisper is not installed (setup --with-whisper, or set WHISPER_PYTHON)")
        return
    payload = {"model": WHISPER_MODEL, "items": [
        {"file": str(outdir / (it["files"].get("wav") or it["files"]["raw_wav"])), "text": it["text"],
         "lang": it["lang"]} for it in todo]}
    say(f"Verifying {len(todo)} file(s) with Whisper {WHISPER_MODEL} ...")
    r = run([str(WHISPER_PY), str(SKILL_DIR / "scripts" / "verify_worker.py")], input=json.dumps(payload),
            capture_output=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
    res = {}
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
            res[ev["file"]] = ev
        except ValueError:
            continue
    if r.returncode != 0 and not res:
        say("  verify failed: " + r.stderr[-600:])
        return
    for it, job in zip(todo, payload["items"]):
        ev = res.get(job["file"])
        if ev:
            it["verify"] = {"heard": ev["heard"], "error_rate": ev["error_rate"]}


def preview_page(outdir: Path, m: dict) -> None:
    rows = []
    for it in m["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        v = it.get("verify")
        vt = "" if not v else ("all words right" if v["error_rate"] == 0 else f"error {v['error_rate']:.0%}: {v['heard']}")
        if it.get("check_length"):
            vt = (vt + " · " if vt else "") + f"long ({it['audio_secs']} s): listen"
        rows.append(f"<tr><td>{html.escape(it['id'])}</td><td>seed {it['seed']}</td><td>{html.escape(it['text'])}</td>"
                    f"<td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td>"
                    f"<td>{html.escape(vt)}</td></tr>")
    voice = m["settings"].get("voice") or m["settings"].get("reference") or "default voice"
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(m['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}td{padding:6px 10px;"
            "vertical-align:middle;border-bottom:1px solid #eee}</style>"
            f"<h1>{html.escape(m['name'])}</h1>"
            f"<p>{html.escape(m['subcommand'])} · {html.escape(voice)} · model {html.escape(m['model'])} · "
            f"backend {html.escape(m['backend'])}</p>"
            "<table><tr><th>line</th><th>take</th><th>text</th><th></th><th>check</th></tr>"
            f"{''.join(rows)}</table>"
            "<p><small>Generated locally with Ming 3.0 TTS (MIT). Sharing this page also shares the text.</small></p>")
    (outdir / "index.html").write_text(page, encoding="utf-8")


def cmd_generate(a) -> int:
    cmd = a.cmd
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    if cmd == "clone" and not a.ref:
        raise SystemExit("clone needs a reference recording (--ref)")
    if a.ref_text and cmd != "clone":
        raise SystemExit("--ref-text only works with clone")
    first = (read_text(a) if not a.jobs else "") or cmd
    name = slugify(a.name or first, cmd)
    jobs = load_jobs(a, name)
    t2s = None if a.keep_traditional else make_t2s()
    needs_t2s = any((j.get("lang") or a.lang or detect_lang(j["text"])) in T2S_LANGS for j in jobs)
    if needs_t2s and not t2s and not a.keep_traditional:
        raise SystemExit("OpenCC is required to convert Chinese text to Simplified: pip install opencc, or install "
                         "your distribution's opencc package (Traditional input is misread).")

    if a.engine == "python":
        if is_mac():
            raise SystemExit("The python engine runs on Linux only; on macOS use the default audio.cpp engine.")
        return generate(a, cmd, name, jobs, t2s, "python", None, None)
    picked = pick_backend(a.backend)
    model = find_model()
    if not a.dry_run:
        if not picked:
            raise SystemExit("audio.cpp is not built" + (f" for {a.backend}" if a.backend else "") + ". Run: setup")
        if not model or not model.exists():
            raise SystemExit(f"The Ming model is not downloaded. Run: setup (or set {MODEL_ENV})")
        if not shutil.which("ffmpeg"):
            say("Note: ffmpeg not found, keeping raw WAV files only.")
    backend, cli = picked if picked else (a.backend or ("metal" if is_mac() else "vulkan"), Path("audiocpp_cli"))
    return generate(a, cmd, name, jobs, t2s, backend, cli, model or Path(MODEL_GLOB))


def run_python_engine(groups: list[dict], seeds: list[int], work: Path, ref: str | None, a) -> tuple[dict, str]:
    """Run every take through the official Python release in one process (one model load)."""
    tasks = []
    for seed in seeds:
        for gi, g in enumerate(groups):
            for n, (j, sent) in enumerate(g["jobs"], 1):
                tasks.append({"key": f"{seed}-{gi}", "seed": seed, "text": sent, "lang": j["lang"], "ref": ref,
                              "ref_text": (a.ref_text or None) and g.get("ref_text"), "emotion": g["py"].get("emotion"),
                              "out": str(work / f"s{seed}-{gi}" / "out" / f"line_{n}.wav")})
    payload = {"repo": str(PY_REPO), "model": str(PY_MODEL), "device": a.device, "tasks": tasks}
    say(f"Loading the official Python release ({a.device or 'auto device'}) ...")
    p = subprocess.Popen([str(PY_PYTHON), str(SKILL_DIR / "scripts" / "ming_py_worker.py")], text=True,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         env={**os.environ, "HF_HUB_OFFLINE": "1"})
    out, err = p.communicate(json.dumps(payload))
    secs: dict = {}
    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") == "loaded":
            say(f"  model loaded on {ev['device']} ({ev['secs']} s)")
            a.device = ev["device"]
        elif ev.get("event") == "done":
            secs[ev["key"]] = round(secs.get(ev["key"], 0) + ev["secs"], 1)
    return secs, ("" if p.returncode == 0 else err[-1200:])


def generate(a, cmd, name, jobs, t2s, backend, cli, model) -> int:
    python = backend == "python"
    if python:
        if cmd == "design" or a.speaker or a.dialect or any(j.get("speaker") or j.get("dialect") for j in jobs):
            raise SystemExit("The python engine reads the built-in voice and clones (with --emotion); "
                             "voice design, speakers and dialects run on audio.cpp.")
        if not a.dry_run and not (PY_PYTHON.exists() and PY_REPO.exists() and PY_MODEL.exists()):
            raise SystemExit("The official Python release is not installed. Run: setup --python <xpu|cuda|cpu>")
    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    work = Path(tempfile.mkdtemp(prefix=f"{SKILL}-"))
    try:
        ref = (a.ref if a.dry_run else prep_ref(a.ref, work)) if a.ref else None
        groups = requests_for(cmd, jobs, a, t2s, ref)
        base = Path(a.out_dir or f"{SKILL}-output").resolve()
        outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
        while outdir.exists():
            outdir = outdir.with_name(outdir.name + "-x")
        extra = shlex.split(a.extra) if a.extra else []
        items, timings = [], []
        if not a.dry_run:
            (outdir / "raw").mkdir(parents=True)
        say(f"{'Dry run: ' if a.dry_run else ''}{len(jobs)} line(s) x {a.n} take(s), {cmd} on {backend}")
        py_secs, py_err = {}, ""
        if python:
            for seed in seeds:
                for gi, g in enumerate(groups):
                    g["ref_text"] = a.ref_text and (t2s(a.ref_text.strip()) if t2s else a.ref_text.strip())
                    (work / f"s{seed}-{gi}" / "out").mkdir(parents=True)
            if a.dry_run:
                for g in groups:
                    say(f"python engine [{g['label']}]: " + " | ".join(s for _, s in g["jobs"]))
                say("Dry run: nothing was generated.")
                return 0
            py_secs, py_err = run_python_engine(groups, seeds, work, ref, a)
            backend = f"python-{a.device}"
        for seed in seeds:
            for gi, g in enumerate(groups):
                gdir = work / f"s{seed}-{gi}"
                gdir.mkdir(exist_ok=True)
                lines = gdir / "lines.txt"
                lines.write_text("\n".join(s for _, s in g["jobs"]) + "\n", encoding="utf-8")
                argv = [str(cli), "--task", g["task"], "--family", FAMILY, "--backend", backend, "--mode", "offline",
                        "--model", str(model), "--batch-text-file", str(lines), "--out-dir", str(gdir / "out"),
                        "--seed", str(seed), "--threads", str(a.threads), *g["args"], *extra]
                if a.dry_run:
                    say("$ " + shlex.join(argv))
                    for _, s in g["jobs"]:
                        say(f"    {s}")
                    continue
                if python:
                    secs, err = py_secs.get(f"{seed}-{gi}"), py_err
                    timings.append({"seed": seed, "mode": g["label"], "lines": len(g["jobs"]), "secs_generation": secs})
                else:
                    t = time.time()
                    r = run(argv, capture_output=True, stdin=subprocess.DEVNULL)
                    secs = round(time.time() - t, 1)
                    timings.append({"seed": seed, "mode": g["label"], "lines": len(g["jobs"]), "secs_with_model_load": secs})
                    err = "" if r.returncode == 0 else (r.stderr or r.stdout)[-1200:]
                hint = gpu_hint(err, backend) if err else ""
                if hint:
                    say("  " + hint)
                for n, (j, sent) in enumerate(g["jobs"], 1):
                    src = gdir / "out" / f"line_{n}.wav"
                    stem = f"{j['id']}-seed{seed}"
                    it = {"id": j["id"], "text": j["text"], "sent_text": sent, "lang": j["lang"], "seed": seed,
                          "mode": g["label"], **({"voice": j["voice"]} if j.get("voice") else {}),
                          **{k: j[k] for k in ("emotion", "dialect", "speaker") if j.get(k)}}
                    if src.exists():
                        raw = outdir / "raw" / f"{stem}.wav"
                        shutil.copyfile(src, raw)
                        it.update(ok=True, files=post(raw, outdir, stem, a))
                        it["audio_secs"] = audio_secs(outdir / (it["files"].get("wav") or it["files"]["raw_wav"]))
                        if too_long(j["text"], it["audio_secs"]):
                            it["check_length"] = True
                    else:
                        it.update(ok=False, error=(hint + " " + err).strip() or "no output file")
                    items.append(it)
                say(f"  seed {seed} [{g['label']}]: {sum(1 for x in items[-len(g['jobs']):] if x['ok'])}/{len(g['jobs'])} "
                    f"done ({secs} s{'' if python else ' incl. model load'})")
        if a.dry_run:
            say("Dry run: nothing was generated.")
            return 0
        if a.verify:
            verify(items, outdir)
        settings = {"lang": a.lang or "auto", "voice": a.voice if cmd == "design" else None,
                    "reference": a.ref, "reference_transcript": bool(a.ref_text), "speaker": a.speaker,
                    "emotion": a.emotion, "dialect": a.dialect, "engine": a.engine,
                    "simplified_chinese": not a.keep_traditional}
        manifest = {"skill": SKILL, "skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                    "name": name, "subcommand": cmd, "model": PY_MODEL.name if python else model.name, "family": FAMILY, "backend": backend,
                    "request": a.request or "", "seeds": seeds, "settings": {k: v for k, v in settings.items() if v is not None},
                    "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")), "filter": AF, "formats": a.formats},
                    "timings": timings, "items": items}
        (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        ok = [i for i in items if i["ok"]]
        if ok:
            preview_page(outdir, manifest)
        say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
        for i in items:
            v = i.get("verify")
            vt = "" if not v else ("  [all words right]" if v["error_rate"] == 0 else f"  [error {v['error_rate']:.0%}: heard \"{v['heard']}\"]")
            if i.get("check_length"):
                vt += f"  [LONG: {i['audio_secs']} s for this line, listen and regenerate if broken]"
            say(f"  {i['id']} seed {i['seed']}: " + (", ".join(x for k, x in i["files"].items() if k != "raw_wav") or i["files"]["raw_wav"]
                                                    if i["ok"] else "FAILED " + i.get("error", "")[:300]) + vt)
        if ok:
            say(f"  preview: {outdir / 'index.html'}")
        return 0 if len(ok) == len(items) else 1
    finally:
        shutil.rmtree(work, ignore_errors=True)


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    """Print a Codex rule that lets this script run outside the sandbox (needed for the GPU). Writes nothing."""
    script = Path(__file__)
    say(f"# Save as ~/.codex/rules/{SKILL}.rules, then restart Codex.")
    say("# Lets Codex run this script outside its sandbox without asking, so audio.cpp can use the GPU.")
    for pth in sorted({str(script.resolve()), str(script.absolute())}):
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say(f'    justification = "{SKILL} needs the GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="ming_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", *BACKENDS], default="auto")
    s.add_argument("--with-whisper", action="store_true", help="also install faster-whisper for --verify")
    s.add_argument("--python", choices=["xpu", "cuda", "cpu"], help="also install the official Python release for this device")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    sub.add_parser("codex-rule", help="print a Codex rule so the GPU works inside Codex")

    helps = {"say": "read text with the default voice", "design": "read text in a voice described in words",
             "clone": "read text in the voice of a reference recording"}
    for name, h in helps.items():
        g = sub.add_parser(name, help=h)
        g.set_defaults(voice=None, ref=None, ref_text=None, speaker=None, emotion=None, dialect=None)
        g.add_argument("--text", help="the line to read")
        g.add_argument("--text-file", help="file with the line to read (safer for quotes)")
        g.add_argument("--jobs", help='JSON array: [{"id": "intro-01", "text": "...", "lang": "zh"}]')
        if name == "design":
            g.add_argument("--voice", help='voice description, e.g. "middle-aged man, deep and husky, speaks slowly"')
        if name == "say":
            g.add_argument("--speaker", help="built-in English speaker: " + ", ".join(SPEAKERS))
        if name == "clone":
            g.add_argument("--ref", help="reference recording (wav, mp3 or m4a; 3-10 s, one speaker)")
            g.add_argument("--ref-text", help="exact transcript of the reference (optional)")
        if name in ("say", "clone"):
            g.add_argument("--emotion", help="happy, sad, angry, afraid, disgusted, surprised, neutral (or 高兴 ...)")
            g.add_argument("--dialect", help="cantonese or chuanyu (Sichuanese)")
            g.add_argument("--engine", choices=["audiocpp", "python"], default="audiocpp",
                           help="python = official PyTorch release (setup --python); default audio.cpp")
            g.add_argument("--device", choices=["xpu", "cuda", "cpu"], help="device for the python engine (default auto)")
        else:
            g.set_defaults(engine="audiocpp", device=None)
        g.add_argument("--lang", choices=LANGS, help="zh, en, ja, ko, de, fr, es; default detected (zh, ja, ko, else en)")
        g.add_argument("--n", type=int, default=1, help="takes per line, 1-10 (default 1)")
        g.add_argument("--seed", type=int, help="first seed; other takes count up from it (default random)")
        g.add_argument("--name", help="short name for the folder and files")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--out-dir", help=f"parent folder (default ./{SKILL}-output)")
        g.add_argument("--formats", type=lambda v: [x for x in v.split(",") if x in ("mp3", "ogg")], default=["mp3"],
                       help="formats besides WAV: mp3, ogg (default mp3)")
        g.add_argument("--no-post", action="store_true", help="keep raw model output only")
        g.add_argument("--verify", action="store_true", help="transcribe back with Whisper and report the error rate")
        g.add_argument("--backend", choices=BACKENDS, help="audio.cpp build to use (default: the one installed)")
        g.add_argument("--threads", type=int, default=min(os.cpu_count() or 4, 6))
        g.add_argument("--keep-traditional", action="store_true", help="do not convert Chinese to Simplified (misreads words)")
        g.add_argument("--extra", help='extra audiocpp_cli options as one string, e.g. "--request-option guidance_scale=2.5"')
        g.add_argument("--dry-run", action="store_true", help="print the audio.cpp commands and the text sent; generate nothing")

    a = ap.parse_args()
    if a.cmd == "doctor":
        return cmd_doctor(a)
    if a.cmd == "setup":
        return cmd_setup(a)
    if a.cmd == "codex-rule":
        return cmd_codex_rule(a)
    return cmd_generate(a)


if __name__ == "__main__":
    sys.exit(main())
