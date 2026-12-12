import cv2, numpy as np, os, pickle, itertools
from PIL import Image
d='/tmp/shredlab/L5/pieces'
fs=sorted(os.listdir(d))
K=24
def maxquad(h):
    n=len(h); best=-1; bq=None
    P=h.astype(float)
    idx=list(itertools.combinations(range(n),4))
    idx=np.array(idx)
    A=P[idx[:,0]];B=P[idx[:,1]];C=P[idx[:,2]];D=P[idx[:,3]]
    x=np.stack([A,B,C,D],1)
    area=0.5*np.abs(np.sum(x[:,:,0]*np.roll(x[:,:,1],-1,1)-np.roll(x[:,:,0],-1,1)*x[:,:,1],1))
    return idx[area.argmax()]
out={}
for f in fs:
    a=np.array(Image.open(os.path.join(d,f)))
    m=(a[...,3]>0).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=len)[:,0,:]  # (N,2) x,y
    hull=cv2.convexHull(c,returnPoints=False)[:,0]
    hull=np.sort(hull)
    if len(hull)>40:
        # subsample hull by keeping approxPoly
        hp=c[hull]
        ap=cv2.approxPolyDP(hp.reshape(-1,1,2),1.0,True)[:,0,:]
        # map back indices
        hl=[hull[np.argmin(((hp-p)**2).sum(1))] for p in ap]
        hull=np.sort(np.array(hl))
    q=maxquad(c[hull])
    ci=np.sort(hull[q])  # contour indices of corners, contour order
    out[f]=dict(img=a,mask=m,contour=c,ci=ci)
pickle.dump(out,open('feat.pkl','wb'))
# draw check montage
import math
sub=fs[:48]
cell=100;cols=8
M=np.full((6*cell,cols*cell,3),(120,160,120),np.uint8)
for i,f in enumerate(sub):
    a=out[f]['img'];x=(i%cols)*cell;y=(i//cols)*cell
    rgb=a[...,:3].copy(); rgb[a[...,3]==0]=(120,160,120)
    for k in out[f]['ci']:
        px,py=out[f]['contour'][k]
        cv2.circle(rgb,(int(px),int(py)),3,(255,0,0),-1)
    M[y:y+a.shape[0],x:x+a.shape[1]]=rgb
Image.fromarray(M).save('cornercheck.png')
