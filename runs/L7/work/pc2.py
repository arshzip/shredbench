import numpy as np
D=np.load('/tmp/shredlab/L7/out/desc2.npz')
RV,RX,RL,RT,RS,LV,LX,LL,LT,LS=[D[k] for k in ('RV','RX','RL','RT','RS','LV','LX','LL','LT','LS')]
fs=list(D['fs']);N=len(fs);LM=40
def pair(A,oA,B,oB):
    la,lb=RL[A,oA],LL[B,oB]
    best=(1e9,0,0)
    if abs(la-lb)>4: return (50.0+abs(la-lb),0,0)
    for dl in (-2,-1,0,1,2):
        ys=np.arange(LM); w=(ys<la)&(ys-dl>=0)&(ys-dl<lb)&(ys<LM)
        yb=np.clip(ys-dl,0,LM-1)
        n=w.sum()+1e-6
        col=(np.abs(RV[A,oA]-LV[B,oB][yb])*w).sum()/n
        d=(LX[B,oB][yb]-RX[A,oA])*w; md=d.sum()/n; sd=np.sqrt(max((d*d).sum()/n-md*md,0))
        un=abs(dl)+abs(la-(lb+dl))
        c=col+2*sd+1.5*un+abs(RS[A,oA]-LS[B,oB])
        if c<best[0]: best=(c,dl,md)
    return best
