import numpy as np
from collections import Counter
from sides import *
C=np.load('C.npy');d=np.load('sides.npz');Lp,Rp=d['Lp'],d['Rp']
gR=np.fromfile('gR.bin',np.float32).reshape(-1,56);gL=np.fromfile('gL.bin',np.float32).reshape(-1,56);lR=np.fromfile('lenR.bin',np.int32);lL=np.fromfile('lenL.bin',np.int32)
cn=Counter();c2=Counter();ex=[]
for n in range(937*8):
    if n%8>=4: continue
    p=gR[n][2:lR[n]-1]
    if (np.diff(p)!=0).sum()<6: continue
    for b in np.flatnonzero(abs(lL-lR[n])<=5):
        if b//8==n//8: continue
        for dy in (-1,0,1):
            r=np.arange(2,lL[b]-1);s=r+dy;k=(s>=2)&(s<=lR[n]-2);g=gL[b][r[k]]-gR[n][s[k]]
            if len(g)>12 and (g==g[0]).all(): cn[(int(lL[b]-lR[n]),dy)]+=1;ex.append((n,b,dy))
print(len(ex),cn)
for n,b,dy in ex[:12]:
    print(n,b,dy,'R',gR[n][:lR[n]+1].astype(int).tolist());print('          L',gL[b][:lL[b]+1].astype(int).tolist())
    a,oa=divmod(n,8);bb,ob=divmod(b,8);print(C[a,oa].tolist(),C[bb,ob].tolist())
