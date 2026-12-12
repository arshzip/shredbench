import numpy as np, pickle, sys
from PIL import Image, ImageOps
F=pickle.load(open('feat.pkl','rb'))
fs=sorted(F)
DIRS=[(-1,0),(0,1),(1,0),(0,-1)]
def tf_point(pt,rot,flip,W,H):
    x,y=pt
    if rot==90: x,y=y,W-1-x; W2=H
    elif rot==180: x,y=W-1-x,H-1-y; W2=W
    elif rot==270: x,y=H-1-y,x; W2=H
    else: W2=W
    if flip: x=W2-1-x
    return np.array([x,y],float)
def state_tf(p,m,s):
    D=F[fs[p]]; c=D['c']; ci=D['ci2']; H,W=D['mask'].shape
    cr=[c[ci[k%4]] for k in range(s,s+4)]
    if m==0: TL,TR,BR,BL=cr
    else: TR,TL,BL,BR=cr
    best=None
    for rot in (0,90,180,270):
        for flip in (False,True):
            t=[tf_point(q,rot,flip,W,H) for q in (TL,TR,BR,BL)]
            W2,H2=(W,H) if rot in (0,180) else (H,W)
            tg=[(0,0),(W2,0),(W2,H2),(0,H2)]
            sc=sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(t,tg))
            if best is None or sc<best[0]: best=(sc,rot,flip,t)
    return best[1],best[2],best[3]
def upright(p,rot,flip):
    im=Image.open('/tmp/shredlab/L5/pieces/'+fs[p]).rotate(rot,expand=True)
    if flip: im=ImageOps.mirror(im)
    return im
def positions(grid):
    cells=list(grid); idx={c:i for i,c in enumerate(cells)}
    T={c:state_tf(*grid[c]) for c in cells}
    rows=[];bx=[];by=[]
    N=len(cells)
    for c in cells:
        for d,(a,b) in [(1,(1,0)),(2,(3,0))]:  # right: my TR,BR = nb TL,BL ; down: my BL,BR = nb TL,TR
            nb=(c[0]+DIRS[d][0],c[1]+DIRS[d][1])
            if nb not in grid: continue
            t1=T[c][2]; t2=T[nb][2]
            pairs=[(t1[1],t2[0]),(t1[2],t2[3])] if d==1 else [(t1[3],t2[0]),(t1[2],t2[1])]
            for u,v in pairs:
                r=np.zeros(N); r[idx[nb]]=1; r[idx[c]]=-1
                rows.append(r); bx.append(u[0]-v[0]); by.append(u[1]-v[1])
    r=np.zeros(N); r[0]=1; rows.append(r*10); bx.append(0); by.append(0)
    A=np.array(rows)
    X=np.linalg.lstsq(A,np.array(bx),rcond=None)[0]; Y=np.linalg.lstsq(A,np.array(by),rcond=None)[0]
    return {c:(X[idx[c]],Y[idx[c]],T[c][0],T[c][1]) for c in cells}
def render(grid,fn,label=False):
    P=positions(grid)
    xs=[v[0] for v in P.values()]; ys=[v[1] for v in P.values()]
    x0=min(xs)-5;y0=min(ys)-5
    W=int(max(xs)-x0+100);H=int(max(ys)-y0+100)
    canvas=Image.new('RGBA',(W,H),(60,90,60,255))
    from PIL import ImageDraw
    dr=ImageDraw.Draw(canvas)
    out={}
    for c,(x,y,rot,flip) in P.items():
        p=grid[c][0]
        im=upright(p,rot,flip)
        X=int(round(x-x0));Y=int(round(y-y0))
        canvas.alpha_composite(im,(X,Y))
        out[fs[p]]=dict(rot=rot,flip=bool(flip),x=X,y=Y,cell=c)
    if label:
        for c,(x,y,rot,flip) in P.items():
            dr.text((x-x0+20,y-y0+20),f"{c[0]},{c[1]}",fill=(255,0,0,255))
    canvas.save(fn)
    return out
if __name__=='__main__':
    cl=pickle.load(open(sys.argv[1],'rb'))
    i=int(sys.argv[2])
    render(cl[i],sys.argv[3],label=len(sys.argv)>4)
