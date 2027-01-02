import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

def cutout(src, dst, tol=34, border=12, upscale=2, keep_holes=False, extra_bg=None, min_frac=0.004):
    im = Image.open(src).convert("RGB")
    if upscale>1:
        im = im.resize((im.width*upscale, im.height*upscale), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    h,w,_=a.shape
    borderpx = np.concatenate([a[0],a[-1],a[:,0],a[:,-1]])
    bg = np.median(borderpx,axis=0)
    dist = np.sqrt(((a-bg)**2).sum(axis=2))
    similar = dist < tol
    if extra_bg is not None:
        for col,t in extra_bg:
            similar |= np.sqrt(((a-np.array(col))**2).sum(axis=2)) < t
    lab,n = ndimage.label(similar)
    edge_labels = set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]))) - {0}
    bgmask = np.isin(lab, list(edge_labels))
    fg = ~bgmask
    lab2,n2 = ndimage.label(fg)
    if n2>1:
        sizes = ndimage.sum(fg, lab2, range(1,n2+1))
        keep=[i+1 for i,s in enumerate(sizes) if s > min_frac*sizes.max()]
        fg = np.isin(lab2, keep)
    if not keep_holes:
        fg = ndimage.binary_fill_holes(fg)
    # smooth edges
    alpha = Image.fromarray((fg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.convert("RGBA"); rgba.putalpha(alpha)
    if border>0:
        # Transparent padding so a piece that touches the image edge still gets a rim there.
        pad = int(border*upscale*2) + 4
        padded = Image.new("RGBA", (rgba.width+2*pad, rgba.height+2*pad), (0,0,0,0))
        padded.paste(rgba, (pad, pad))
        rgba = padded
        alpha = rgba.getchannel("A")
        m = np.asarray(alpha)>128
        b = border*upscale
        dil = ndimage.distance_transform_edt(~m) <= b
        # irregular rim: perturb with noise
        rng=np.random.default_rng(3)
        nz = ndimage.gaussian_filter(rng.normal(0,1,m.shape), 6*upscale)
        dist_out = ndimage.distance_transform_edt(~m)
        dil = dist_out <= (b + nz*1.6*upscale)
        dil |= m
        rim = Image.fromarray((dil*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
        cream = Image.new("RGBA", rgba.size, (243,234,210,255)); cream.putalpha(rim)
        out = Image.alpha_composite(cream, rgba)
    else:
        out = rgba
    out = out.crop(out.getbbox())
    parent = os.path.dirname(os.path.expanduser(str(dst)))
    if parent:
        os.makedirs(parent, exist_ok=True)
    out.save(dst)
    return out

if __name__=="__main__":
    cutout(sys.argv[1], sys.argv[2], tol=float(sys.argv[3]) if len(sys.argv)>3 else 34, border=int(sys.argv[4]) if len(sys.argv)>4 else 12)
