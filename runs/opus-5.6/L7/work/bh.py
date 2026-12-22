from sa import *
import sa
BD=None
_cont=sa.cont
def flatat(j,q,side,X): 
  P=SP[j,q,side,1:SN[j,q,side]-1];return len(set(P.tolist()))==1, int(P[0])+X
def run_h(a):
  base,side,cols,B,tm=a
  s=load(base);s.lim=None;lines3(s)
  bc=cols[0]
  for k in list(s.cell):
    if (side==0 and k[1]<bc) or (side==1 and k[1]>bc) or k[1] in cols: s.remove(k)
    elif k[0]>9: s.remove(k)
  def cont2(s_,j,q,X,Y):
    v=_cont(s_,j,q,X,Y)
    cx=X+HW[j,q][1]/2; bx=(17.4+25.03*bc-12.5)
    if abs(cx-bx)<12.5:
      f,x=flatat(j,q,side,X);v+=4.5 if f and x==B else -9.
    return v
  sa.cont=cont2
  o0=obj2(s)
  # restricted sweep
  import types
  sasweep_cells(s,[(r,c) for r in range(-28,10) for c in cols],1.5,.3,tm)
  u=obj2(s);sa.cont=_cont
  n=sum(1 for k in s.cell if k[1]==bc);nf=0
  return side,bc,B,round(u-o0,1),n
def sasweep_cells(s,cells,T0,T1,tm):
  import inspect
  src=inspect.getsource(sasweep).replace("def sasweep(","def _sw(CELLS,").replace("cells=[(r,c) for r in range(-28,rmax+1) for c in range(-1,39)]","cells=CELLS")
  sa.__dict__.setdefault('_sw_done',None);exec(src,sa.__dict__);sa._sw(cells,s,T0,T1,tm,9,seed=1,verbose=0)
if __name__=='__main__':
  base=sys.argv[1];tm=float(sys.argv[2]);jobs=[]
  for spec in sys.argv[3:]:
    sd,bc,nc,b0,b1=[int(x) for x in spec.split(':')];cols=[bc+(i if sd==0 else -i) for i in range(nc)]
    jobs+=[(base,sd,cols,B,tm) for B in range(b0,b1)]
  with mp.get_context('fork').Pool(2) as p:
    for r in p.imap(run_h,jobs,1): print(r,flush=True)
