import numpy as np,sys
D=np.load('/tmp/shredlab/L7/out/desc3.npz')
RV,RX,RL,LV,LX,LL,RT,LT=[D[k] for k in ('RV','RX','RL','LV','LX','LL','RT','LT')]
N=RV.shape[0];LM=40
LVf=LV.reshape(N*8,LM);LLf=LL.reshape(-1);LXf=LX.reshape(N*8,LM)
def free(A,oA,frac=0.6,S=14):
    la=RL[A,oA];qv=RV[A,oA];qx=RX[A,oA]
    best=np.full(N*8,1e9);bs=np.zeros(N*8,int)
    ys=np.arange(LM)
    for s in range(-S,S+1):
        yb=ys-s; ok=(yb>=0)&(yb<LM)
        cv=np.full((N*8,LM),0.0);cx=np.zeros((N*8,LM))
        cv[:,ok]=LVf[:,yb[ok]];cx[:,ok]=LXf[:,yb[ok]]
        w=(ys[None]<la)&ok[None]&(yb[None]<LLf[:,None])&(yb[None]>=0)
        n=w.sum(1)
        col=(np.abs(qv[None]-cv)*w).sum(1)/np.maximum(n,1)
        d=(cx-qx[None])*w;md=d.sum(1)/np.maximum(n,1);sd=np.sqrt(np.maximum((d*d).sum(1)/np.maximum(n,1)-md*md,0))
        c=col+2*sd
        c[n<frac*np.minimum(la,LLf)]=1e9
        b=c<best;best[b]=c[b];bs[b]=s
    best[np.arange(N*8)//8==A]=1e9
    o=np.argsort(best)[:8]
    return [(int(i),int(bs[i]),round(float(best[i]),2)) for i in o]
