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

def _wrap(words, sz, max_width, face):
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
    return lines


def _line_width(line, sz, face):
    space = face(False, sz).getlength(" ")
    return sum(face(g, sz).getlength(w) for w, g in line) + space * (len(line) - 1)


def _has_orphan(lines):
    return len(lines) > 1 and any(len(line) == 1 for line in lines)


def _balance(words, sz, max_width, face):
    """Split into two lines of similar width, never leaving one word alone."""
    best = None
    for k in range(1, len(words)):
        a, b = words[:k], words[k:]
        if len(words) >= 3 and (len(a) == 1 or len(b) == 1):
            continue
        wa, wb = _line_width(a, sz, face), _line_width(b, sz, face)
        if wa > max_width or wb > max_width:
            continue
        score = abs(wa - wb)
        if best is None or score < best[0]:
            best = (score, [a, b])
    return best[1] if best else None


def layout_caption(text, size=SIZE, max_width=960):
    """Choose the font size and line breaks for a caption.

    Returns (size, lines), where each line is a list of (word, gold) pairs.
    A caption is kept on one line when it fits at a slightly smaller size, and a
    two-line caption is balanced so that no line holds a single word.
    """
    words = parse_markup(text)

    def face(gold, sz):
        return ImageFont.truetype(font_path(gold), sz)

    sz = size
    lines = _wrap(words, sz, max_width, face)
    # Prefer one line: shrink a little rather than push one word onto line two.
    while len(lines) > 1 and sz > max(56, size - 12):
        sz -= 2
        lines = _wrap(words, sz, max_width, face)
    if len(lines) == 1:
        return sz, lines
    sz = size
    lines = _wrap(words, sz, max_width, face)
    while len(lines) > 2 and sz > 52:
        sz -= 4
        lines = _wrap(words, sz, max_width, face)
    if len(lines) == 2 and _has_orphan(lines):
        balanced = _balance(words, sz, max_width, face)
        while balanced is None and sz > 44:
            sz -= 2
            balanced = _balance(words, sz, max_width, face)
        if balanced:
            lines = balanced
    return sz, lines


def draw_caption(canvas, text, cy=CY, size=SIZE, max_width=960):
    def face(gold, sz):
        return ImageFont.truetype(font_path(gold), sz)

    sz, lines = layout_caption(text, size, max_width)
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
