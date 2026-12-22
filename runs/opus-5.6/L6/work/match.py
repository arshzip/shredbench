from sides import *
from scipy.optimize import brentq
from scipy.stats import norm
import scipy.ndimage as nd
N=len(P)
# unclipped luminance level per piece
def cens(mu,s=6.2): 
    z=(255.5-mu)/s; return mu*norm.cdf(z)-s*norm.pdf(z)+255*(1-norm.cdf(z))
mus=np.linspace(225,270,4001); ce=cens(mus)
R=np.load('R.npy'); lev=np.stack([np.interp(R[:,c],ce,mus) for c in range(3)],1)
print(lev.min(0),lev.max(0)); d=lev-lev.mean(1,keepdims=True); print(d.mean(0),d.std(0))
off=d.mean(0); LEV=((lev-off)*[.25,.3,.45]).sum(1); np.save('LEV.npy',LEV)
d=np.load('sides.npz');Lp,Rp,H,W,Li,Ri=[d[k] for k in ['Lp','Rp','H','W','Li','Ri']]
C=np.zeros((N,8,4,2)) # TL TR BR BL (x,y)
for i,p in enumerate(P):
    for o in range(8):
        q=orient(p,o)[...,3]>0;yy,xx=np.nonzero(q)
        for k,(a,b) in enumerate([(-1,-1),(1,-1),(1,1),(-1,1)]):
            s=a*xx+b*yy;j=np.flatnonzero(s==s.max());C[i,o,k]=[xx[j].mean(),yy[j].mean()]
np.save('C.npy',C)
# resample sides: rows relative to top corner of the side, index 0..K
K=56
def side(prof,ink,cy0,cy1,med):
    g=np.full((N*8,K),np.nan,np.float32);a=np.full((N*8,K),np.nan,np.float32)
    for n in range(N*8):
        i,o=divmod(n,8);y0=int(round(cy0[i,o]));y1=int(round(cy1[i,o]))
        g[n,:y1-y0+1]=prof[i,o,y0:y1+1]
        v=np.nanmean(ink[i,o,y0:y1+1,:2],1);a[n,:y1-y0+1]=np.clip((med[i]-12-v)/200,0,1)
    return g,a
med=np.array([np.median(lumi(p)[p[...,3]>0]) for p in P]);med=np.maximum(med,235)
gR,aR=side(Rp,Ri,C[:,:,1,1],C[:,:,2,1],med);gL,aL=side(Lp,Li,C[:,:,0,1],C[:,:,3,1],med)
np.savez('prof.npz',gR=gR,aR=aR,gL=gL,aL=aL)
lenR=(C[:,:,2,1]-C[:,:,1,1]).ravel();lenL=(C[:,:,3,1]-C[:,:,0,1]).ravel()
print('len',np.percentile(lenR,[1,10,50,90,99]))
sl=(C[:,:,2,0]-C[:,:,1,0]).ravel();print('slope',np.percentile(sl,[1,10,50,90,99]))
