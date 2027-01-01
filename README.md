# Paper-collage history video

An agent skill for making vertical paper-collage history reels.

The agent asks what topic to make, gives suggestions when asked, writes the script, and builds a full-screen 9:16 video from separate paper pieces.

## Install

Copy the `paper-collage-history-video` folder into your agent's skills directory, or point the agent at `paper-collage-history-video/SKILL.md`.

## What it makes

- 1080×1920, 30 fps
- Generated detailed full-bleed paper-collage background plates, slowly drifting, with layered cream-rimmed printed-illustration cut-outs that slide, drop, and pop
- Code animates and adds shadows, labels, and captions; it does not draw scenery or subjects
- Quick object-wipe transitions (or an optional paper-layer slide) and a final paper grade
- A quality gate: one full-size frame from every scene checked before the full render
- No top bar and no frame around the picture
- Captions above the bottom edge
- Voice at full volume, animation sounds at 70% of the voice, no music unless asked

## Requirements

- Python 3, Pillow, NumPy, SciPy
- ffmpeg
- Kokoro ONNX model files for the narration (`am_michael`)
- An image generator for the paper cut-outs

```bash
pip install pillow numpy scipy soundfile kokoro-onnx
```

See `paper-collage-history-video/SKILL.md` for the full method.
