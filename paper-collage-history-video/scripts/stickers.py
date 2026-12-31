#!/usr/bin/env python3
"""Turn a cut-out PNG into a printed-illustration sticker with a cream paper rim.

Use this when the piece is already transparent (for example after a background
remover) but has no cream border, or when its border is thin or uneven.

Usage:
  python stickers.py cut.png sticker.png [--border 14] [--no-upscale]
  python stickers.py cut_dir/ sticker_dir/        (every PNG in the folder)

The rim is cream (243, 234, 210), about 14 px wide at the source size, with a
slightly uneven hand-cut edge. Transparent padding is added first, so a piece
that touches the edge of its image still gets a rim on every side. Small stray fragments are dropped. The result is
cropped to the sticker.

Use it on pieces that do not already have a cream rim. Running it on a sticker
that already has one adds a second rim.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

CREAM = (243, 234, 210)


def cream_rim(im, border=14, upscale=2, crop=True, color=CREAM, seed=5, min_frac=0.01):
    """Add a cream, slightly uneven paper rim around the opaque part of an RGBA image."""
    im = im.convert("RGBA")
    if upscale > 1:
        im = im.resize((im.width * upscale, im.height * upscale), Image.LANCZOS)
    # Transparent padding so a piece that touches the image edge still gets a rim there.
    pad = int(round(border * upscale * 2)) + 4
    padded = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    padded.paste(im, (pad, pad))
    im = padded
    a = np.asarray(im.getchannel("A"))
    m = a > 100
    if not m.any():
        raise ValueError("The image has no opaque pixels to put a rim around.")
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        keep = [i + 1 for i, s in enumerate(sizes) if s > min_frac * sizes.max()]
        m = np.isin(lab, keep)
    rng = np.random.default_rng(seed)
    nz = ndimage.gaussian_filter(rng.normal(0, 1, m.shape), 6 * upscale)
    dist = ndimage.distance_transform_edt(~m)
    dil = (dist <= border * upscale + nz * 1.8 * upscale) | m
    rim_a = Image.fromarray((dil * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
    cream = Image.new("RGBA", im.size, tuple(color) + (255,))
    cream.putalpha(rim_a)
    fg = im.copy()
    fg.putalpha(Image.fromarray(np.where(m, a, 0).astype(np.uint8)))
    out = Image.alpha_composite(cream, fg)
    if crop:
        out = out.crop(out.getbbox())
    return out


def rim_file(src, dst, border=14, upscale=2):
    out = cream_rim(Image.open(src), border=border, upscale=upscale)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    out.save(dst)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--border", type=int, default=14, help="rim width in pixels of the input image (default 14)")
    ap.add_argument("--no-upscale", action="store_true", help="do not enlarge the piece 2x first")
    args = ap.parse_args()
    up = 1 if args.no_upscale else 2
    src, dst = Path(args.src), Path(args.dst)
    if src.is_dir():
        dst.mkdir(parents=True, exist_ok=True)
        files = sorted(p for p in src.iterdir() if p.suffix.lower() == ".png")
        for p in files:
            rim_file(p, dst / p.name, args.border, up)
            print(dst / p.name)
        print(f"{len(files)} stickers")
    else:
        rim_file(src, dst, args.border, up)
        print(dst)


if __name__ == "__main__":
    main()
