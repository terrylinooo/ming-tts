# Hardware and backends

## Setup

Linux x86-64 or macOS, Python 3.9+, `git`, `cmake` and `ffmpeg`. For Chinese, install OpenCC. See [package commands](troubleshooting.md#opencc-is-required). The [audio.cpp](https://github.com/0xShug0/audio.cpp) Q8 GGUF model is 1.74 GB. Setup requires network access and can take a few minutes to build.

| `setup --backend` | Requirements |
|---|---|
| `auto` (default) | Uses the recommendation from `doctor`: Metal on macOS; on Linux, CUDA with an NVIDIA GPU and toolkit, Vulkan if a GPU is detected, CPU otherwise. |
| `vulkan` | Intel or AMD GPU (integrated or dedicated), `glslc` (shaderc) and Vulkan headers or `VULKAN_SDK`. |
| `cuda` | NVIDIA GPU and CUDA Toolkit (`nvcc`). |
| `cpu` | x86-64 CPU. |
| `metal` | macOS on Apple Silicon or Intel, Xcode Command Line Tools. |

- `setup --with-whisper` adds faster-whisper and the Whisper model (about 3 GB) for `--verify`.
- `setup --python <xpu|cuda|cpu>` adds the official PyTorch release in a Python 3.11 venv on Linux (about 8 GB of packages and 2.8 GB of weights). See [engine options](voices.md#engine).
- `doctor --json` prints the check as JSON. `setup --json` prints the plan as JSON when run without `--yes`.

### Windows

In PowerShell, run `wsl --install` and restart. In WSL2 Ubuntu, install the tools:

```bash
sudo apt update && sudo apt install -y git cmake build-essential ffmpeg python3 opencc
```

Install the skill and run Claude Code or Codex inside Ubuntu. For Vulkan, install the [additional packages](troubleshooting.md#vulkan-build-fails).

### macOS

Apple Silicon or Intel Macs run audio.cpp with the Metal backend (`--backend metal`, chosen by `doctor`). Install the build tools:

```bash
xcode-select --install
brew install cmake ffmpeg opencc
```

Setup builds `audiocpp_cli` with `scripts/build_metal.sh --deployment-build --model-set custom --models ming3_tts --target audiocpp_cli` into `build/macos-metal-release`. A Homebrew install of audio.cpp is reused when present:

```bash
brew tap 0xShug0/audio-cpp
brew trust 0xShug0/audio-cpp
brew install audio-cpp
```

## Measured speed

Intel Core Ultra 5 laptop with integrated GPU, one line including model load or warm-up.

| Engine | Built-in voice | Clone |
|---|---|---|
| audio.cpp, Vulkan, Q8 GGUF | ~3–5 s | ~5–10 s |
| Official PyTorch, Intel GPU (xpu) | ~20 s | — |

## Runtime paths

- Runtime: `~/.local/share/ming-tts` (`MING_TTS_HOME`).
- audio.cpp: `<runtime>/audio.cpp` (`AUDIOCPP_HOME`). Several skills can share it. Setup adds `ming3_tts` and keeps models in the existing build.
- GGUF: `models/Ming-3.0-TTS-0.5B-GGUF/ming-3.0-tts-0.5b-q8_0.gguf` under the audio.cpp checkout (`MING_MODEL`).
- PyTorch: `<runtime>/Ming-3.0-tts` (`MING_PY_REPO`), `<runtime>/venv-py/bin/python` (`MING_PY_PYTHON`), `<runtime>/models/Ming-3.0-tts-0.5b` (`MING_PY_MODEL`).
- Whisper: `<runtime>/venv-whisper/bin/python` (`WHISPER_PYTHON`), weights in the Hugging Face cache (`WHISPER_MODEL` defaults to `large-v3`).

## Output

Each run writes to `./ming-tts-output/<time>-<name>/` in the working directory. Set the parent with `--out-dir`. The run includes:

- `<id>-seed<seed>.wav` and MP3 by default. Choose MP3 or OGG with `--formats`. The original WAV is in `raw/`; use `--no-post` for raw audio only.
- `manifest.json` with sent text, voice or reference, seed, model, backend and timings. `--request` records the user's wording.
- `index.html` to play each successful take alongside its text.

Post-processing trims silence at −45 dB, adds a 30 ms fade-out, normalizes to −16 LUFS with a −1.5 dB true peak target and preserves the input sample rate (44.1 kHz in the tested output). Without ffmpeg, the script keeps raw WAV only. Cloning requires ffmpeg to prepare the reference.
