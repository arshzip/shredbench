from chk import *
from prune import prune
import random
known4();setk(194,'b',"We arrived at the western terminal at 02:15, forty minutes late.",48,XO,1300)
_c4=Asm.content
RMAX=19
def content4(s,rc,cands,verbose=False):
  t=np.array(_c4(s,rc,cands),float);j=cands[:,1].astype(int);Y=cands[:,4]
  t[HASINK[j]&((Y>228)|(Y<-625))]-=30
  return t
Asm.content=content4
def psc(s,a,b,h):
  j,q,X,Y,_=s.cell[a];J,Q,X2,Y2,_=s.cell[b];sa,sb=(1,0) if h else (3,2)
  a0,p0=(Y,X) if h else (X,Y);a1,p1=(Y2,X2) if h else (X2,Y2)
  s1=SS[j,q,sa]+a0;n1=SN[j,q,sa];s2=SS[J,Q,sb]+a1;n2=SN[J,Q,sb];P1=SP[j,q,sa]+p0;P2=SP[J,Q,sb]+p1
  lo=max(s1,s2)+1;hi=min(s1+n1,s2+n2)-1
  if hi-lo<4: return -20.
  A=P1[lo-s1:hi-s1];B=P2[lo-s2:hi-s2];ok=(B-A)==7
  if (~ok).sum()>0: return -10.-(~ok).sum()
  st=(np.diff(A)!=0).sum();e=lambda d:float(EC[min(abs(int(d)),3)])
  return 3*st+.055*(len(A)-1-st)+e(s2-s1)+e(s2+n2-s1-n1)
PRI=7.;WK=12.
def obj(s,cells):
  t=0;seen=set()
  for k in cells:
    if k in s.cell: t-=PRI; t+=8 if HASINK[s.cell[k][0]] else 0
    for a,b,h in nbk(k):
      if a in s.cell and b in s.cell and (a,b) not in seen: seen.add((a,b));t+=psc(s,a,b,h)
  return t
from prune import nbk
IN=lambda k:-28<=k[0]<=RMAX and -1<=k[1]<=38
def contentok(s,k):
  j,q,X,Y,_=s.cell[k]
  return float(s.content(k,np.array([[0,j,q,X,Y]],float))[0])
def repair(s,center,width=50,keep=30,big=1):
  r,c=center;reg=[(r+a,c+b) for a in(-1,0,1) for b in(-1,0,1) if (abs(a)+abs(b)<=1 or big) and IN((r+a,c+b))]
  t=clone(s);reg=[k for k in reg if k not in t.cell or not (HASINK[t.cell[k][0]] and EI[t.cell[k][0]]>6)]
  # only keep blanks with weak support or adjacent
  for k in reg:
    if k in t.cell:t.remove(k)
  weak={}
  for k,v in t.cell.items():
    if not HASINK[v[0]] and v[0] not in LINES:
      l=0
      for a,b,h in nbk(k):
        if a in t.cell and b in t.cell: l+=psc(t,a,b,h)
      if l<WK: weak[v[0]]=(k,l-PRI);t.used[v[0]]=False
  B=beam(t,reg,steps=len(reg),width=width,keep=keep,verbose=0,slack=16)
  o0=obj(s,reg);best=None
  for sc,u,_ in B[:12]:
    o=obj(u,reg);st=[]
    for k in reg:
      if k in u.cell and u.cell[k][0] in weak:
        kk,l=weak[u.cell[k][0]];st.append(kk);o-=l
    o-=1.0*len(st)
    if best is None or o>best[0]:best=(o,u,st)
  if best and best[0]>o0+.5:
    u=best[1]
    for kk in best[2]:
      if kk in u.cell: u.cell.pop(kk)
    u.used[:]=False
    for v in u.cell.values(): u.used[v[0]]=True
    assert len(set(v[0] for v in u.cell.values()))==len(u.cell)
    return best[0]-o0,u,reg
  return None
def holes(s,mn=2): 
  F=[(n,k) for k,n in s.frontier().items() if IN(k) and n>=mn];F.sort(reverse=True);return [k for n,k in F]
if __name__=='__main__':
  s=load(sys.argv[1]);T=float(sys.argv[3]);t0=time.time();s.lim=None;lines3(s);spur(s);prune(s,0)
  tried={};n0=len(s.cell);allc=[k for k in s.cell];print(n0,'obj',round(obj(s,allc),1));acc=0
  while time.time()-t0<T:
    H=[k for k in holes(s,int(sys.argv[4]))]
    sig=lambda k:tuple(s.cell.get((k[0]+a,k[1]+b),(0,))[0] for a in(-2,-1,0,1,2) for b in(-2,-1,0,1,2))
    H=[k for k in H if tried.get(k)!=sig(k)]
    if not H: break
    k=H[0];tried[k]=sig(k);r=repair(s,k)
    if r:
      acc+=1;u=r[1];u.cache={};u.lcache={};s=u
  allc=list(s.cell);print('accepted',acc,'tried',len(tried),len(s.cell),'obj',round(obj(s,allc),1),'holes left',len(holes(s,3)));save(s,sys.argv[2]);render(s,sys.argv[2][:-4]+'.png',1)
