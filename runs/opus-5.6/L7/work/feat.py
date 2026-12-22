from load import *
# normalized ink images
INK=[];AL=[]
for p in P:
  a=p[...,3]>0;v=p[...,:3].astype(np.float32).mean(2)
  x=v[a];bg=np.median(x[x>200]) if (x>200).sum()>10 else 245
  I=np.where(a,1-v/bg,0);INK.append(I.astype(np.float32));AL.append(a)
def orient(a,o): # o=rot/90 + 4*flip ; rot CCW then mirror LR
  b=np.rot90(a,o%4)
  return b[:,::-1] if o>=4 else b
K=36;D=3
def right_edge(o_ink,o_al):
  """profile along right side: rows from top; returns pos(first row),len, depth arrays, boundary"""
  H,W=o_al.shape
  R=W-1-o_al[:,::-1].argmax(1);ok=o_al.any(1)
  # exclude rows that belong to top/bottom slanted edges: boundary far from median
  m=np.median(R[ok]);ok&=(R>=m-4)
  ys=np.nonzero(ok)[0];y0,y1=ys[0],ys[-1]+1
  V=np.zeros((D,K),np.float32);M=np.zeros(K,bool);B=np.zeros(K,np.float32)
  for y in range(y0,y1):
    if not ok[y]: continue
    k=y-y0
    if k>=K:break
    M[k]=1;B[k]=R[y]
    for d in range(D): V[d,k]=o_ink[y,R[y]-d]
  return y0,y1-y0,V,M,B
N=len(P)
# for every piece & orientation: right edge
Y0=np.zeros((N,8),int);LN=np.zeros((N,8),int);VV=np.zeros((N,8,D,K),np.float32);MM=np.zeros((N,8,K),bool);BB=np.zeros((N,8,K),np.float32)
for i in range(N):
  for o in range(8):
    Y0[i,o],LN[i,o],VV[i,o],MM[i,o],BB[i,o]=right_edge(orient(INK[i],o),orient(AL[i],o))
np.savez('feat.npz',Y0=Y0,LN=LN,VV=VV,MM=MM,BB=BB)
inkmax=np.array([ (I>0.35).sum() for I in INK]);print('pieces with ink',(inkmax>=4).sum())
