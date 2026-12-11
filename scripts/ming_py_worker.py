"""Runs inside the official Ming 3.0 TTS Python environment (PyTorch). Loads the model once, then reads every task.

stdin : {"repo": "/path/Ming-3.0-tts", "model": "/path/Ming-3.0-tts-0.5b", "device": "xpu" | "cuda" | "cpu" | null,
         "tasks": [{"key": "...", "seed": 1, "text": "...", "lang": "zh", "ref": null, "ref_text": null,
                    "emotion": null, "out": "/abs/line_1.wav"}, ...]}
stdout: one JSON event per line: {"event": "loaded", ...} / {"event": "done", "key": ..., "secs": ...}

Two runtime patches make the official code run without CUDA:
- the source hard-codes torch.autocast('cuda'): switch to xpu or cpu when CUDA is absent;
- newer torchaudio.load needs torchcodec: read reference audio with soundfile instead.
"""
import json
import os
import sys
import time
import warnings

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != HERE]  # our ming_tts.py must not shadow upstream's
req = json.load(sys.stdin)
sys.path.insert(0, req["repo"])

import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402
import torch  # noqa: E402
import torchaudio  # noqa: E402

_autocast = torch.autocast


class _Autocast(_autocast):
    def __init__(self, device_type, *a, **k):
        if device_type == "cuda" and not torch.cuda.is_available():
            device_type = "xpu" if hasattr(torch, "xpu") and torch.xpu.is_available() else "cpu"
        super().__init__(device_type, *a, **k)


torch.autocast = _Autocast


def _load(path, *a, **k):
    w, sr = sf.read(path, dtype="float32", always_2d=True)
    return torch.from_numpy(np.ascontiguousarray(w.T)), sr


torchaudio.load = _load

from ming_tts import MingTTS  # noqa: E402

LANG_IDS = {"zh": "Chinese", "en": "English"}  # other short codes (ja, ko, de, fr, es) are accepted as-is


def default_device():
    if torch.cuda.is_available():
        return "cuda"
    if hasattr(torch, "xpu") and torch.xpu.is_available():
        return "xpu"
    return "cpu"


def main():
    device = req.get("device") or default_device()
    t = time.time()
    m = MingTTS(req["model"], device=device, text_normalization=False)
    print(json.dumps({"event": "loaded", "device": device, "secs": round(time.time() - t, 1)}), flush=True)
    for task in req["tasks"]:
        kw = {}
        if task.get("ref"):
            kw = dict(prompt_wav_path=task["ref"], prompt_text=task.get("ref_text") or None, use_spk_emb=True)
        emotion = task.get("emotion")
        torch.manual_seed(task["seed"])
        t = time.time()
        w = m.synthesize(task="EMOTION" if emotion else "TTS", controls={"emotion": emotion} if emotion else None,
                         text=task["text"], language_id=LANG_IDS.get(task["lang"], task["lang"]), cfg=2.0, **kw)
        w = w.squeeze().float().cpu().numpy()
        os.makedirs(os.path.dirname(task["out"]), exist_ok=True)
        sf.write(task["out"], w, m.sample_rate)
        print(json.dumps({"event": "done", "key": task["key"], "secs": round(time.time() - t, 1)}), flush=True)


if __name__ == "__main__":
    main()
