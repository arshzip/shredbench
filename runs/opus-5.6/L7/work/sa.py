from ruin import *
def cell_local(s,k):
  t=-PRI
  for a,b,h in nbk(k):
    if a in s.cell and b in s.cell: t+=psc(s,a,b,h)
  return t+cont(s,*s.cell[k][:4])
def cont(s,j,q,X,Y):
  H=HW[j,q][0]
  ln=[l for l in LNS if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
  if not ln: return -30. if (HASINK[j] or j in LINES) else 0.
  v=rule.kcost(s,j,q,X,Y,ln)
  if v is None: return 0.
  if HASINK[j]: return 8.-max(0,v-.8)/LAMB if EI[j]>4 else 2.-max(0,v-.8)/LAMB
  if j in LINES: return (5.-max(0,v-.6)/LAMB) if any(l[1]=='r' for l in ln) else -30.
  return -max(0.,v-1.0)/LAMB
LNS=[k for k in KN]
def sasweep(s,T0,T1,tmax,rmax,seed=0,top=14,verbose=1):
  rnd=random.Random(seed);t0=time.time();inv={v[0]:k for k,v in s.cell.items()};n=0;acc=0
  cells=[(r,c) for r in range(-28,rmax+1) for c in range(-1,39)]
  free=np.zeros(N,bool)
  order=[]
  while time.time()-t0<tmax:
    f=(time.time()-t0)/tmax;T=T0*(T1/T0)**f
    if not order:
      order=cells[:];rnd.shuffle(order)
      # drop strong fixed
      order=[k for k in order if not(k in s.cell and HASINK[s.cell[k][0]] and EI[s.cell[k][0]]>6 and s.cell[k][4]==99)]
    k=order.pop()
    if not s.nbrs(k): continue
    cur=s.cell.get(k);curv=cell_local(s,k) if cur else 0.
    if cur and curv>26 and rnd.random()<.8: continue
    n+=1
    s.used[:]=False;o=s.shape(k,top=60)
    opts=[(0.,None)]
    if cur: opts.append((curv,cur))
    seen=0
    for sc,j,q,X,Y in o:
      if sc-PRI+8<opts[0][0]-6: break
      j,q,X,Y=int(j),int(q),int(X),int(Y)
      if cur and cur[:4]==(j,q,X,Y): continue
      c=cont(s,j,q,X,Y)
      if c<-15: continue
      old=inv.get(j);loss=0.;sv=s.cell.get(k)
      if old is not None and old!=k:
        ov=s.cell[old];loss=cell_local(s,old);s.cell.pop(old)
      s.cell[k]=(j,q,X,Y,0);v=cell_local(s,k)-loss
      if sv is None: s.cell.pop(k)
      else: s.cell[k]=sv
      if old is not None and old!=k: s.cell[old]=ov
      opts.append((v,(j,q,X,Y,0.)));seen+=1
      if seen>=top: break
    vs=np.array([x[0] for x in opts]);g=vs/T+np.array([-math.log(-math.log(rnd.random()+1e-12)+1e-12) for _ in vs]);w=opts[int(g.argmax())][1]
    if (w is None and cur is None) or (cur and w is not None and w[:4]==cur[:4]): continue
    acc+=1
    if cur: inv.pop(cur[0],None);s.cell.pop(k)
    if w is not None:
      old=inv.get(w[0])
      if old is not None: s.cell.pop(old)
      s.cell[k]=w;inv[w[0]]=k
  s.used[:]=False
  for v in s.cell.values(): s.used[v[0]]=True
  s.cache={}
  if verbose: print('steps',n,'acc',acc,'cells',len(s.cell),'obj',round(obj2(s),1),flush=True)
def obj2(s):
  t=0.
  for k,v in s.cell.items():
    t+=-PRI+cont(s,*v[:4])
    for a,b,h in ((k,(k[0],k[1]+1),1),(k,(k[0]+1,k[1]),0)):
      if b in s.cell:t+=psc(s,a,b,h)
  return t
if __name__=='__main__':
  a=sys.argv
  if len(a)>8: PRI=float(a[8])
  s=load(a[1]);s.lim=None;lines3(s);print('start',len(s.cell),round(obj2(s),1))
  sasweep(s,float(a[3]),float(a[4]),float(a[5]),int(a[6]),seed=int(a[7]))
  save(s,a[2]);render(s,a[2][:-4]+'.png',1)
  print('holes4',len(holes(s,4)),'holes3',len(holes(s,3)))
