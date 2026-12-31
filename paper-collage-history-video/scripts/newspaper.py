#!/usr/bin/env python3
"""A vintage newspaper clipping sticker for scrapbook story beats.

Usage:
  python newspaper.py paper/newspaper.png "THE DAILY NEWS" "March 1850" "Short headline|Second line|Third line"

Draws a masthead, a date, a short readable passage, and columns of simulated
type, on aged cream paper with slightly torn edges. Only put real wording from
the story on it. Keep the passage short enough to read in the seconds it is on
screen.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper import paper_texture  # noqa: E402
from labels import SERIF, SERIF_B  # noqa: E402

ITALIC = str(Path(SERIF_B).with_name("SourceSerifPro-It.ttf"))
if not Path(ITALIC).exists():
    ITALIC = SERIF


def _fit_font(draw, text, path, size, max_w):
    f = ImageFont.truetype(path, size)
    while size > 12 and draw.textlength(text, font=f) > max_w:
        size -= 2
        f = ImageFont.truetype(path, size)
    return f


def newspaper(masthead, date="", passage=(), w=620, h=820, seed=3):
    S = 2
    W, H = w * S, h * S
    img = paper_texture(H, W, (232, 220, 190), seed=seed, strength=0.07, stains=0.09).convert("RGBA")
    d = ImageDraw.Draw(img)
    ink = (52, 40, 30, 255)
    f1 = _fit_font(d, masthead, SERIF_B, 118, W - 120)
    tw = d.textlength(masthead, font=f1)
    d.text(((W - tw) / 2, 50), masthead, font=f1, fill=ink)
    if date:
        f2 = ImageFont.truetype(ITALIC, 40)
        tw = d.textlength(date, font=f2)
        d.text(((W - tw) / 2, 190), date, font=f2, fill=ink)
    d.line([60, 255, W - 60, 255], fill=ink, width=5)
    d.line([60, 268, W - 60, 268], fill=ink, width=2)
    rng = np.random.default_rng(seed)
    y = 300
    if passage:
        size = 62
        longest = max(passage, key=len)
        fq = _fit_font(d, longest, SERIF_B, size, W - 140)
        step = int(fq.size * 1.26)
        for ln in passage:
            tw = d.textlength(ln, font=fq)
            d.text(((W - tw) / 2, y), ln, font=fq, fill=(40, 30, 22, 255))
            y += step
        y += 30
    d.line([60, y, W - 60, y], fill=ink, width=3)
    y += 30
    cols, gap = 3, 30
    cw = (W - 120 - gap * (cols - 1)) / cols
    for c in range(cols):
        x0 = 60 + c * (cw + gap)
        yy = y
        while yy < H - 70:
            lw = cw * rng.uniform(0.75, 1.0)
            d.rectangle([x0, yy, x0 + lw, yy + 9], fill=(70, 56, 42, 170))
            yy += 24
        if c > 0:
            d.line([x0 - gap / 2, y, x0 - gap / 2, H - 60], fill=(90, 70, 50, 120), width=2)
    m = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(m)
    pts = [(x, 8 + rng.uniform(-6, 6)) for x in np.linspace(0, W, 60)]
    pts += [(W - 8 + rng.uniform(-6, 6), yv) for yv in np.linspace(0, H, 80)]
    pts += [(x, H - 8 + rng.uniform(-6, 6)) for x in np.linspace(W, 0, 60)]
    pts += [(8 + rng.uniform(-6, 6), yv) for yv in np.linspace(H, 0, 80)]
    md.polygon(pts, fill=255)
    img.putalpha(m)
    return img.resize((w, h), Image.LANCZOS)


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__.strip())
    out, masthead = sys.argv[1], sys.argv[2]
    date = sys.argv[3] if len(sys.argv) > 3 else ""
    passage = [s.strip() for s in sys.argv[4].split("|")] if len(sys.argv) > 4 else []
    Path(out).expanduser().parent.mkdir(parents=True, exist_ok=True)
    newspaper(masthead, date, passage).save(out)
    print(out)


if __name__ == "__main__":
    main()
