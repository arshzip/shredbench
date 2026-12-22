from dec4 import *
import pickle
# exact right-edge profile for each (i,o): rows y0..y1, x boundary. all rows of mask, inclusive
RP=np.full((N,8,K),-99,np.int16);RY=np.zeros((N,8),np.int16);RL=np.zeros((N,8),np.int16)
WD=np.zeros((N,8),np.int16);HT=np.zeros((N,8),np.int16)
for i in range(N):
  for o in range(8):
    A=orient(AL[i],o);H,W=A.shape;WD[i,o]=W;HT[i,o]=H
    ok=A.any(1);R=W-1-A[:,::-1].argmax(1);ys=np.nonzero(ok)[0]
    m=np.median(R[ok])
    # trim corner rows where boundary is far inside (sloped top edge)
    y0,y1=ys[0],ys[-1]
    while R[y0]<m-3: y0+=1
    while R[y1]<m-3: y1-=1
    RY[i,o]=y0;RL[i,o]=y1-y0+1;RP[i,o,:y1-y0+1]=R[y0:y1+1]
# step stats
d=np.concatenate([np.diff(RP[i,o,1:RL[i,o]-1]) for i in range(N) for o in range(4)])
vals,cn=np.unique(d,return_counts=True);print(dict(zip(vals.tolist(),(cn/len(d)).round(4).tolist())))
