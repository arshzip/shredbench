from common import *
from PIL import ImageDraw
import sys
OJ=json.load(open(D+'out/orient.json')); O=OJ['orient']
EX={}  # explicit orientation overrides
def ori(i):
    f=fs[i]
    if i in EX: return EX[i]
    return tuple(O.get(f,[0,False]))
def render(L,path,gap=2,label=True,scale=1):
    xs=[x for x,y in L.values()]; ys=[y for x,y in L.values()]
    x0,y0=min(xs),min(ys)
    W=(max(xs)-x0+1)*(63+gap); H=(max(ys)-y0+1)*(63+gap)
    M=Image.new('RGB',(W,H),(255,200,200)); d=ImageDraw.Draw(M)
    for i,(x,y) in L.items():
        M.paste(orient(load(fs[i]),*ori(i)),((x-x0)*(63+gap),(y-y0)*(63+gap)))
        if label: d.text(((x-x0)*(63+gap)+44,(y-y0)*(63+gap)+52),str(i),fill=(255,0,0))
    if scale!=1: M=M.resize((int(W*scale),int(H*scale)))
    M.save(path)
