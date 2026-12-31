#!/usr/bin/env python3
"""Encode numbered JPEG frames plus a mixed WAV into a 1080x1920 30 fps MP4."""
import subprocess, sys

frames, audio, out = sys.argv[1:4]
subprocess.check_call([
    "ffmpeg", "-y", "-v", "error",
    "-framerate", "30", "-i", frames,
    "-i", audio,
    "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
    "-c:a", "aac", "-b:a", "192k",
    "-shortest", "-movflags", "+faststart",
    out,
])
print(out)
