from sa import *
import collections
s=load(sys.argv[1])
def test(side,line,rng,minl=8):
  """line: known col/row index adjacent; cand beyond it on `side`(0 L,1 R,2 T,3 B)"""
  flat=np.zeros((N,8),bool)
  for i in range(N):
    for q in range(8):
      n=SN[i,q,side];flat[i,q]=len(set(SP[i,q,side,1:n-1].tolist()))==1
  tot=collections.Counter();n0=0;mxs=[]
  ok=np.array([not HASINK[i] and i not in LINES for i in range(N)])
  for t in range(-31,60):
    k=(t,line) if side<2 else (line,t)
    if k not in s.cell or cell_local(s,k)<minl: continue
    j,q,X,Y,_=s.cell[k];h=side<2
    sn={0:0,1:1,2:2,3:3}[side];sc=sn^1;far=-1 if side in(0,2) else 1
    al,pe=(Y,X) if h else (X,Y)
    S,U,V=side_all(int(SS[j,q,sn])+al,int(SN[j,q,sn]),SP[j,q,sn].astype(np.int64)+pe,far,SS,SN,SP,sc)
    S[~ok]=-99;S[~flat]=-99;n0+=1
    I=np.argwhere(S>-3);b={}
    for i,qq,u in I:
      if s.used[i] and (lambda kk:cell_local(s,kk)>12)(INV[i]) : continue
      L=int(V[i,qq,u]+SP[i,qq,side,1]);b[L]=max(b.get(L,-9),float(S[i,qq,u]))
    for L in range(*rng): tot[L]+=max(b.get(L,-3),-3)
  print(side,line,'n',n0,[(L,round(tot[L]/max(n0,1),1)) for L in range(*rng)])
INV={v[0]:k for k,v in s.cell.items()}
test(0,0,(-45,-18));test(0,-1,(-72,-40));test(1,37,(950,980));test(1,38,(975,1010));test(2,-27,(-725,-695));test(2,-28,(-750,-715));test(3,9,(255,290))
# reference interior
test(0,8,(150,180));test(1,20,(505,535))
