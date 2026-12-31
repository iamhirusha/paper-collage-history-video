#!/usr/bin/env python3
"""Write simple paper-animation sounds: whoosh, pop, wood hit, splash."""
import wave
from pathlib import Path
import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "assets" / "sfx"

def write(name, x):
    OUT.mkdir(parents=True, exist_ok=True)
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.8
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    stereo = np.stack([pcm, pcm], 1)
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo.tobytes())

def env(n, attack, release):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    r = np.clip((n / SR - t) / max(release, 1e-4), 0, 1)
    return a * r

def whoosh(dur=0.45):
    n = int(dur * SR)
    rng = np.random.default_rng(2)
    noise = rng.normal(0, 1, n)
    # crude band emphasis by differencing
    noise = np.diff(noise, prepend=noise[0])
    sweep = np.linspace(0.2, 1.0, n)
    return noise * env(n, 0.08, 0.18) * sweep

def pop(dur=0.16):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * (620 - 280 * t / dur) * t)
    return tone * np.exp(-t * 28)

def wood(dur=0.18):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 180 * t) + 0.4 * np.sin(2 * np.pi * 360 * t)
    click = np.random.default_rng(4).normal(0, 0.3, n) * np.exp(-t * 60)
    return (tone * np.exp(-t * 22) + click)

def splash(dur=0.4):
    n = int(dur * SR)
    rng = np.random.default_rng(8)
    noise = rng.normal(0, 1, n)
    t = np.arange(n) / SR
    return noise * np.exp(-t * 8) * env(n, 0.01, 0.12)

if __name__ == "__main__":
    write("whoosh.wav", whoosh())
    write("pop.wav", pop())
    write("woodhit.wav", wood())
    write("splash.wav", splash())
    print(OUT)
