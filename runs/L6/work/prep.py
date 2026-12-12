from PIL import Image, ImageOps
import os,numpy as np,pickle
D='/tmp/shredlab/L6/pieces/'
fs=sorted(os.listdir(D))
L=72
def orient(im,rot,flip):
    o=im.rotate(rot,expand=True) if rot else im
    if flip: o=ImageOps.mirror(o)
    return o
def feats(a):
    m=a[...,3]>0
    g=a[...,:3].astype(float).mean(2)
    H,W=m.shape
    ys,xs=np.nonzero(m)
    P=np.stack([xs,ys],1)
    C={}
    for nm,(sx,sy) in zip(['TL','TR','BR','BL'],[(-1,-1),(1,-1),(1,1),(-1,1)]):
        s=sx*P[:,0]+sy*P[:,1]; C[nm]=P[np.argmax(s)]
    rowany=m.any(1); colany=m.any(0)
    rmax=np.where(rowany, W-1-np.argmax(m[:,::-1],1), -1)
    rmin=np.where(rowany, np.argmax(m,1), -1)
    cmax=np.where(colany, H-1-np.argmax(m[::-1,:],0), -1)
    cmin=np.where(colany, np.argmax(m,0), -1)
    def side(y0,y1,prof,inward,vert):
        # returns profile and pixel arrays indexed k from y0
        P_=np.full(L,np.nan); X=np.full(L,np.nan)
        for k in range(L):
            y=y0+k
            if y>y1-3: break
            if k<3: continue
            if vert:
                if y<0 or y>=H or prof[y]<0: continue
                x=prof[y]; P_[k]=x
                xi=[x+inward, x+2*inward]
                X[k]=np.mean([g[y,xx] for xx in xi if 0<=xx<W and m[y,xx]])
            else:
                if y<0 or y>=W or prof[y]<0: continue
                yy=prof[y]; P_[k]=yy
                yi=[yy+inward, yy+2*inward]
                X[k]=np.mean([g[q,y] for q in yi if 0<=q<H and m[q,y]])
        return P_,X
    E=side(C['TR'][1],C['BR'][1],rmax,-1,True)
    Wd=side(C['TL'][1],C['BL'][1],rmin,1,True)
    N=side(C['TL'][0],C['TR'][0],cmin,1,False)
    S=side(C['BL'][0],C['BR'][0],cmax,-1,False)
    return dict(C=C,E=E,W=Wd,N=N,S=S)
out=[]
for f in fs:
    im=Image.open(D+f).convert('RGBA')
    for o in range(8):
        rot=(o%4)*90; flip=o>=4
        a=np.array(orient(im,rot,flip))
        F=feats(a); F['f']=f; F['o']=o; F['shape']=a.shape[:2]
        out.append(F)
pickle.dump(out,open('/tmp/shredlab/L6/out/feats.pkl','wb'))
print(len(out))
