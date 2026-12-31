from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from paper import paper_texture
import os
import zlib
from pathlib import Path

def _font(name):
    roots = [
        Path(__file__).resolve().parent.parent / "assets" / "fonts",
        Path("/usr/share/fonts/truetype/sand-box/custom/Source Serif Pro"),
        Path("/usr/share/fonts/truetype/liberation"),
    ]
    for root in roots:
        cand = root / name
        if cand.exists():
            return str(cand)
    for cand in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ]:
        if os.path.exists(cand):
            return cand
    raise FileNotFoundError("No serif font found. Put Source Serif Pro in assets/fonts.")

SERIF_B = _font("SourceSerifPro-Bold.ttf")
SERIF = _font("SourceSerifPro-Regular.ttf")

def paper_label(text, size=46, pad_x=30, pad_y=14, fill=(238,226,196), ink=(70,40,22), border=(120,80,45)):
    f=ImageFont.truetype(SERIF_B, size)
    tmp=ImageDraw.Draw(Image.new("RGB",(10,10)))
    tw=tmp.textlength(text, font=f)
    asc,desc=f.getmetrics()
    w=int(tw+pad_x*2); h=int(asc+desc+pad_y*2)
    lab=paper_texture(h,w,fill,seed=zlib.crc32(text.encode("utf-8")) % 1000,strength=0.08,stains=0.05).convert("RGBA")
    d=ImageDraw.Draw(lab)
    d.rounded_rectangle([3,3,w-4,h-4], radius=10, outline=border+(255,), width=3)
    d.text((pad_x, pad_y), text, font=f, fill=ink+(255,))
    # alpha rounded
    mask=Image.new("L",(w,h),0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,w-1,h-1], radius=12, fill=255)
    lab.putalpha(mask)
    return lab

def pin(color=(190,40,36), h=120):
    w=int(h*0.72)
    im=Image.new("RGBA",(w+20,h+20),(0,0,0,0))
    d=ImageDraw.Draw(im)
    cx=w/2+10; r=w/2
    cy=r+10
    d.polygon([(cx-r*0.78, cy+r*0.55),(cx+r*0.78, cy+r*0.55),(cx, h+8)], fill=color+(255,))
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color+(255,), outline=(90,15,12,255), width=3)
    d.ellipse([cx-r*0.38, cy-r*0.38, cx+r*0.38, cy+r*0.38], fill=(250,240,220,255))
    return im
