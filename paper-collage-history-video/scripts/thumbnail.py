#!/usr/bin/env python3
"""Make the 1080x1920 thumbnail: a strong frame plus a big two-line serif title.

Usage:
  python thumbnail.py frame_without_caption.jpg thumbnail.jpg "ICE ACROSS" "THE OCEAN"

The frame must not contain the burned-in narration caption; render that moment
again without captions. Line 1 is bold white, line 2 is gold italic, both with a
heavy black outline, centered in the upper part of the frame. The title is
shrunk if needed so it stays inside the center of the frame.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from captions import font_path  # noqa: E402
from aged import cover_fill  # noqa: E402

W, H = 1080, 1920


def _text(layer, shadow, xy, text, font, fill, stroke):
    ImageDraw.Draw(shadow).text((xy[0] + 3, xy[1] + 8), text, font=font, fill=(0, 0, 0, 220),
                                stroke_width=stroke, stroke_fill=(0, 0, 0, 220))
    ImageDraw.Draw(layer).text(xy, text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))


def make_thumbnail(frame, line1, line2="", top=170, size=150, max_width=900, stroke=12):
    im = cover_fill(Image.open(frame) if not isinstance(frame, Image.Image) else frame).convert("RGBA")
    bold = ImageFont.truetype(font_path(False), size)
    ital = ImageFont.truetype(font_path(True), size)
    d = ImageDraw.Draw(im)
    while size > 60 and max(d.textlength(line1, font=bold), d.textlength(line2, font=ital) if line2 else 0) > max_width:
        size -= 4
        bold = ImageFont.truetype(font_path(False), size)
        ital = ImageFont.truetype(font_path(True), size)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    y = top
    for text, font, fill in ((line1, bold, (255, 255, 255, 255)), (line2, ital, (255, 214, 90, 255))):
        if not text:
            continue
        tw = d.textlength(text, font=font)
        _text(layer, shadow, ((W - tw) / 2, y), text, font, fill, stroke)
        y += int(size * 1.18)
    im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(5)))
    im.alpha_composite(layer)
    return im.convert("RGB")


def main():
    if len(sys.argv) < 4:
        raise SystemExit(__doc__.strip())
    frame, out, line1 = sys.argv[1:4]
    line2 = sys.argv[4] if len(sys.argv) > 4 else ""
    Path(out).expanduser().parent.mkdir(parents=True, exist_ok=True)
    make_thumbnail(frame, line1, line2).save(out, quality=93)
    print(out)


if __name__ == "__main__":
    main()
