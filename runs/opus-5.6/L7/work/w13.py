from chk import *
from prune import prune
fn_in,fn_out,mm_,ml_,T,rmax=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
s=load(fn_in);s.lim=None;lines3(s);s.lines+=[(y,f) for y,f in []]
_c4=Asm.content
def content4(s,rc,cands,verbose=False):
  t=np.array(_c4(s,rc,cands),float)
  j=cands[:,1].astype(int);Y=cands[:,4]
  t[HASINK[j]&((Y>228)|(Y<-625))]-=30
  return t
Asm.content=content4
run(s,tmax=T,minm=mm_,minl=ml_,verbose=0,lim=lambda k:-28<=k[0]<=rmax and -1<=k[1]<=38)
spur(s);prune(s);print(len(s.cell),'unused ink',sum(1 for j in range(N) if HASINK[j] and not s.used[j]));save(s,fn_out);render(s,fn_out[:-4]+'.png',1)
