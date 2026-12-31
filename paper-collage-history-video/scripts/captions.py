#!/usr/bin/env python3
"""Burn short serif captions, centered at y=1460 on a 1080x1920 frame.

captions.json is a list of {"text": "Three ships sit in *Boston Harbor,*", "start": 0.4, "end": 2.1}
Words between *asterisks* are gold italic.
"""
import json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
CY = 1460
SIZE = 72

def font_path(italic=False):
    name = "SourceSerifPro-It.ttf" if italic else "SourceSerifPro-Bold.ttf"
    roots = [
        Path(__file__).resolve().parent.parent / "assets" / "fonts",
        Path("/usr/share/fonts/truetype/sand-box/custom/Source Serif Pro"),
    ]
    for root in roots:
        p = root / name
        if p.exists():
            return str(p)
    fallback = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf" if italic else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    return fallback

def parse_markup(text):
    words = []
    for tok in re.split(r"(\*[^*]+\*)", text):
        if not tok:
            continue
        gold = tok.startswith("*") and tok.endswith("*")
        body = tok[1:-1] if gold else tok
        for w in body.split(" "):
            if w:
                words.append((w, gold))
    return words

def draw_caption(canvas, text, cy=CY, size=SIZE, max_width=960):
    words = parse_markup(text)
    def face(gold, sz):
        return ImageFont.truetype(font_path(gold), sz)
    sz = size
    while True:
        lines = [[]]
        cur = 0
        space = face(False, sz).getlength(" ")
        for w, g in words:
            ww = face(g, sz).getlength(w)
            add = ww if not lines[-1] else space + ww
            if cur + add > max_width and lines[-1]:
                lines.append([])
                cur = 0
                add = ww
            lines[-1].append((w, g))
            cur += add
        if len(lines) <= 2 or sz < 52:
            break
        sz -= 4
    lh = int(sz * 1.22)
    y0 = cy - (lh * len(lines)) / 2
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ds = ImageDraw.Draw(shadow)
    space = face(False, sz).getlength(" ")
    for li, line in enumerate(lines):
        widths = [face(g, sz).getlength(w) for w, g in line]
        tw = sum(widths) + space * (len(line) - 1)
        x = (W - tw) / 2
        y = y0 + li * lh
        for (w, g), ww in zip(line, widths):
            f = face(g, sz)
            col = (255, 214, 90, 255) if g else (255, 255, 255, 255)
            ds.text((x + 2, y + 5), w, font=f, fill=(0, 0, 0, 230), stroke_width=5, stroke_fill=(0, 0, 0, 230))
            d.text((x, y), w, font=f, fill=col, stroke_width=5, stroke_fill=(0, 0, 0, 255))
            x += ww + space
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(3)))
    canvas.alpha_composite(layer)

def caption_at(caps, t):
    for c in caps:
        if c["start"] <= t < c["end"]:
            return c["text"]
    return None

def load_captions(path):
    return json.load(open(path))
