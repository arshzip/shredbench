from marg import *
from run2 import F22
R=pickle.load(open('r2.pkl','rb'))
def nodes(key,thr,slack):
  out=[]
  for i,r in R.items():
    if key not in r: continue
    m=min(v[0][0] for v in r.values())
    if r[key][0][0]>max(m+.15,0) and key!='b' : continue
    if key=='b' and r[key][0][0]>m+.5: continue
    if r[key][0][0]>thr: continue
    for h in r[key]:
      if h[0]<=r[key][0][0]+slack: out.append((i,h[1],h[2],h[0],h[3]))
  return out
F=F25
def g(n): return marg(n[0],n[1],n[2],F)
if __name__=='__main__':
  import time;t=time.time()
  NB=nodes('b',4.0,.25);print(len(NB),len({n[0] for n in NB}))
  with mp.Pool(2) as p: MB=p.map(g,NB,8)
  print(time.time()-t)
  F=F22;NG=nodes('g',1.0,.25);print(len(NG),len({n[0] for n in NG}))
  with mp.Pool(2) as p: MG=p.map(g,NG,8)
  pickle.dump((NB,MB,NG,MG),open('m3.pkl','wb'));print(time.time()-t)
