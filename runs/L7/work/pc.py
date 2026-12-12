import numpy as np
D=np.load('/tmp/shredlab/L7/out/desc.npz')
N=D['RV'].shape[0]
RV,RW,RX,LV,LW,LX=[D[k] for k in ('RV','RW','RX','LV','LW','LX')]
HH,WW=D['HH'],D['WW']; fs=list(D['fs'])
S=3
def pair(A,oA,B,oB,retall=False):
    """LR cost: A (orient oA) left of B (orient oB). returns cost, shift s (B top = A top + s), dx (B left - A left)"""
    qv,qw,qx=RV[A,oA],RW[A,oA],RX[A,oA]
    best=(1e9,0,0)
    LM=len(qv)
    for s in range(-S,S+1):
        cv=np.zeros(LM);cw=np.zeros(LM);cx=np.zeros(LM)
        # candidate row y-s aligned with query row y
        ys=np.arange(LM); yb=ys-s; ok=(yb>=0)&(yb<LM)
        cv[ok]=LV[B,oB][yb[ok]];cw[ok]=LW[B,oB][yb[ok]];cx[ok]=LX[B,oB][yb[ok]]
        w=qw*cw;n=w.sum()+1e-6
        col=(np.abs(qv-cv)*w).sum()/n
        d=(cx-qx)*w; md=d.sum()/n; sd=np.sqrt(max((d*d).sum()/n-md*md,0))
        un=qw.sum()+cw.sum()-2*n
        c=col+2*sd+un
        if c<best[0]: best=(c,s,-md+1)
    return best
