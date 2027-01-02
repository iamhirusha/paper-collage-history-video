#!/usr/bin/env python3
"""Place sound effects on a track as long as the narration.

Usage:
  python build_sfx.py voice.wav sfx_timeline.json sfx.wav
  python build_sfx.py voice.wav sfx.wav

sfx_timeline.json is a list such as:
  [{"time": 0.4, "sound": "whoosh"}, {"time": 2.1, "sound": "pop"}]
Sounds: pop, splash, whoosh, woodhit, riser, deephit, paperslide, shutter,
stamp, mappin, pencilscratch. Time is in seconds.

voice_timing.json or captions.json can also be passed as the timeline; a whoosh
is placed at the start of each line or caption. If no timeline is given, use
voice_timing.json beside the voice file, or else in the current directory.
"""
import json, math, subprocess, sys, wave
from pathlib import Path
import numpy as np

SR = 48000
SFX = Path(__file__).resolve().parent.parent / "assets" / "sfx"
SOUNDS = ("pop", "splash", "whoosh", "woodhit", "riser", "deephit",
          "paperslide", "shutter", "stamp", "mappin", "pencilscratch")

def load(path):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path),
        "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)

def events_from(data):
    if isinstance(data, dict) and isinstance(data.get("lines"), list):
        data = data["lines"]
    elif not isinstance(data, list):
        raise ValueError("Timeline must be a JSON list of time and sound events.")
    events = []
    for item in data:
        if not isinstance(item, dict):
            raise ValueError(f"Invalid timeline event: {item!r}")
        if "start" in item and "text" in item and "time" not in item:
            item = {"time": item["start"], "sound": "whoosh"}
        if "time" not in item or "sound" not in item:
            raise ValueError(f"Event needs 'time' and 'sound': {item!r}")
        if isinstance(item["time"], bool):
            raise ValueError(f"Invalid time: {item['time']!r}")
        t = float(item["time"])
        sound = item["sound"]
        if sound not in SOUNDS:
            raise ValueError(f"Unknown sound {sound!r}. Use one of: {', '.join(SOUNDS)}.")
        events.append((t, sound))
    return events

def build(voice_path, events, out_path):
    voice_path, out_path = Path(voice_path), Path(out_path)
    if voice_path.resolve() == out_path.resolve():
        raise ValueError("Output must be different from the voice file.")
    track = np.zeros_like(load(voice_path), dtype=np.float64)
    cache = {}
    for t, sound in events:
        if not math.isfinite(t) or t < 0:
            raise ValueError(f"Invalid event time: {t}")
        start = round(t * SR)
        if start >= len(track):
            raise ValueError(f"Event at {t}s is outside the voice audio ({len(track) / SR:.3f}s).")
        if sound not in cache:
            cache[sound] = load(SFX / (sound + ".wav"))
        effect = cache[sound]
        count = min(len(effect), len(track) - start)
        track[start:start + count] += effect[:count]
    peak = float(np.max(np.abs(track))) if len(track) else 0.0
    if peak > 1:
        track /= peak
    pcm = np.round(np.clip(track, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out_path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return len(track) / SR

def main():
    args = sys.argv[1:]
    try:
        if len(args) == 3:
            voice, timeline, out = args[0], Path(args[1]), args[2]
        elif len(args) == 2:
            voice, out = args
            timeline = Path(voice).resolve().parent / "voice_timing.json"
            if not timeline.exists():
                timeline = Path("voice_timing.json")
        else:
            raise SystemExit(__doc__.strip())
        events = events_from(json.loads(timeline.read_text(encoding="utf-8")))
        duration = build(voice, events, out)
    except (OSError, ValueError, TypeError, subprocess.CalledProcessError) as e:
        raise SystemExit(f"build_sfx.py: {e}")
    print(f"{len(events)} sounds, {duration:.3f}s -> {out}")

if __name__ == "__main__":
    main()
