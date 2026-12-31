#!/usr/bin/env python3
"""Record a Kokoro narration and write phrase timings.

Usage:
  python voice.py script.txt voice.wav voice_timing.json

script.txt: one spoken line per paragraph/line.
Requires: kokoro-onnx, soundfile, numpy, and Kokoro model files.
Set KOKORO_MODEL and KOKORO_VOICES, or place them in ./models/.
"""
import json, os, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

def spoken(t):
    repl = {
        "342": "three hundred and forty-two",
        "1773": "seventeen seventy-three",
        "1774": "seventeen seventy-four",
        "December 16": "December sixteenth",
    }
    for a, b in repl.items():
        t = t.replace(a, b)
    return t

def trim(a, sr):
    hop = int(sr * 0.01)
    n = len(a) // hop
    rms = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    db = 20 * np.log10(rms)
    thr = max(-48, float(db.max()) - 38)
    idx = np.where(db > thr)[0]
    st = max(0, int((idx[0] * 0.01 - 0.03) * sr))
    en = min(len(a), int(((idx[-1] + 1) * 0.01 + 0.06) * sr))
    return a[st:en]

def main():
    script, out_wav, out_json = sys.argv[1:4]
    model = os.environ.get("KOKORO_MODEL", "models/kokoro-v1.0.onnx")
    voices = os.environ.get("KOKORO_VOICES", "models/voices-v1.0.bin")
    voice = os.environ.get("KOKORO_VOICE", "am_michael")
    speed = float(os.environ.get("KOKORO_SPEED", "0.95"))
    k = Kokoro(model, voices)
    lines = [l.strip() for l in Path(script).read_text().splitlines() if l.strip()]
    parts, timing = [], []
    sr = 24000
    t = 0.0
    parts.append(np.zeros(int(0.4 * sr)))
    t += 0.4
    for i, line in enumerate(lines):
        a, sr = k.create(spoken(line), voice=voice, speed=speed, lang="en-us")
        a = trim(np.asarray(a, dtype=np.float32), sr)
        start = t
        parts.append(a)
        t += len(a) / sr
        timing.append(dict(i=i, text=line, start=round(start, 3), end=round(t, 3)))
        gap = 0.45 if i < len(lines) - 1 else 1.2
        parts.append(np.zeros(int(gap * sr)))
        t += gap
    sf.write(out_wav, np.concatenate(parts), sr)
    json.dump(dict(sr=sr, duration=len(np.concatenate(parts)) / sr, lines=timing), open(out_json, "w"), indent=1)
    print(round(t, 2))

if __name__ == "__main__":
    main()
