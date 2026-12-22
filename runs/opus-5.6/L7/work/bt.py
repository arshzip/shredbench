from chk import *
import collections
s=load('w12.pkl')
def test(side,c0,rng):
  """side 0: left border. neighbor column c0 known; cand at c0-1"""
  free=np.ones(N,bool)
  for k,v in s.cell.items():
    if v[4]>4 and len(s.nbrs(k))>=3: free[v[0]]=False
  flat=np.zeros((N,8),bool)
  for i in range(N):
    for q in range(8):
      n=SN[i,q,side];flat[i,q]=len(set(SP[i,q,side,:n].tolist()))==1
  cnt=collections.Counter();n0=0
  hist={}
  for r in range(-28,10):
    k=(r,c0)
    if k not in s.cell or s.cell[k][4]<3: continue
    j,q,X,Y,_=s.cell[k];sn,sc,far=(0,1,-1) if side==0 else (1,0,1)
    S,U,V=side_all(int(SS[j,q,sn])+Y,int(SN[j,q,sn]),SP[j,q,sn].astype(np.int64)+X,far,SS,SN,SP,sc)
    n0+=1;t=S.max(2)
    top=np.sort(t[free&~HASINK].ravel())[-1]
    for i,qq,u in np.argwhere(S>top-2.2):
      if not free[i] or not flat[i,qq]: continue
      L=V[i,qq,u]+SP[i,qq,side,0];hist.setdefault(int(L),set()).add((r))
  print('rows',n0,{L:len(v) for L,v in sorted(hist.items()) if rng[0]<=L<=rng[1]})
test(0,0,(-70,-10));test(0,1,(-60,10));test(0,-1,(-90,-20));test(0,2,(-60,40))
test(1,33,(820,1000));test(1,34,(840,1000));test(1,35,(840,1020))
