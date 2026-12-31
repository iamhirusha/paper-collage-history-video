#!/usr/bin/env python3
"""Aged book paper, painted full-bleed backgrounds, and the final paper grade.

Helpers (import from a render script):
  from aged import cover_fill, fit_background, book_paper, tint_scene, paper_grade

  bg = fit_background("raw/bg_harbor.png")   # painted plate -> 1080x1920, edge to edge
  frame = paper_grade(canvas)               # after the scene, BEFORE the caption

Command line:
  python aged.py fit raw_bg.png paper/bg.png          painted plate to 1080x1920
  python aged.py paper paper/page.png [--base 214,190,138] [--seed 1]
  python aged.py grade frame.png graded.png
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from paper import paper_texture, noise  # noqa: E402

W, H = 1080, 1920


def cover_fill(im, w=W, h=H):
    """Scale and center-crop an image so it covers w x h with no empty edge."""
    im = im.convert("RGB")
    s = max(w / im.width, h / im.height)
    nw, nh = max(w, int(round(im.width * s))), max(h, int(round(im.height * s)))
    im = im.resize((nw, nh), Image.LANCZOS)
    x, y = (nw - w) // 2, (nh - h) // 2
    return im.crop((x, y, x + w, y + h))


def tint_scene(im, sat=0.86, warm=0.05, contrast=0.97):
    """Gently mute and warm a painted plate so scenes share one vintage palette."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a[:, :, 0] = np.clip(a[:, :, 0] * (1 + warm), 0, 255)
    a[:, :, 2] = np.clip(a[:, :, 2] * (1 - warm * 0.7), 0, 255)
    a = (a - 128) * contrast + 128
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def fit_background(src, dst=None, tint=True):
    """Prepare a painted background plate: cover-fill to 1080x1920 and mute it slightly."""
    im = cover_fill(Image.open(src) if isinstance(src, (str, bytes)) or hasattr(src, "__fspath__") else src)
    if tint:
        im = tint_scene(im)
    if dst:
        _ensure_parent(dst)
        im.save(dst)
    return im


def foxing(h, w, seed, n=18, color=(120, 78, 36), strength=0.35):
    rng = np.random.default_rng(seed)
    layer = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    for _ in range(n):
        cx, cy = rng.uniform(0, w), rng.uniform(0, h)
        rx, ry = rng.uniform(18, 110), rng.uniform(14, 90)
        ang = rng.uniform(0, np.pi)
        xr = (xx - cx) * np.cos(ang) + (yy - cy) * np.sin(ang)
        yr = -(xx - cx) * np.sin(ang) + (yy - cy) * np.cos(ang)
        d = (xr / rx) ** 2 + (yr / ry) ** 2
        blob = np.clip(1 - d, 0, 1) ** 1.6
        layer = np.maximum(layer, blob * rng.uniform(0.35, 1.0))
    layer = ndimage.gaussian_filter(layer, 2.2)
    return layer * strength, color


def book_paper(h=H, w=W, base=(214, 190, 138), seed=1, fox=14, fox_strength=0.28, vignette=0.22, grain=0.13):
    """An aged book page: paper grain, uneven wash, foxing spots, fibers, darker edges."""
    img = np.asarray(paper_texture(h, w, base, seed=seed, strength=grain, stains=0.12)).astype(np.float32)
    wash = noise(h, w, 180, seed + 11) - 0.5
    img *= (1 + 0.16 * wash)[:, :, None]
    fl, col = foxing(h, w, seed + 4, fox, strength=fox_strength)
    col = np.array(col, np.float32)
    img = img * (1 - fl[:, :, None]) + col[None, None, :] * fl[:, :, None]
    fib = ndimage.gaussian_filter(np.random.default_rng(seed + 8).normal(0, 1, (h, w)), (0.3, 6))
    fib = fib / (np.abs(fib).max() + 1e-6)
    img *= (1 + 0.06 * fib)[:, :, None]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    img *= (1 - vignette * np.clip(d - 0.35, 0, 1) ** 1.3)[:, :, None]
    edge = np.minimum(np.minimum(xx, w - 1 - xx) / 90, np.minimum(yy, h - 1 - yy) / 120)
    img *= (0.86 + 0.14 * np.clip(edge, 0, 1))[:, :, None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


_GRAIN = {}


def paper_grade(canvas, sat=0.82, warm=0.03, blue_cut=0.06, lift=4, grain=0.045, seed=4):
    """Final look for every frame: slight desaturation, warm tint, fixed paper grain.

    The grain uses one fixed pattern, so it does not flicker between frames.
    Call it after the scene and the transition are drawn, and before the caption,
    so the caption stays clean white and gold.
    """
    a = np.asarray(canvas.convert("RGB")).astype(np.float32)
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a[:, :, 0] = np.clip(a[:, :, 0] * (1 + warm) + lift, 0, 255)
    a[:, :, 2] = np.clip(a[:, :, 2] * (1 - blue_cut), 0, 255)
    key = (a.shape[0], a.shape[1], seed)
    if key not in _GRAIN:
        _GRAIN[key] = np.random.default_rng(seed).normal(0, 1, a.shape[:2]).astype(np.float32)
    a *= (1 + grain * _GRAIN[key])[:, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def _ensure_parent(path):
    parent = __import__("pathlib").Path(path).expanduser().parent
    if str(parent):
        parent.mkdir(parents=True, exist_ok=True)


def main():
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "fit":
        fit_background(args[1], args[2])
    elif len(args) >= 2 and args[0] == "paper":
        base = (214, 190, 138)
        seed = 1
        if "--base" in args:
            base = tuple(int(v) for v in args[args.index("--base") + 1].split(","))
        if "--seed" in args:
            seed = int(args[args.index("--seed") + 1])
        _ensure_parent(args[1])
        book_paper(base=base, seed=seed).save(args[1])
    elif len(args) >= 3 and args[0] == "grade":
        _ensure_parent(args[2])
        paper_grade(Image.open(args[1])).convert("RGB").save(args[2])
    else:
        raise SystemExit(__doc__.strip())
    print(args[-1] if args[0] != "paper" else args[1])


if __name__ == "__main__":
    main()
