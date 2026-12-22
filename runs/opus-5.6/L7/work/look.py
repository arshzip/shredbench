import os;os.environ["OPENBLAS_NUM_THREADS"]="1"
from grow import *
import multiprocessing as mp,sys
def look(s,rc,mx=6,slack=5.):
  r=s.evalcell(rc)
  if r is None: return None
  r=r[r[:,0]>r[0,0]-slack][:mx]
  nb_=[(rc[0]+a,rc[1]+b) for a,b in((0,1),(1,0),(0,-1),(-1,0))]
  nb_=[k for k in nb_ if k not in s.cell and len(s.nbrs(k))>=1 and (not s.lim or s.lim(k))]
  save=dict(s.cache);vals=[]
  for x in r:
    s.place(rc,x[2],x[3],x[4],x[5],0);v=x[0]
    for k in nb_:
      e=s.evalcell(k,keep=4);v+=max(e[0,0],-12) if e is not None else -12
    vals.append(v);s.remove(rc)
  s.cache.clear();s.cache.update(save)
  o=np.argsort(-np.array(vals));vals=np.array(vals)[o]
  return vals,r[o],len(nb_)
G=None
def _w(rc): 
  return rc,G.evalcell(rc) if _mode==0 else look(G,rc)
_mode=0
def pmap(s,cells,mode):
  global G,_mode;G=s;_mode=mode
  if len(cells)<4: return [_w(c) for c in cells]
  with mp.get_context('fork').Pool(2) as p: return p.map(_w,cells,1)
def run(s,n=1000,tmax=500,minm=2.0,minl=1.5,verbose=1,lim=None):
  t=time.time();s.lim=lim;s.lcache=getattr(s,'lcache',{})
  while time.time()-t<tmax and n>0:
    F=[f for f in s.frontier() if not lim or lim(f)]
    un=[f for f in F if f not in s.cache]
    if len(un)>=6:
      for rc,r in pmap(s,un,0): s.cache[rc]=r
    # refresh check
    b=s.step(minm=minm,limit=lim)
    if b and b[1] is not None:
      n-=1
      if verbose:print(b[1],round(float(b[0]),1),s.cell[b[1]][0],end=' | ')
      for d in [(a,c) for a in range(-2,3) for c in range(-3,4)]: s.lcache.pop((b[1][0]+d[0],b[1][1]+d[1]),None)
      continue
    # lookahead
    cand=[]
    un=[f for f in F if s.cache.get(f) is not None and (f not in s.lcache or s.used[s.lcache[f][1][:2,2].astype(int)].any())]
    for rc,r in pmap(s,un,1):
      if r is not None:s.lcache[rc]=r
    best=None
    for f in F:
      if f not in s.lcache or s.cache.get(f) is None: continue
      v,r,k=s.lcache[f]
      # collapse candidates; margin, plus absolute sanity
      m=v[0]-np.logaddexp.reduce(v[1:]) if len(v)>1 else 5.
      m=min(m,(v[0]-4.*(k+1))/1.5)
      if best is None or m>best[0]:best=(m,f,r[0],v,k)
    if best is None or best[0]<minl: print('STOP',best and best[0]);return best and best[0]
    m,rc,x,v,k=best;s.place(rc,x[2],x[3],x[4],x[5],m);n-=1
    if m>2.5:s.autoline(rc)
    if verbose:print('L',rc,round(float(m),1),int(x[2]),v[:3].round(1),end=' | ')
    for d in [(a,c) for a in range(-2,3) for c in range(-3,4)]: s.lcache.pop((rc[0]+d[0],rc[1]+d[1]),None)
def save(s,fn): pickle.dump((s.cell,s.lines),open(fn,'wb'))
def load(fn):
  s=Asm();s.cell,s.lines=pickle.load(open(fn,'rb'))
  for c in s.cell.values(): s.used[c[0]]=True
  return s
