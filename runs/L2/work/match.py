from PIL import Image, ImageOps; import os, numpy as np
fs=sorted(os.listdir('pieces'))
imgs={}
for f in fs:
    a=np.asarray(Image.open('pieces/'+f).convert('L')).astype(float)
    imgs[(f,False)]=a; imgs[(f,True)]=a[:,::-1]
keys=list(imgs)
def d(L,R):
    l=imgs[L]; r=imgs[R]
    # predict boundary: use last col and first col, also gradient extrapolation
    a=l[:,-1]; b=r[:,0]
    pa=2*l[:,-1]-l[:,-2]; pb=2*r[:,0]-r[:,1]
    return np.mean(np.abs(a-b))+0.5*np.mean(np.abs(pa-b))+0.5*np.mean(np.abs(pb-a))
blank=[f for f in fs if (imgs[(f,False)]<150).sum()==0]
ink=[f for f in fs if f not in blank]
import itertools
D={}
for L in keys:
    for R in keys:
        if L[0]!=R[0]: D[(L,R)]=d(L,R)
np.save('out/D.npy',D,allow_pickle=True)
# for each inked oriented strip, best right neighbor
for f in ink:
    for fl in (False,True):
        L=(f,fl)
        c=sorted(((D[(L,R)],R) for R in keys if R[0]!=f and R[0] in ink))
        print(f,fl, ['%s%s %.1f'%(r[0][:6],'F' if r[1] else '',v) for v,r in c[:3]])
