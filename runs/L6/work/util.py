from PIL import Image, ImageOps
import os,numpy as np,pickle
D='/tmp/shredlab/L6/pieces/'
fs=sorted(os.listdir(D))
_cache={}
def oimg(idx):
    if idx in _cache: return _cache[idx]
    f=fs[idx//8]; o=idx%8
    im=Image.open(D+f).convert('RGBA')
    r=(o%4)*90
    if r: im=im.rotate(r,expand=True)
    if o>=4: im=ImageOps.mirror(im)
    _cache[idx]=im
    return im
def render(placements,scale=1,bg=(255,0,255)):
    # placements: list of (idx,x,y)
    xs=[x for _,x,_ in placements]; ys=[y for _,_,y in placements]
    x0=min(xs); y0=min(ys)
    W=int(max(x+oimg(i).width for i,x,_ in placements)-x0); H=int(max(y+oimg(i).height for i,_,y in placements)-y0)
    M=Image.new('RGB',(W,H),bg)
    for i,x,y in placements:
        im=oimg(i); M.paste(im,(int(x-x0),int(y-y0)),im)
    if scale!=1: M=M.resize((W*scale,H*scale),Image.NEAREST)
    return M
