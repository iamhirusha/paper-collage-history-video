import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W,H,FPS=1080,1920,30

def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def lerp(a,b,t): return a+(b-a)*t
def ease_out_cubic(t): t=clamp(t); return 1-(1-t)**3
def ease_in_cubic(t): t=clamp(t); return t**3
def ease_in_out(t):
    t=clamp(t); return 4*t**3 if t<0.5 else 1-(-2*t+2)**3/2
def ease_out_back(t, s=1.70158):
    t=clamp(t); t-=1
    return 1+t*t*((s+1)*t+s)
def ease_out_back_soft(t): return ease_out_back(t, 1.2)
def prog(t, start, dur):
    if dur<=0: return 1.0 if t>=start else 0.0
    return clamp((t-start)/dur)

class Sprite:
    def __init__(self, img, anchor=(0.5,0.5)):
        self.img=img.convert("RGBA")
        self.anchor=anchor
    @staticmethod
    def load(path, anchor=(0.5,0.5)):
        return Sprite(Image.open(path), anchor)

def paste_sprite(canvas, spr, x, y, scale=1.0, rot=0.0, opacity=1.0, shadow=True, shadow_off=(10,14), shadow_blur=12, shadow_alpha=0.38, flip=False):
    if opacity<=0.003 or scale<=0.003: return
    im=spr.img
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    w=max(1,int(round(im.width*scale))); h=max(1,int(round(im.height*scale)))
    im=im.resize((w,h), Image.BICUBIC if scale<1 else Image.LANCZOS)
    ax,ay=spr.anchor
    if flip: ax=1-ax
    # rotate around anchor
    if abs(rot)>0.01:
        # expand
        im2=im.rotate(rot, resample=Image.BICUBIC, expand=True)
        # compute anchor position after rotation
        cx,cy=w*ax,h*ay
        ang=math.radians(-rot)  # PIL rotates counter-clockwise for positive
        # PIL rotate positive is counter-clockwise; in image coords y down, clockwise is negative angle... handle via corners
        dx,dy=cx-w/2, cy-h/2
        th=math.radians(rot)
        # PIL's rotate: positive angle rotates counter-clockwise visually
        rx=dx*math.cos(th)+dy*math.sin(th)
        ry=-dx*math.sin(th)+dy*math.cos(th)
        nax=im2.width/2+rx; nay=im2.height/2+ry
        im=im2
    else:
        nax,nay=w*ax,h*ay
    px=int(round(x-nax)); py=int(round(y-nay))
    if shadow:
        a=im.getchannel("A")
        sh=Image.new("RGBA", im.size, (25,15,8,0))
        sh.putalpha(a.point(lambda v:int(v*shadow_alpha*opacity)))
        pad=int(shadow_blur*3)
        big=Image.new("RGBA",(im.width+pad*2, im.height+pad*2),(0,0,0,0))
        big.paste(sh,(pad,pad))
        big=big.filter(ImageFilter.GaussianBlur(shadow_blur))
        canvas.alpha_composite(big, (px+int(shadow_off[0])-pad, py+int(shadow_off[1])-pad))
    if opacity<0.999:
        im=im.copy()
        im.putalpha(im.getchannel("A").point(lambda v:int(v*opacity)))
    canvas.alpha_composite(im,(px,py))

# ---------- entrance helpers ----------
def enter_slide(t, t0, dur, x_from, x_to, ease=ease_out_back_soft):
    p=prog(t,t0,dur)
    return lerp(x_from,x_to,ease(p)), p
def enter_drop(t, t0, dur, y_from, y_to):
    p=prog(t,t0,dur)
    return lerp(y_from,y_to,ease_out_back(p,1.4)), p
def pop_scale(t, t0, dur, s=1.0):
    p=prog(t,t0,dur)
    if p<=0: return 0.0
    return s*ease_out_back(p,2.0)
def idle_bob(t, amp=6, period=3.2, phase=0.0):
    return amp*math.sin(2*math.pi*(t/period)+phase)
def idle_rot(t, amp=1.2, period=4.0, phase=0.0):
    return amp*math.sin(2*math.pi*(t/period)+phase)
