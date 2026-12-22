from dec4 import *
import pickle,multiprocessing as mp
# simplified alphabet per font; min-marginals
@nb.njit(cache=True,fastmath=True)
def minmarg(c,adv,WM,W,U,B,lam):
  # returns M[x index 0..WM+W-1, k], x=i-WM
  g=len(adv);n=WM+W;L=n+WM+2
  F=np.full((L,g),1e9,np.float32)   # best prefix ending (last char q) exactly at pos i
  P=np.full((n,g),1e9,np.float32)   # prefix cost for glyph k starting at i (excl own cost)
  for i in range(1,n):
    for k in range(g):
      if i<=WM: m=0.0
      else:
        m=1e9
        for q in range(g):
          v=F[i,q]+lam*B[q,k]
          if v<m:m=v
      P[i,k]=m
      e=i+adv[k]
      v=m+c[i,k]
      if e>WM and v<F[e,k]:F[e,k]=v
  S=np.zeros((L,g),np.float32) # suffix cost after glyph q ends at i
  for i in range(n-1,0,-1):
    for q in range(g):
      m=1e9
      for k in range(g):
        v=lam*B[q,k]+c[i,k]+S[i+adv[k],k]
        if v<m:m=v
      S[i,q]=m
  M=np.full((n,g),1e9,np.float32)
  for i in range(1,n):
    for k in range(g):
      M[i,k]=P[i,k]+c[i,k]+S[i+adv[k],k]
  return M
KEEP=[k for k,c in enumerate(F25.ch) if len(c)==1 or c in('fi','fo','ff','fe','fa','fl','fr','ft','fu','f ')]
def marg(i,o,b,F):
  I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
  c,rest=costs(I,A,F,b)
  K=np.array(KEEP)
  M=minmarg(c.astype(np.float32)[:,K],F.adv[K],F.WM,I.shape[1],F.U[K],F.B[K][:,K],LAM)
  return M+rest
