import numpy as np,sys,pickle
from PIL import Image
sys.path.insert(0,'/tmp/shredlab/L7/out')
from dgroup import MAT
P=pickle.load(open('/tmp/shredlab/L7/out/P.pkl','rb'))
fs=sorted(P)
ORS=[(r,f) for f in (False,True) for r in (0,90,180,270)]
def orient(a,o):
    rot,flip=ORS[o]
    b=np.rot90(a,k=rot//90)
    if flip: b=b[:,::-1]
    return np.ascontiguousarray(b)
def render(m,out,S=24,scale=1,G=0):
    """m: {p:((cx,cy),o)} ; G global orientation index applied to whole cluster"""
    cells={}
    for p,(c,o) in m.items():
        c2=tuple(MAT[G]@np.array(c)); from dgroup import MUL
        cells[p]=(c2,MUL[G,o])
    xs=[c[0] for c,o in cells.values()];ys=[c[1] for c,o in cells.values()]
    x0,y0=min(xs),min(ys); W=(max(xs)-x0+1)*S+10; H=(max(ys)-y0+1)*S+10
    im=Image.new('RGB',(W,H),(255,0,255))
    for p,(c,o) in cells.items():
        a=orient(P[fs[p]],o).astype(np.uint8); t=Image.fromarray(a,'RGBA')
        X=(c[0]-x0)*S+(S-a.shape[1])//2; Y=(c[1]-y0)*S+(S-a.shape[0])//2
        im.paste(t,(X,Y),t)
    if scale!=1: im=im.resize((int(W*scale),int(H*scale)),Image.LANCZOS)
    im.save(out)
