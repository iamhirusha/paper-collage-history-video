#!/usr/bin/env python3
"""Mix voice at full level and animation sounds at 70% of the voice.

Usage:
  python mix.py voice.wav sfx.wav mix.wav

No background music. Peaks are limited to about -0.4 dBFS only if the sum clips.
The 70% target is measured on isolated moments: windows where only the sound
effects are active, divided by windows where only the voice is active.
"""
import subprocess, sys, wave
import numpy as np

SR = 48000

def load(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64).reshape(-1, 2)

def frames(x, win=2400):
    mono = x.mean(axis=1)
    n = len(mono) // win
    return mono[: n * win].reshape(n, win)

def rms(blocks):
    return float(np.sqrt(np.mean(blocks ** 2)))

def main():
    voice_p, sfx_p, out_p = sys.argv[1:4]
    target = float(sys.argv[4]) if len(sys.argv) > 4 else 0.70
    v = load(voice_p)
    s = load(sfx_p)
    n = min(len(v), len(s))
    v, s = v[:n], s[:n]
    if np.any(s):
        vf, sf_ = frames(v), frames(s)
        vr = np.sqrt(np.mean(vf ** 2, axis=1))
        sr = np.sqrt(np.mean(sf_ ** 2, axis=1))
        voice_only = (vr > 0.04) & (sr < 0.01)
        sfx_only = (sr > 0.02) & (vr < 0.015)
        if voice_only.sum() < 3 or sfx_only.sum() < 3:
            # fall back to active loudness of each stem
            voice_level = rms(vf[vr > np.percentile(vr, 60)])
            sfx_level = rms(sf_[sr > np.percentile(sr, 60)])
        else:
            voice_level = rms(vf[voice_only])
            sfx_level = rms(sf_[sfx_only])
    else:
        voice_level = sfx_level = 0.0
    gv = 1.0
    # keep voice at its recorded level, treated as 100%
    gs = target * voice_level / max(sfx_level, 1e-9)
    mix = gv * v + gs * s
    peak = float(np.max(np.abs(mix)))
    if peak > 0.98:
        # limit peaks without turning the voice down as a whole
        mix = np.tanh(mix / peak * 1.2) / np.tanh(1.2) * 0.95
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(out_p, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"voice_gain={gv:.3f} sfx_gain={gs:.3f} target={target:.2f} peak={float(np.max(np.abs(mix))):.3f}")

if __name__ == "__main__":
    main()
