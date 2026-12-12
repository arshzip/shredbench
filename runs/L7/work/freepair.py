import numpy as np,sys
D=np.load('/tmp/shredlab/L7/out/desc2.npz')
RV,RX,RL,RT,LV,LX,LL,LT=[D[k] for k in ('RV','RX','RL','RT','LV','LX','LL','LT')]
def fp(A,oA,B,oB,minov=6):
    """free vertical offset. returns cost, s (B side top row index relative to A side top), overlap"""
    la,lb=RL[A,oA],LL[B,oB]; best=(1e9,0,0)
    qa=RV[A,oA,:la];qx=RX[A,oA,:la];cb=LV[B,oB,:lb];cx=LX[B,oB,:lb]
    for s in range(-lb+minov,la-minov+1):
        # A row y aligned with B row y-s
        y0=max(0,s);y1=min(la,lb+s)
        n=y1-y0
        if n<minov: continue
        d=np.abs(qa[y0:y1]-cb[y0-s:y1-s]).mean()
        g=cx[y0-s:y1-s]-qx[y0:y1]; d+=2*g.std()
        if d<best[0]: best=(d,s,n)
    return best
