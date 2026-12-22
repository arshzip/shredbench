from tx import *
KN={} # Yb -> (img [HF, W], xa, xb) valid abs x range
XO=-150
def setk(Yb,f,t,x0,xa,xb):
  F=FN[f];R=np.zeros((F.HF,1500),np.float32);r=rline(t,F,AMP[f],W=1100);R[:,x0-XO:x0-XO+1100]=r;KN[(Yb,f)]=(R,xa,xb)
def pend(t,x0,f='b'): return x0+int(FN[f].f.getlength(t))
_old=Asm.content
def kcost(s,j,q,X,Y,ln):
  """returns (all known?, ssd in bands)"""
  H,W=HW[j,q];tot=0.;bi=0.
  A=orient(AL[j],q);I=orient(INK[j],q) if j not in LINES else np.zeros(A.shape,np.float32)
  exp=np.zeros((H,W),np.float32)
  for Yb,f in ln:
    k=KN.get((Yb,f))
    if k is None: return None
    R,xa,xb=k
    if X+3<xa or X+W-3>xb: return None
    F=FN[f];y0=Yb-F.BL
    for y in range(max(Y,y0),min(Y+H,y0+F.HF)): exp[y-Y]=np.maximum(exp[y-Y],R[y-y0,X-XO:X-XO+W])
  return float((((I-exp)**2)*A).sum())
def content(s,rc,cands,verbose=False):
  out=np.full(len(cands),np.nan);rest=[]
  for n,(sc,j,q,X,Y) in enumerate(cands):
    j,q,X,Y=int(j),int(q),int(X),int(Y);H=HW[j,q][0]
    ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
    if not ln or -150>X or X>1200: rest.append(n);continue
    v=kcost(s,j,q,X,Y,ln)
    if v is None: rest.append(n);continue
    v=min(v,60);nl=.0012*float(AL[j].sum())  # noise allowance
    t=(Smin[j]-max(0,v-nl*0))/LAMB if HASINK[j] else -max(0,v-NB[j])/LAMB
    if HASINK[j]: t=(Smin[j]-v*1.0)/LAMB*.6 if v<Smin[j] else (Smin[j]-v)/LAMB
    # rules forbidden in text band
    if j in LINES: t-=10
    out[n]=t
  if rest:
    out[rest]=_old(s,rc,cands[rest])
  return out
NB=np.array([float((INK[j]**2).sum()) if not HASINK[j] and j not in LINES else 0. for j in range(N)])
Asm.content=content
def clean(s,thr=1.6,verbose=1):
  bad=[]
  for k,(j,q,X,Y,_) in list(s.cell.items()):
    H=HW[j,q][0];ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
    if not ln: continue
    v=kcost(s,j,q,X,Y,ln)
    if v is not None and v>thr: bad.append((k,j,round(v,1)));s.remove(k)
  if verbose:print('removed',bad)
def comps(s,seed):
  """keep the connected component"""
  seen={seed};st=[seed]
  while st:
    r,c=st.pop()
    for d in((0,1),(1,0),(0,-1),(-1,0)):
      k=(r+d[0],c+d[1])
      if k in s.cell and k not in seen: seen.add(k);st.append(k)
  for k in list(s.cell):
    if k not in seen: s.remove(k)
def body():
  T=[(-464,"The Marigold left the eastern pier at 11:42 with nineteen",0),(-426,"passengers, two cyclists, and a crate of oranges nobody would",0),(-388,"claim. The wind came from the north-west at roughly t",1),(-350,"knots, which the captain called friendly and the cook c",1),(-312,"nuisance for soup.",0),(-252,"Halfway across, the radar showed a small contact drifting",0),(-214,"without lights. We slowed to four knots and found a rowing boat",0),(-176,"tied to an empty buoy, its oars stowed neatly and a thermos still",0),(-138,"warm on the bench. No one answered our calls. We logged the",0),(-100,"position and reported it to the harbour office.",0),(-40,"Items recovered from the rowing boat:",0),(20,"1. One thermos of sweet black tea",0),(58,"2. A paperback atlas with page 88 folded",1),(96,"3. A brass key stamped with the letters K-7",0),(134,"4. Twelve coins, none of them local",0),(194,"We arrived at the western terminal at 02:15, f",1)]
  for Yb,t,o in T:
    x0=48 if Yb<20 or Yb>140 else 78;setk(Yb,'b',t,x0,XO,pend(t,x0) if o else 1300)
