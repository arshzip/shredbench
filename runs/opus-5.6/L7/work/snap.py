from full import *
def grid(s):
  cx={};ry={}
  for (r,c),v in s.cell.items(): cx.setdefault(c,[]).append((r,v[2]));ry.setdefault(r,[]).append((c,v[3]))
  return cx,ry
def snapcell(s,X,Y,W=0):
  cx,ry=grid(s);best=None
  r=min(ry,key=lambda r:abs(np.median([y for c,y in ry[r]])-Y))
  c=min(cx,key=lambda c:abs(np.median([x for a,x in cx[c]])-X))
  # refine by nearest cells
  rr=min(range(r-1,r+2),key=lambda q:min([abs(y-Y)+.02*abs((c)-a)*1 for a,y in ry.get(q,[(0,1e4)]) if abs(a-c)<=4] or [abs(np.median([y for a,y in ry.get(q,[(0,1e4)])])-Y)]))
  cc=min(range(c-1,c+2),key=lambda q:min([abs(x-X) for a,x in cx.get(q,[(0,1e4)]) if abs(a-rr)<=3] or [abs(np.median([x for a,x in cx.get(q,[(0,1e4)])])-X)]))
  dy=min([abs(y-Y) for a,y in ry[rr] if abs(a-cc)<=4] or [99]) if rr in ry else 99;return (rr,cc),dy
def occ_of(s,E):
  occ=np.zeros_like(E)
  for k,(j,q,X,Y,_) in s.cell.items():
    a=orient(AL[j],q);sl=occ[Y-Y00:Y-Y00+a.shape[0],X-XO:X-XO+a.shape[1]];sl+=a[:sl.shape[0],:sl.shape[1]]
  return occ
def force(s,minE=6,thr=.75,verbose=1):
  E=page();n=0;occ=occ_of(s,E);log=[]
  for j in np.argsort(-EI):
    if EI[j]<minE: break
    if s.used[j] or not HASINK[j]: continue
    fr=[]
    for v,q,X,Y in locate(j,E,thr):
      a=orient(AL[j],q)
      # inside known areas?
      o=(cv2.dilate(occ[Y-Y00:Y-Y00+a.shape[0],X-XO:X-XO+a.shape[1]],np.ones((3,3)))*a).sum()/a.sum()
      H,W=a.shape
      ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
      if o<.05 and kcost(s,j,q,X,Y,ln) is not None: fr.append((v,q,X,Y))
    if fr:fr=[f for f in fr if f[0]<fr[0][0]+.25]
    if len(fr)==1:
      v,q,X,Y=fr[0];k,dy=snapcell(s,X,Y)
      if k in s.cell: log.append((int(j),k,'taken'));continue
      s.place(k,j,q,X,Y,50);occ[Y-Y00:Y-Y00+AL[j].shape[0 if q%2==0 else 1],X-XO:X-XO+HW[j,q][1]]+=orient(AL[j],q);n+=1;log.append((int(j),k,v))
    elif len(fr)>1: log.append((int(j),'multi',len(fr)))
  if verbose:print('forced',n,log)
def cleanall(s,thr=1.3):
  bad=[]
  for k,(j,q,X,Y,_) in list(s.cell.items()):
    H=HW[j,q][0];ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
    if not ln:
      if HASINK[j]: bad.append((k,j,'ink-noline'));s.remove(k)
      continue
    v=kcost(s,j,q,X,Y,ln)
    if v is not None and v>thr: bad.append((k,j,round(v,1)));s.remove(k)
  print('cleaned',bad)
