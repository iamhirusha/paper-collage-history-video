import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
from paper import paper_texture

CREAM=(243,234,210)

def _noise_edge(n, seed, amp, smooth=8):
    rng=np.random.default_rng(seed)
    v=ndimage.gaussian_filter(rng.normal(0,1,n+2*smooth), smooth)[smooth:-smooth]
    v=v/(np.abs(v).max()+1e-6)
    return v*amp

def wavy_strip(w, h, base, seed=1, top_amp=18, bottom_amp=0, waves=3, color_jitter=0.0, strength=0.10):
    """A horizontal paper strip with a wavy/torn top edge (and optional bottom). Returns RGBA."""
    pad=int(max(top_amp,bottom_amp)+30)
    H=h+pad*2
    tex=paper_texture(H,w,base,seed=seed,strength=strength,stains=0.06).convert("RGBA")
    mask=np.zeros((H,w),dtype=bool)
    xs=np.arange(w)
    top=pad + top_amp*0.0
    if top_amp>0:
        top = pad + top_amp*(0.5+0.5*np.sin(xs/w*2*math.pi*waves + seed)) + _noise_edge(w, seed+3, top_amp*0.35, 10)
    else:
        top = np.zeros(w)+pad
    if bottom_amp>0:
        bot = pad+h - bottom_amp*(0.5+0.5*np.sin(xs/w*2*math.pi*(waves+1) + seed*2)) + _noise_edge(w, seed+7, bottom_amp*0.35, 10)
    else:
        bot = np.zeros(w)+pad+h
    for x in range(w):
        mask[int(top[x]):int(bot[x]), x]=True
    alpha=Image.fromarray((mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    tex.putalpha(alpha)
    return tex.crop((0,0,w,H))

def cloud(w=420, h=170, seed=1, color=(246,238,218)):
    """Layered paper cloud: cream paper with scalloped outline."""
    S=2
    W,H=w*S,h*S
    mask=Image.new("L",(W,H),0)
    d=ImageDraw.Draw(mask)
    rng=np.random.default_rng(seed)
    base_y=H*0.72
    d.rounded_rectangle([W*0.06, base_y-H*0.22, W*0.94, base_y+H*0.12], radius=H*0.15, fill=255)
    n=5
    for i in range(n):
        cx=W*(0.16+0.68*i/(n-1))
        r=H*(0.22+0.16*math.sin(math.pi*(i+0.5)/n)) * (0.9+0.2*rng.random())
        cy=base_y-H*0.18 - r*0.35
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=255)
    m=np.asarray(mask)>128
    # torn irregularity
    dist=ndimage.distance_transform_edt(~m)
    tex=paper_texture(H,W,color,seed=seed+10,strength=0.08,stains=0.05).convert("RGBA")
    alpha=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
    tex.putalpha(alpha)
    # subtle inner shading line like layered paper
    inner=ndimage.binary_erosion(m, iterations=10*S//2)
    edge=m & ~inner
    return tex.resize((w,h), Image.LANCZOS)

def disc(d_px=300, color=(236,190,70), seed=2, ring=None):
    S=2
    D=d_px*S
    tex=paper_texture(D,D,color,seed=seed,strength=0.09,stains=0.05).convert("RGBA")
    mask=Image.new("L",(D,D),0)
    ImageDraw.Draw(mask).ellipse([4,4,D-5,D-5], fill=255)
    if ring:
        dd=ImageDraw.Draw(tex)
    tex.putalpha(mask.filter(ImageFilter.GaussianBlur(1)))
    return tex.resize((d_px,d_px), Image.LANCZOS)

def add_rim(rgba, border=12, color=CREAM, seed=3, irregular=True):
    a=np.asarray(rgba.getchannel("A"))>128
    dist=ndimage.distance_transform_edt(~a)
    if irregular:
        rng=np.random.default_rng(seed)
        nz=ndimage.gaussian_filter(rng.normal(0,1,a.shape), 7)
        nz=nz/(np.abs(nz).max()+1e-6)
        dil=dist <= border*(1+0.18*nz)
    else:
        dil=dist<=border
    dil|=a
    rim=Image.fromarray((dil*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
    cream=Image.new("RGBA", rgba.size, color+(255,)); cream.putalpha(rim)
    out=Image.alpha_composite(cream, rgba)
    return out

def brick_building(w=360, h=420, seed=1, wall=(158,70,48), roof=(92,52,38), floors=2, cols=3, roof_type="gable", chimneys=1, door=True, rim=10):
    """Flat illustrated colonial brick building as a paper cutout."""
    S=2
    W,H=w*S,h*S
    roof_h=int(H*0.22)
    img=Image.new("RGBA",(W,H),(0,0,0,0))
    walltex=paper_texture(H,W,wall,seed=seed,strength=0.10,stains=0.06).convert("RGBA")
    d=ImageDraw.Draw(walltex)
    # bricks
    bh=int(16*S); bw=int(38*S)
    mortar=tuple(int(c*0.72) for c in wall)
    rng=np.random.default_rng(seed)
    for row,y in enumerate(range(roof_h, H, bh)):
        d.line([0,y,W,y], fill=mortar+(255,), width=2)
        off = (bw//2) if row%2 else 0
        for x in range(-bw, W+bw, bw):
            xx=x+off
            d.line([xx,y,xx,y+bh], fill=mortar+(255,), width=2)
            if rng.random()<0.18:
                d.rectangle([xx+3,y+3,xx+bw-3,y+bh-3], fill=tuple(int(c*rng.uniform(0.85,1.12)) for c in wall)+(255,))
    mask=Image.new("L",(W,H),0)
    md=ImageDraw.Draw(mask)
    md.rectangle([0,roof_h,W,H], fill=255)
    walltex.putalpha(mask)
    img.alpha_composite(walltex)
    # roof
    rooftex=paper_texture(H,W,roof,seed=seed+5,strength=0.10,stains=0.05).convert("RGBA")
    rmask=Image.new("L",(W,H),0)
    rd=ImageDraw.Draw(rmask)
    if roof_type=="gable":
        rd.polygon([(0,roof_h+6),(W//2,0),(W,roof_h+6)], fill=255)
    else:
        rd.polygon([(0,roof_h+6),(int(W*0.12),int(roof_h*0.25)),(int(W*0.88),int(roof_h*0.25)),(W,roof_h+6)], fill=255)
    # roof tile lines, clipped to the roof shape so they do not run past the edges
    lines=Image.new("RGBA",(W,H),(0,0,0,0))
    rd2=ImageDraw.Draw(lines)
    for y in range(int(roof_h*0.3), roof_h+6, int(12*S)):
        rd2.line([0,y,W,y], fill=tuple(int(c*0.75) for c in roof)+(200,), width=2)
    lines.putalpha(Image.fromarray(np.minimum(np.asarray(lines.getchannel("A")), np.asarray(rmask)).astype(np.uint8)))
    rooftex.putalpha(rmask)
    rooftex.alpha_composite(lines)
    img.alpha_composite(rooftex)
    # chimneys
    for c in range(chimneys):
        cx=int(W*(0.22+0.56*(c/(max(1,chimneys-1)) if chimneys>1 else 0.5)))
        cw=int(W*0.07); ch=int(roof_h*0.75)
        top = int(roof_h*0.35) if roof_type=="gable" else int(roof_h*0.05)
        chim=paper_texture(ch+10,cw,tuple(int(v*0.9) for v in wall),seed=seed+c+9).convert("RGBA")
        img.alpha_composite(chim,(cx-cw//2, max(0,top-ch//2)))
        dd=ImageDraw.Draw(img)
        dd.rectangle([cx-cw//2-4, max(0,top-ch//2)-6, cx+cw//2+4, max(0,top-ch//2)+6], fill=(60,40,30,255))
    d=ImageDraw.Draw(img)
    # windows
    win_w=int(W*0.13); win_h=int(H*0.16)
    top0=roof_h+int(H*0.08)
    rows = floors
    for r in range(rows):
        for c in range(cols):
            if door and r==rows-1 and c==cols//2:
                continue
            cx=int(W*(c+0.5)/cols); cy=top0 + r*int((H-top0-int(H*0.06))/rows)
            x0=cx-win_w//2; y0=cy
            d.rectangle([x0-6,y0-6,x0+win_w+6,y0+win_h+6], fill=(232,222,196,255))
            d.rectangle([x0,y0,x0+win_w,y0+win_h], fill=(52,62,70,255))
            d.line([cx,y0,cx,y0+win_h], fill=(220,210,185,255), width=3)
            for k in range(1,3):
                yy=y0+k*win_h//3
                d.line([x0,yy,x0+win_w,yy], fill=(220,210,185,255), width=3)
            # shutters
            d.rectangle([x0-6-int(win_w*0.32),y0-6,x0-8,y0+win_h+6], fill=(38,58,52,255))
            d.rectangle([x0+win_w+8,y0-6,x0+win_w+6+int(win_w*0.32),y0+win_h+6], fill=(38,58,52,255))
    if door:
        dw=int(W*0.14); dh=int(H*0.2)
        cx=W//2
        d.rectangle([cx-dw//2-6,H-dh-6,cx+dw//2+6,H], fill=(232,222,196,255))
        d.rectangle([cx-dw//2,H-dh,cx+dw//2,H], fill=(70,44,28,255))
        d.arc([cx-dw//2,H-dh-dw//2,cx+dw//2,H-dh+dw//2], 180, 360, fill=(232,222,196,255), width=6)
    out=img.resize((w,h), Image.LANCZOS)
    if rim>0:
        out=add_rim(out, rim, seed=seed)
    return out

def wharf(w=1080, h=260, seed=4, color=(124,86,52)):
    S=2
    W,H=w*S,h*S
    img=paper_texture(H,W,color,seed=seed,strength=0.11,stains=0.06).convert("RGBA")
    d=ImageDraw.Draw(img)
    plank=int(46*S)
    for y in range(0,H,plank):
        d.line([0,y,W,y], fill=(70,46,26,255), width=4)
        rng=np.random.default_rng(seed+y)
        for x in range(int(rng.integers(0,200)), W, int(300*S)):
            d.line([x,y,x,y+plank], fill=(70,46,26,255), width=4)
    # posts
    return img.resize((w,h), Image.LANCZOS)

def leaf_pile(w=300, h=120, seed=5):
    S=2
    W,H=w*S,h*S
    img=Image.new("RGBA",(W,H),(0,0,0,0))
    d=ImageDraw.Draw(img)
    rng=np.random.default_rng(seed)
    for i in range(160):
        cx=rng.normal(W/2, W*0.2); cy=rng.normal(H*0.62, H*0.16)
        if not (0<cx<W and 0<cy<H): continue
        L=rng.uniform(10,22)*S/1.5; a=rng.uniform(0,math.pi)
        col=tuple(int(v) for v in rng.choice([[48,34,22],[70,48,28],[36,28,20],[88,60,32]]))
        dx,dy=math.cos(a)*L/2, math.sin(a)*L/2
        px,py=-math.sin(a)*L*0.22, math.cos(a)*L*0.22
        d.polygon([(cx-dx,cy-dy),(cx+px,cy+py),(cx+dx,cy+dy),(cx-px,cy-py)], fill=col+(255,))
    return img.resize((w,h), Image.LANCZOS)
