import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage

def noise(h,w,scale,seed):
    rng=np.random.default_rng(seed)
    small=rng.random((max(2,int(h/scale))+2, max(2,int(w/scale))+2))
    im=Image.fromarray((small*255).astype(np.uint8)).resize((w,h), Image.BICUBIC)
    return np.asarray(im).astype(np.float32)/255

def paper_texture(h,w,base,seed=1,strength=0.10,stains=0.08):
    base=np.array(base,dtype=np.float32)
    fine=np.random.default_rng(seed).normal(0,1,(h,w))
    fine=ndimage.gaussian_filter(fine,(0.6,0.6))
    fibers=ndimage.gaussian_filter(np.random.default_rng(seed+1).normal(0,1,(h,w)),(0.4,3.0))
    mid=noise(h,w,40,seed+2)-0.5
    big=noise(h,w,260,seed+3)-0.5
    v=1+strength*(0.5*fine+0.8*fibers)+stains*mid*2+stains*1.6*big*2
    # vignette
    yy,xx=np.mgrid[0:h,0:w]
    d=np.sqrt(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)
    v*=1-0.12*np.clip(d-0.5,0,1)
    img=base[None,None,:]*v[:,:,None]
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8))

def apply_paper_grain(im, strength=0.08, seed=5):
    a=np.asarray(im.convert("RGB")).astype(np.float32)
    h,w,_=a.shape
    fine=ndimage.gaussian_filter(np.random.default_rng(seed).normal(0,1,(h,w)),(0.6,0.6))
    mid=noise(h,w,50,seed+2)-0.5
    v=1+strength*fine+strength*1.5*mid
    a*=v[:,:,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
