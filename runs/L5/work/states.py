import numpy as np,pickle
from PIL import Image, ImageOps
from scipy.ndimage import map_coordinates
from render import state_tf, F, fs
# For each piece and each (rot,flip) compute upright image and corners.
K=20; N=40
def corners_upright(p,rot,flip):
    # find state (m,s) giving this rot/flip
    for m in (0,1):
        for s in range(4):
            r,fl,t=state_tf(p,m,s)
            if r==rot and fl==flip: return (m,s),t
    return None,None
ST=[]  # list of dicts
for p,f in enumerate(fs):
    for rot in (0,90,180,270):
        for flip in (False,True):
            ms,t=corners_upright(p,rot,flip)
            if ms is None: print('missing',p,rot,flip); continue
            im=Image.open('/tmp/shredlab/L5/pieces/'+f).rotate(rot,expand=True)
            if flip: im=ImageOps.mirror(im)
            a=np.array(im).astype(float); m=a[...,3]>0
            g=a[...,:3].mean(2); g[~m]=248
            ink=np.clip((235-g)/200,0,1)
            H,W=m.shape
            TL,TR,BR,BL=t
            feats={}
            # rows/cols boundary extents
            def rightmost(y):
                y=int(round(np.clip(y,0,H-1))); xs=np.nonzero(m[y])[0]; return xs.max() if len(xs) else np.nan
            def leftmost(y):
                y=int(round(np.clip(y,0,H-1))); xs=np.nonzero(m[y])[0]; return xs.min() if len(xs) else np.nan
            def bottommost(x):
                x=int(round(np.clip(x,0,W-1))); ys=np.nonzero(m[:,x])[0]; return ys.max() if len(ys) else np.nan
            def topmost(x):
                x=int(round(np.clip(x,0,W-1))); ys=np.nonzero(m[:,x])[0]; return ys.min() if len(ys) else np.nan
            rowprof=(ink*m).sum(1)/np.maximum(m.sum(1),1)
            colprof=(ink*m).sum(0)/np.maximum(m.sum(0),1)
            for side,(A,B,fn,vert,sgn) in dict(R=(TR,BR,rightmost,True,-1),L=(TL,BL,leftmost,True,1),
                                            B=(BL,BR,bottommost,False,-1),T=(TL,TR,topmost,False,1)).items():
                ts=np.linspace(0.05,0.95,K); tn=np.linspace(0.04,0.96,N)
                if vert:
                    ys=A[1]+ts*(B[1]-A[1]); xc=A[0]+ts*(B[0]-A[0])
                    prof=np.array([fn(y) for y in ys])-xc
                    yn=A[1]+tn*(B[1]-A[1]); xb=np.array([fn(y) for y in yn])
                    s1=map_coordinates(ink,[yn,xb+sgn*2],order=1,mode='nearest')
                    s2=map_coordinates(ink,[yn,xb+sgn*4],order=1,mode='nearest')
                    pr=np.interp(yn,np.arange(H),rowprof)
                else:
                    xs=A[0]+ts*(B[0]-A[0]); yc=A[1]+ts*(B[1]-A[1])
                    prof=np.array([fn(x) for x in xs])-yc
                    xn=A[0]+tn*(B[0]-A[0]); yb=np.array([fn(x) for x in xn])
                    s1=map_coordinates(ink,[yb+sgn*2,xn],order=1,mode='nearest')
                    s2=map_coordinates(ink,[yb+sgn*4,xn],order=1,mode='nearest')
                    pr=np.interp(xn,np.arange(W),colprof)
                feats[side]=dict(v=np.array(B)-np.array(A),prof=np.nan_to_num(prof),s1=s1,s2=s2,pr=pr)
            ST.append(dict(p=p,rot=rot,flip=flip,ms=ms,corners=t,feats=feats,inktot=(ink*m).sum()))
pickle.dump(ST,open('states.pkl','wb'))
print(len(ST))
