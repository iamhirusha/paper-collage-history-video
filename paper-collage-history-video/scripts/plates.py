#!/usr/bin/env python3
"""Oversized background plates, slow parallax drift, and the optional paper-layer slide.

Every scene's background is a generated plate. It is prepared larger than the
1080x1920 frame (1160x2048) so it can drift slowly behind the moving pieces
without ever showing an empty edge.

Helpers (import from a render script):
  from plates import fit_plate, plate_drift, paste_plate, paper_slide, 

  plate = fit_plate("raw/plate_harbor.png", "plates/plate_harbor.png")
  paste_plate(canvas, plate, t, seg_start)          # slow drift, covers every edge

  # Optional transition instead of, or alongside, the hero-object wipe:
  paper_slide(canvas, next_plate, t, cut_time, next_seg_start)
  # The next plate slides in from the right over 0.6 s while the old scene stays
  # underneath, so no black edge can appear. Draw the next scene's pieces after it.

Command line:
  python plates.py fit raw_plate.png plates/plate.png
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aged import cover_fill, tint_scene, _ensure_parent  # noqa: E402
from engine import ease_out_cubic, clamp  # noqa: E402

W, H = 1080, 1920
PLATE_W, PLATE_H = 1160, 2048
SLIDE_SECONDS = 0.6


def fit_plate(src, dst=None, tint=True):
    """Prepare a generated plate: cover-fill to 1160x2048 and warm-grade it so scenes share one palette."""
    im = Image.open(src) if isinstance(src, (str, bytes)) or hasattr(src, "__fspath__") else src
    im = cover_fill(im, PLATE_W, PLATE_H)
    if tint:
        im = tint_scene(im)
    if dst:
        _ensure_parent(dst)
        im.save(dst)
    return im


def plate_drift(t, seg_start):
    """Top-left position of the oversized plate at time t: a slow parallax drift.

    x stays within about -58..-22 and y within about -76..-52, so the 1160x2048
    plate always covers the 1080x1920 frame.
    """
    dt = t - seg_start
    x = -40 + 18 * math.sin(dt * 0.35)
    y = -64 + 12 * math.cos(dt * 0.28)
    return x, y


def _as_rgba(im):
    return im.convert("RGBA")


def _paste_subpixel(canvas, plate, ox, oy):
    """Composite plate at a fractional offset via bicubic affine resampling.

    Whole-pixel rounding made the slow drift move on only a few frames and
    look jerky; sub-pixel placement moves on nearly every frame. The layer is
    canvas-sized, so nothing outside the frame is drawn.
    """
    layer = plate.transform(canvas.size, Image.AFFINE, (1, 0, -ox, 0, 1, -oy),
                            resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))
    canvas.alpha_composite(layer)


def paste_plate(canvas, plate, t, seg_start):
    """Paste the drifting plate. If the plate is only 1080x1920 it is pasted still."""
    plate = _as_rgba(plate)
    if plate.size[0] < W or plate.size[1] < H:
        raise ValueError("Plate is smaller than the frame; prepare it with fit_plate.")
    if plate.size == (W, H):
        canvas.alpha_composite(plate, (0, 0))
        return
    x, y = plate_drift(t, seg_start)
    x = min(0.0, max(W - plate.size[0], x))
    y = min(0.0, max(H - plate.size[1], y))
    _paste_subpixel(canvas, plate, x, y)


def paper_slide(canvas, next_plate, t, cut_time, next_seg_start=None, duration=SLIDE_SECONDS,
                direction="right", shadow=16):
    """Slide the next scene's plate in as a paper layer over the current scene.

    direction is the side the new plate comes from: "right", "left", "top", or
    "bottom". The old scene stays underneath until the new plate covers it, so
    there is never a black edge. Returns True once the slide has started.
    """
    p = clamp((t - cut_time) / duration) if duration > 0 else 1.0
    if t < cut_time:
        return False
    e = ease_out_cubic(p)
    plate = _as_rgba(next_plate)
    if next_seg_start is None:
        next_seg_start = cut_time
    dx, dy = plate_drift(t, next_seg_start)
    if plate.size == (W, H):
        dx, dy = 0.0, 0.0
    dx, dy = min(0, max(W - plate.size[0], dx)), min(0, max(H - plate.size[1], dy))
    pw, ph = plate.size
    if direction == "right":
        ox, oy = dx + (W - dx) * (1 - e), dy
    elif direction == "left":
        ox, oy = dx - (pw + dx) * (1 - e), dy
    elif direction == "top":
        ox, oy = dx, dy - (ph + dy) * (1 - e)
    elif direction == "bottom":
        ox, oy = dx, dy + (H - dy) * (1 - e)
    else:
        raise ValueError("direction must be right, left, top, or bottom")
    if 0 < p < 1 and shadow > 0:
        band = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        col = (60, 40, 20, 110)
        if direction == "right":
            box = (ox - shadow, 0, ox, H)
        elif direction == "left":
            box = (ox + pw, 0, ox + pw + shadow, H)
        elif direction == "top":
            box = (0, oy + ph, W, oy + ph + shadow)
        else:
            box = (0, oy - shadow, W, oy)
        box = tuple(round(v) for v in box)
        from PIL import ImageDraw
        ImageDraw.Draw(band).rectangle(box, fill=col)
        band = band.filter(ImageFilter.GaussianBlur(shadow / 2))
        canvas.alpha_composite(band)
    # At p == 1, (ox, oy) is exactly the drift position, so the slide ends
    # seamlessly on the sub-pixel drift paste_plate would draw.
    _paste_subpixel(canvas, plate, ox, oy)
    return True


def main():
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "fit":
        fit_plate(args[1], args[2])
        print(args[2])
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
