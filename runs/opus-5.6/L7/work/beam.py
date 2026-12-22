from look import *
def clone(s):
  t=Asm();t.cell=dict(s.cell);t.used=s.used.copy();t.lines=list(s.lines);t.cache={};t.lim=None;return t
def newlines(s,j,q,Y,maxalt=4):
  """if ink piece not covered by a registered line: alternatives (cost nats, line)"""
  if not HASINK[j]: return [(0.,None)]
  H=HW[j,q][0]
  for Yb,f in s.lines:
    F=FN[f]
    if Yb-F.BL<Y+H-3 and Yb-F.BL+F.HF>Y+3:
      return [(0.,None)]
  c=[((v-Smin[j])/LAMB,(Y+b-BO,f)) for f,t in RS[j].items() for b,v in enumerate(t[q]) if v<Smin[j]+.09]
  # compatible with registered pitch
  c=[x for x in c if all(abs(x[1][0]-l[0])>=PITCHMIN for l in s.lines)]
  c.sort();return c[:maxalt] if c else [(9.,None)]
PITCHMIN=30;POOL=None
ST=None;CELL=None;KEEP_=25
def _bw(k):
  s=ST[k];r=s.evalcell(CELL,keep=KEEP_) if s.nbrs(CELL) else None;return k,r
def beam(s0,cells=None,lim=None,steps=20,width=30,order=None,verbose=1,tmax=500,slack=14,keep=25):
  """beam growth; returns list of (score,state)"""
  global ST,CELL,KEEP_
  KEEP_=keep;t0=time.time()
  B=[(0.,clone(s0),())]
  todo=list(cells) if cells else None
  for step in range(steps):
    if time.time()-t0>tmax: break
    if todo is not None:
      if not todo: break
      s=B[0][1]
      if order=='given': rc=todo.pop(0)
      else:
        rc=max(todo,key=lambda c:(len(s.nbrs(c)),-todo.index(c)));todo.remove(rc)
      if len(s.nbrs(rc))==0: continue
    else:
      F=s.frontier() if step else s0.frontier();F={k:v for k,v in F.items() if not lim or lim(k)}
    ST=[b[1] for b in B];CELL=rc
    keys=[]
    for t in ST:
      H=[]
      nbk=tuple((n[0],t.cell[n[0]][:4]) for n in t.nbrs(rc));ys=[v[1][3] for v in nbk]
      keys.append((nbk,tuple(t.cell.get((rc[0]+a,rc[1]+c),(0,))[:4] for a in(-1,0,1) for c in(-2,-1,0,1,2)),tuple(l for l in t.lines if ys and min(ys)-70<l[0]<max(ys)+110)))
    uq={}
    for k,ky in enumerate(keys): uq.setdefault(ky,k)
    U=list(uq.values())
    for k in U: ST[k].used0=ST[k].used;ST[k].used=s0.used.copy()
    if len(U)>=4:
      if POOL: res=p_map(U)
      else:
        with mp.get_context('fork').Pool(2) as p: res=p.map(_bw,U,2)
    else: res=[_bw(k) for k in U]
    for k in U: ST[k].used=ST[k].used0
    rr=dict(res);res=[]
    for k,ky in enumerate(keys):
      r=rr[uq[ky]]
      if r is not None:
        r=r[~ST[k].used[r[:,2].astype(int)]]
        if not len(r): r=None
      res.append((k,r))
    ch=[]
    for k,r in res:
      if r is None: ch.append((B[k][0]-13,k,None,None));continue
      for x in r:
        for pen,l in newlines(ST[k],int(x[2]),int(x[3]),int(x[5])):
          ch.append((B[k][0]+x[0]-pen-(3. if l else 0),k,x,l))
      ch.append((B[k][0]-13,k,None,None)) # leave hole
    ch.sort(key=lambda c:-c[0]);nev=len(U);ch=[c for c in ch if c[0]>ch[0][0]-slack][:width]
    nB=[]
    for sc,k,x,l in ch:
      t=clone(ST[k])
      if x is not None: t.place(rc,x[2],x[3],x[4],x[5],x[0])
      if l: t.lines.append(l)
      nB.append((sc,t,B[k][2]+((rc,None if x is None else int(x[2])),)))
    B=nB;s=B[0][1]
    if verbose:
      c=s.cell.get(rc);print(rc,c and c[0],round(B[0][0],1),round(B[0][0]-B[1][0],1) if len(B)>1 else '-',len(B),nev,s.lines[-1:] ,end=' | ',flush=True)
  if verbose:print(round(time.time()-t0,1),'s')
  return B
def consensus(s0,B,thr=.97,verbose=1):
  w=np.array([b[0] for b in B]);w=np.exp(w-w[0]);w/=w.sum()
  s=clone(s0);n=0;new={}
  for b,ww in zip(B,w):
    for rc,c in b[1].cell.items():
      if rc not in s0.cell: new.setdefault(rc,{});new[rc][c[:4]]=new[rc].get(c[:4],0)+ww
  # weights could be spread over holes
  done=set()
  for rc,d in new.items():
    c,p=max(d.items(),key=lambda t:t[1])
    if p>=thr and not s.used[c[0]]: s.place(rc,*c,round(float(p),3));n+=1
  ln={}
  for b,ww in zip(B,w):
    for l in b[1].lines: ln[l]=ln.get(l,0)+ww
  s.lines=[l for l,p in ln.items() if p>=thr]
  if verbose:print('consensus',n,'of',len(new),s.lines[len(s0.lines):])
  return s

def rowtext(s,Yb,f,gap=60):
  F=FN[f];L=[c[:4] for c in s.cell.values() if c[3]<Yb+F.HF-F.BL and c[3]+K>Yb-F.BL]
  if not L: return ''
  box=(min(c[2] for c in L)-2,Yb-F.BL,max(c[2] for c in L)+34,Yb-F.BL+F.HF);I,A=s.compose(L,box)
  if (I>.3).sum()<10: return ''
  return strip_decode(I,A,F,F.BL,True)[1].strip()
def texts(s):
  for l in sorted(s.lines): print('  ',l,repr(rowtext(s,*l)))
def trim(s0,B,thr=.9):
  s=consensus(s0,B,thr=thr,verbose=0)
  # drop disconnected
  return s
