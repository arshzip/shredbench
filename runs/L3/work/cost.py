exec(open('/tmp/shredlab/L3/out/load.py').read())
import numpy as np
N=len(fs)
X=np.stack([A[f] for f in fs])  # N,101,100
blank=np.array([(X[i]<150).sum()==0 for i in range(N)])
def lr(a,b):
    # a right edge vs b left edge, with prediction
    pa=2*a[:,-1]-a[:,-2]; pb=2*b[:,0]-b[:,1]
    return (np.abs(a[:,-1]-b[:,0]).mean())
LR=np.zeros((N,N)); TB=np.zeros((N,N))
R=X[:,:,-1]; L=X[:,:,0]; T=X[:,0,:]; B=X[:,-1,:]
LR=np.abs(R[:,None,:]-L[None,:,:]).mean(2)
TB=np.abs(B[:,None,:]-T[None,:,:]).mean(2)
# profile-based
Rp=(X[:,:,-6:]<180).any(2).astype(float); Lp=(X[:,:,:6]<180).any(2).astype(float)
LRp=np.abs(Rp[:,None,:]-Lp[None,:,:]).mean(2)
np.fill_diagonal(LR,1e9);np.fill_diagonal(TB,1e9)
np.save('/tmp/shredlab/L3/out/LR.npy',LR);np.save('/tmp/shredlab/L3/out/TB.npy',TB);np.save('/tmp/shredlab/L3/out/LRp.npy',LRp)
