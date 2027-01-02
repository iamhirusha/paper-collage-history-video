#!/usr/bin/env python3
"""Write simple paper-animation sounds: whoosh, pop, wood hit, splash, riser, deep hit, paper slide, shutter, stamp, pin tick, and pencil scratch."""
import wave
from pathlib import Path
import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "assets" / "sfx"

def write(name, x, peak=0.8):
    OUT.mkdir(parents=True, exist_ok=True)
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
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
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(11)
    noise = rng.normal(0, 1, n)
    noise = np.diff(noise, prepend=noise[0])
    sweep = (t / dur) ** 1.6
    tone = np.sin(2 * np.pi * (180 + 520 * (t / dur) ** 1.4) * t) * 0.25
    return (noise * 0.55 + tone) * sweep * env(n, 0.04, 0.05)

def deephit(dur=0.38):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * (78 - 28 * t / dur) * t)
    body = np.sin(2 * np.pi * 46 * t) * 0.6
    return (tone + body) * np.exp(-t * 9)

def paperslide(dur=0.28):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(15)
    noise = rng.normal(0, 1, n)
    # soft paper rustle, brighter in the middle
    noise = noise - np.convolve(noise, np.ones(12) / 12, mode="same")
    shape = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
    return noise * shape

def shutter(dur=0.16):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(19)
    click1 = rng.normal(0, 1, n) * np.exp(-t * 90)
    delay = int(0.055 * SR)
    click2 = np.zeros(n)
    click2[delay:] = rng.normal(0, 0.8, n - delay) * np.exp(-t[:n - delay] * 110)
    return click1 + click2

def stamp(dur=0.22):
    n = int(dur * SR)
    t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * 110 * t) * np.exp(-t * 18)
    slap = np.random.default_rng(23).normal(0, 0.45, n) * np.exp(-t * 45)
    return thud + slap

def pintick(dur=0.09):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 1450 * t) + 0.35 * np.sin(2 * np.pi * 2200 * t)
    return tone * np.exp(-t * 55)

def pencil(dur=0.32):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(29)
    noise = rng.normal(0, 1, n)
    scratch = np.diff(noise, prepend=noise[0])
    wobble = 0.55 + 0.45 * np.sin(2 * np.pi * 18 * t)
    return scratch * wobble * env(n, 0.02, 0.06)


if __name__ == "__main__":
    write("whoosh.wav", whoosh())
    write("pop.wav", pop())
    write("woodhit.wav", wood())
    write("splash.wav", splash())
    write("riser.wav", riser(), peak=0.42)
    write("deephit.wav", deephit(), peak=0.42)
    write("paperslide.wav", paperslide(), peak=0.42)
    write("shutter.wav", shutter(), peak=0.42)
    write("stamp.wav", stamp(), peak=0.42)
    write("pintick.wav", pintick(), peak=0.42)
    write("pencil.wav", pencil(), peak=0.42)
    print(OUT)
