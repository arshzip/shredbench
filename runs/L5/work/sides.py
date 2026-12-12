import numpy as np, pickle, cv2
from scipy.ndimage import map_coordinates
F=pickle.load(open('feat.pkl','rb'))
fs=sorted(F)
K=24; N=48; INSET=[2.0,4.0]
S={}  # per piece: list of 4 sides dicts
def signed_area(p):
    x,y=p[:,0],p[:,1]; return 0.5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
for f in fs:
    D=F[f]; c=D['contour'].astype(float); ci=list(D['ci'])
    if signed_area(c)<0:  # make clockwise visually (y down => positive area is clockwise)
        c=c[::-1]; n=len(c); ci=sorted([(n-1-k) for k in ci])
    D['c']=c; D['ci2']=ci
    a=D['img'].astype(float)
    gray=a[...,:3].mean(2); gray[a[...,3]==0]=248.0
    dark=np.clip((240-gray)/200,0,1)
    cen=c.mean(0)
    sides=[]
    for k in range(4):
        i0=ci[k]; i1=ci[(k+1)%4]
        seg=c[i0:i1+1] if i1>i0 else np.vstack([c[i0:],c[:i1+1]])
        P0=c[i0];P1=c[i1]; v=P1-P0; L=np.linalg.norm(v); u=v/L
        nrm=np.array([u[1],-u[0]])  # candidate outward
        if np.dot((P0+P1)/2-cen,nrm)<0: nrm=-nrm
        rel=seg-P0; tt=rel@u/L; off=rel@nrm
        o=np.argsort(tt); tt=tt[o]; off=off[o]
        ts=np.linspace(0.04,0.96,K)
        prof=np.interp(ts,tt,off)
        tn=np.linspace(0.03,0.97,N)
        offn=np.interp(tn,tt,off)
        pts=P0[None]+tn[:,None]*v[None]+offn[:,None]*nrm[None]
        strips=[]
        for d in INSET:
            q=pts-d*nrm[None]
            strips.append(map_coordinates(dark,[q[:,1],q[:,0]],order=1,mode='nearest'))
        sides.append(dict(L=L,prof=prof,strip=np.array(strips),P0=P0,P1=P1,u=u,nrm=nrm))
    S[f]=sides
pickle.dump(S,open('sides.pkl','wb'))
pickle.dump(F,open('feat.pkl','wb'))
Ls=np.array([[s['L'] for s in S[f]] for f in fs])
print(np.percentile(Ls,[0,5,50,95,100]))
pr=np.array([[np.abs(s['prof']).max() for s in S[f]] for f in fs])
print('prof amp',np.percentile(pr,[0,5,25,50,75,95,100]))
