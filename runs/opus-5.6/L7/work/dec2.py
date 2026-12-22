import sys;sys.path.insert(0,'/tmp/shredlab/L7/out/lib')
from dec import *
import numba as nb
def lm(chars):
  import pydoc_data.topics as t
  import re
  s=' '.join(t.topics.values());s=re.sub(r'[^A-Za-z0-9 .,;:\'"()\-!?&/%$]',' ',s);s=re.sub(r'\s+',' ',s);s=re.sub(r'[^a-zA-Z0-9 ]{2,}',' ',s)
  n=len(chars);ix={c:k for k,c in enumerate(chars)}
  C=np.zeros((n,n));U=np.ones(n)*3
  a=np.array([ix[c] for c in s]);np.add.at(C,(a[:-1],a[1:]),1);U+=C.sum(0)
  U/=U.sum()
  B=(C+300*U[None])/(C.sum(1,keepdims=True)+300)
  B=.93*B+.05*U+.02/n
  return -np.log(U*.9+.1/n).astype(np.float32),-np.log(B).astype(np.float32)
@nb.njit(cache=True,fastmath=True)
def vit(c,adv,WM,W,U,B,lam):
  n=c.shape[0];g=len(adv);L=WM+W+WM+2
  D=np.full((L,g),1e9,np.float32);bp=np.full((L,g),-2,np.int32)
  # start: pen x0 index i in 1..WM (pen<=0) 
  best=1e9;be=0;bg=0
  for i in range(1,WM+W):
    # entry
    for k in range(g):
      e=i+adv[k]
      if e<=WM: continue
      m=1e9;pb=-1
      if i<=WM: m=lam*U[k]
      if i>WM:
        for q in range(g):
          if D[i,q]<1e8:
            v=D[i,q]+lam*B[q,k]
            if v<m:m=v;pb=q
      if m>1e8: continue
      v=m+c[i,k]
      if v<D[e,k]:
        D[e,k]=v;bp[e,k]=pb
        if e>=WM+W and v<best: best=v;be=e;bg=k
  out=[(be,bg)]
  if best>1e8: return best,out
  e,k=be,bg
  while True:
    q=bp[e,k];s=e-adv[k]
    if q<0: break
    out.append((s,q));e,k=s,q
  return best,out
class Dec:
  def __init__(s,F,lam=.012): s.F=F;s.U,s.B=lm(F.ch);s.lam=lam
  def one(s,I,A,b,lam=None):
    r=costs(I,A,s.F,b)
    if r is None:return (float((I**2).sum()),'',0)
    c,rest=r;W=I.shape[1]
    # lower bound skip
    v,p=vit(c.astype(np.float32),s.F.adv,s.F.WM,W,s.U,s.B,s.lam if lam is None else lam)
    p=p[::-1];return float(v+rest),''.join(s.F.ch[g] for _,g in p),int(p[0][0]-s.F.adv[p[0][1]]-s.F.WM)
  def piece(s,i,topk=5,orients=range(8)):
    res=[]
    for o in orients:
      I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
      for b in range(-7,I.shape[0]+20):
        res.append((s.one(I,A,b),o,b))
    res=[(round(t[0],3),o,b,t[1],t[2]) for t,o,b in res];res.sort();return res[:topk]
