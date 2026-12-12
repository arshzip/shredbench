import numpy as np,sys
sys.path.insert(0,'/tmp/shredlab/L7/out')
from pc import RV,RW,RX,LV,LW,LX,N
def freebest(A,oA,S=14,minov=8):
    qv,qw=RV[A,oA],RW[A,oA]; LM=len(qv)
    best=[]
    for s in range(-S,S+1):
        ys=np.arange(LM); yb=ys-s; ok=(yb>=0)&(yb<LM)
        cv=np.zeros((N*8,LM));cw=np.zeros((N*8,LM))
        cv[:,ok]=LV.reshape(N*8,LM)[:,yb[ok]];cw[:,ok]=LW.reshape(N*8,LM)[:,yb[ok]]
        w=qw[None]*cw;n=w.sum(1)
        col=(np.abs(qv[None]-cv)*w).sum(1)/(n+1e-6)
        col[n<minov]=1e9; col[np.arange(N*8)//8==A]=1e9
        best.append(col)
    best=np.array(best)  # S2 x M
    s=best.argmin(0); c=best.min(0)
    o=np.argsort(c)[:5]
    return [(int(i),int(s[i])-S,float(c[i])) for i in o]
