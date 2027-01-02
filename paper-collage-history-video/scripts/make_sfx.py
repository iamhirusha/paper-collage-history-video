#!/usr/bin/env python3
"""Write simple paper-animation sounds: whoosh, pop, woodhit, splash, riser,
deephit, paperslide, shutter, stamp, mappin, pencilscratch. All synthesized."""
import wave
from pathlib import Path
import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "assets" / "sfx"

def write(name, x, gain=0.8):
    OUT.mkdir(parents=True, exist_ok=True)
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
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

def riser(dur=0.7):
    n = int(dur * SR); t = np.arange(n) / SR
    phase = 2 * np.pi * (180 * t + 0.5 * (720 - 180) / dur * t ** 2)
    noise = np.diff(np.random.default_rng(11).normal(0, 1, n), prepend=0)
    return (np.sin(phase) + 0.25 * noise) * (t / dur) ** 1.5 * env(n, 0.05, 0.06)

def deephit(dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * (72 - 26 * t / dur) * t) + 0.3 * np.sin(2 * np.pi * 144 * t)
    click = np.random.default_rng(12).normal(0, 0.4, n) * np.exp(-t * 90)
    return tone * np.exp(-t * 9) + click

def paperslide(dur=0.35):
    n = int(dur * SR)
    noise = np.random.default_rng(13).normal(0, 1, n)
    smooth = np.convolve(noise, np.ones(24) / 24, mode="same")
    return (smooth - np.convolve(noise, np.ones(240) / 240, mode="same")) * env(n, 0.06, 0.14)

def shutter(dur=0.18):
    n = int(dur * SR); t = np.arange(n) / SR
    noise = np.random.default_rng(14).normal(0, 1, n)
    burst = np.exp(-t * 160) + 0.8 * np.exp(-np.abs(t - 0.07) * 160) * (t >= 0.07)
    return noise * burst

def stamp(dur=0.28):
    n = int(dur * SR); t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 26)
    noise = np.random.default_rng(15).normal(0, 0.6, n) * np.exp(-t * 70)
    return thud + noise

def mappin(dur=0.12):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2100 * t) + 0.5 * np.sin(2 * np.pi * 3200 * t)) * np.exp(-t * 70)

def pencilscratch(dur=0.45):
    n = int(dur * SR); t = np.arange(n) / SR
    noise = np.diff(np.random.default_rng(16).normal(0, 1, n), prepend=0)
    strokes = 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 7 * t))
    return noise * strokes * env(n, 0.04, 0.1)

if __name__ == "__main__":
    write("whoosh.wav", whoosh())
    write("pop.wav", pop())
    write("woodhit.wav", wood())
    write("splash.wav", splash())
    write("riser.wav", riser(), gain=0.4)
    write("deephit.wav", deephit(), gain=0.55)
    write("paperslide.wav", paperslide(), gain=0.4)
    write("shutter.wav", shutter(), gain=0.45)
    write("stamp.wav", stamp(), gain=0.55)
    write("mappin.wav", mappin(), gain=0.35)
    write("pencilscratch.wav", pencilscratch(), gain=0.35)
    print(OUT)
