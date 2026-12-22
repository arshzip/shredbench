from core import *
import time
RS,LINES=pickle.load(open('r4.pkl','rb'))
BO=30;FN={'b':T25,'g':T22,'h':B40}
Smin=np.zeros(N,np.float32)
for i,r in RS.items():
  if r: Smin[i]=min(v.min() for v in r.values())
HASINK=np.array([bool(RS[i]) for i in range(N)])
EI=np.array([(I**2).sum() for I in INK])
CI=np.zeros((N,8,45),np.float32)
for i in range(N):
  for o in range(8):
    r=(orient(INK[i],o)**2).sum(1);c=np.cumsum(r);CI[i,o,1:len(c)+1]=c;CI[i,o,len(c)+1:]=c[-1]
TB={}
for f in 'bgh':
  t=np.full((N,8,110),99.,np.float32)
  for i in range(N):
    if RS[i]:
      if f in RS[i]:t[i]=RS[i][f]
    else:t[i]=0
  TB[f]=t
@nb.njit(cache=True)
def combine(Ss,Us,Vs,hor,used,out,mx):
  """Ss [m,n,8,5]; hor[m]=1 if horizontal neighbour (along=y). returns list count of (score,j,q,X,Y)"""
  m=Ss.shape[0];n=Ss.shape[1];c=0
  for j in range(n):
    if used[j]: continue
    for q in range(8):
      bs=-1e3;bx=0;by=0
      for a in range(m):
        for t in range(5):
          s=Ss[a,j,q,t]
          if s<-20: continue
          if hor[a]: Y=Us[a,j,q,t];X=Vs[a,j,q,t]
          else: X=Us[a,j,q,t];Y=Vs[a,j,q,t]
          tot=s
          for b in range(m):
            if b==a: continue
            r=-14.0
            for u in range(5):
              s2=Ss[b,j,q,u]
              if s2<-20: continue
              if hor[b]: Y2=Us[b,j,q,u];X2=Vs[b,j,q,u]
              else: X2=Us[b,j,q,u];Y2=Vs[b,j,q,u]
              d=abs(X2-X)+abs(Y2-Y)
              if d==0: w=s2
              elif d==1: w=s2-6.0
              else: continue
              if w>r:r=w
            tot+=r
          if tot>bs:bs=tot;bx=X;by=Y
      if bs>-25 and c<mx:
        out[c,0]=bs;out[c,1]=j;out[c,2]=q;out[c,3]=bx;out[c,4]=by;c+=1
  return c
def lineaxis(j,q):
  ax=LINES[j][0];return 1 if (ax==0)==(q%2==0) else 0 # 1=horizontal
OUT=np.zeros((N*8,5),np.float64)
class Asm:
  def __init__(s):
    s.cell={};s.used=np.zeros(N,np.bool_);s.lines=[] # (Yb,font)
    s.cache={}
  def place(s,rc,j,q,X,Y,sc=0):
    s.cell[rc]=(int(j),int(q),int(X),int(Y),float(sc));s.used[int(j)]=True
    for d in [(a,b) for a in(-1,0,1) for b in(-2,-1,0,1,2)]: s.cache.pop((rc[0]+d[0],rc[1]+d[1]),None)
  def remove(s,rc):
    j=s.cell.pop(rc)[0];s.used[j]=False
    for d in [(a,b) for a in(-1,0,1) for b in(-2,-1,0,1,2)]: s.cache.pop((rc[0]+d[0],rc[1]+d[1]),None)
  def nbrs(s,rc):
    r,c=rc;o=[]
    for (dr,dc,sn,sc,far,h) in ((0,-1,1,0,1,1),(0,1,0,1,-1,1),(-1,0,3,2,1,0),(1,0,2,3,-1,0)):
      k=(r+dr,c+dc)
      if k in s.cell:o.append((k,sn,sc,far,h))
    return o
  def shape(s,rc,top=2500):
    nb_=s.nbrs(rc);Ss=[];Us=[];Vs=[];hor=[]
    for k,sn,sc,far,h in nb_:
      j,q,X,Y,_=s.cell[k];l=int(SN[j,q,sn])
      al,pe=(Y,X) if h else (X,Y)
      S,U,V=side_all(int(SS[j,q,sn])+al,l,SP[j,q,sn].astype(np.int64)+pe,far,SS,SN,SP,sc);Ss.append(S);Us.append(U);Vs.append(V);hor.append(h)
    c=combine(np.stack(Ss),np.stack(Us),np.stack(Vs),np.array(hor),s.used,OUT,len(OUT))
    o=OUT[:c];o=o[np.argsort(-o[:,0])[:top]].copy();return o
  def window(s,rc,cand,reach=2):
    """composite of neighbors within reach + cand"""
    r,c=rc;L=[]
    for dr in(-1,0,1):
      for dc in range(-reach,reach+1):
        k=(r+dr,c+dc)
        if k in s.cell and k!=rc:L.append(s.cell[k][:4])
    return L
  def compose(s,L,box):
    x0,y0,x1,y1=box;I=np.zeros((y1-y0,x1-x0),np.float32);A=np.zeros_like(I)
    for j,q,X,Y in L:
      a=orient(AL[j],q);v=orient(INK[j],q)
      if j in LINES: v=v*0
      h,w=a.shape;yy0=max(y0,Y);yy1=min(y1,Y+h);xx0=max(x0,X);xx1=min(x1,X+w)
      if yy1<=yy0 or xx1<=xx0: continue
      sa=a[yy0-Y:yy1-Y,xx0-X:xx1-X];sv=v[yy0-Y:yy1-Y,xx0-X:xx1-X]
      I[yy0-y0:yy1-y0,xx0-x0:xx1-x0][sa]=sv[sa];A[yy0-y0:yy1-y0,xx0-x0:xx1-x0][sa]=1
    return I,A
  def content(s,rc,cands,verbose=False):
    """nats for each cand"""
    L=s.window(rc,None);res=[]
    if not len(cands): return np.zeros(0)
    base={};xs=cands[:,3].astype(int);bx0=xs.min()-34;bx1=(xs+HW[cands[:,1].astype(int),cands[:,2].astype(int),1]).max()+34
    for sc,j,q,X,Y in cands:
      j,q,X,Y=int(j),int(q),int(X),int(Y);H,W=HW[j,q];t=0.
      # rule lines
      for k,sn,sd,far,h in s.nbrs(rc):
        nj,nq,nX,nY,_=s.cell[k]
        def lpos(jj,qq,X,Y):
          if jj not in LINES: return None
          ax,p=LINES[jj];z=np.zeros(AL[jj].shape,bool)
          if ax==0:z[int(p)]=1
          else:z[:,int(p)]=1
          z=orient(z,qq);hz=z.all(1).any();return (1,Y+z.any(1).argmax()) if hz else (0,X+z.any(0).argmax())
        a=lpos(nj,nq,nX,nY);b=lpos(j,q,X,Y)
        a=a if a and a[0]==h else None;b=b if b and b[0]==h else None
        if a and b: t+= 5. if abs(a[1]-b[1])<=1 else -8.
        elif a or b: t-=5.
      if j in LINES and lineaxis(j,q)==0: t-=8.
      if j in LINES:
        t-=2.
        if any(l[0]-FN[l[1]].BL<Y+H-6 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+6 for l in s.lines): t-=8.
      ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
      if not ln:
        res.append(t+(0 if not HASINK[j] or not ln else 0));continue
      if HASINK[j]:
        # must be explained by registered lines
        E=float((INK[j]**2).sum());expl=0;tot=0
        for Yb,fn in ln:
          b=Yb-Y
          tb=RS[j].get(fn)
          F=FN[fn]
          if tb is None or not 0<=b+BO<110: continue
          I=orient(INK[j],q);lo=max(0,b-F.BL);hi=max(0,b-F.BL+F.HF);bi=float((I[lo:hi]**2).sum())
          expl+=bi;tot+=min(tb[q,b+BO],98)-(E-bi) # strip cost
        ql=(tot+(E-expl)-Smin[j])/LAMB
        if ql>14: res.append(t-ql);continue
      for Yb,fn in ln:
        F=FN[fn];key=(Yb,fn)
        if key not in base:
          I,A=s.compose(L,(bx0,Yb-F.BL,bx1,Yb-F.BL+F.HF));CT=colcost(I,A,F);base[key]=(CT,decode_ct(CT,bx1-bx0,F))
        CT0,v0=base[key]
        I,A=s.compose([(j,q,X,Y)],(X,Yb-F.BL,X+W,Yb-F.BL+F.HF))
        CT=CT0.copy();CT[:,X-bx0:X-bx0+W]+=colcost(I,A,F)
        t-=(decode_ct(CT,bx1-bx0,F)-v0)/LAMB
      if HASINK[j]:t+=Smin[j]/LAMB - (E-expl)/LAMB
      res.append(t)
    return np.array(res)
  def quick(s,o,keep=45):
    j=o[:,1].astype(int);q=o[:,2].astype(int);Y=o[:,4].astype(int);H=HW[j,q,0]
    tot=np.zeros(len(o));expl=np.zeros(len(o));anyl=np.zeros(len(o),bool)
    for Yb,fn in s.lines:
      F=FN[fn];b=Yb-Y;hit=(Yb-F.BL<Y+H-3)&(Yb-F.BL+F.HF>Y+3);anyl|=hit
      lo=np.clip(b-F.BL,0,44);hi=np.clip(b-F.BL+F.HF,0,44);bi=CI[j,q,hi]-CI[j,q,lo]
      bb=b+BO;ok=hit&(bb>=0)&(bb<110);tb=np.where(ok,TB[fn][j,q,np.clip(bb,0,109)],0)
      tot+=np.where(ok,tb-(EI[j]-bi),0);expl+=np.where(ok,bi,0)
    ql=(tot+(EI[j]-expl)-Smin[j])/LAMB
    p=o[:,0]+np.where(HASINK[j]&anyl,5-np.minimum(ql,60),0)
    k=np.argsort(-p)[:keep];k=k[p[k]>p[k[0]]-22]
    # always keep some blanks
    bl=np.nonzero(~HASINK[j])[0][:12];k=np.unique(np.r_[k,bl]);return o[k]
  def autoline(s,rc):
    j,q,X,Y,_=s.cell[rc]
    if not HASINK[j]: return
    H=HW[j,q][0]
    if any(l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3 for l in s.lines): return
    c=[(v,f,b-BO) for f,t in RS[j].items() for b,v in enumerate(t[q])];c.sort()
    alt=[x for x in c if x[0]<c[0][0]+.03]
    if len(alt)==1 or all(x[1:]==alt[0][1:] for x in alt): s.lines.append((Y+c[0][2],c[0][1]));print('LINE',s.lines[-1],'from',j)
  def evalcell(s,rc,keep=10):
    if rc in s.cache:
      r=s.cache[rc]
      if r is None or not s.used[r[:4,2].astype(int)].any(): return r
    o=s.shape(rc)
    if len(o)==0: s.cache[rc]=None;return None
    o=o[o[:,0]>o[0,0]-9]
    if len(o)>25: o=s.quick(o)
    if len(o)==0: s.cache[rc]=None;return None
    near=any(l[0]-40<s_y(s,rc)<l[0]+40 for l in s.lines)
    c=s.content(rc,o);tot=o[:,0]+c
    k=np.argsort(-tot)[:keep];r=np.c_[tot[k],o[k],c[k]]
    s.cache[rc]=r;return r
  def frontier(s):
    f={}
    for (r,c) in s.cell:
      for d in((0,1),(1,0),(0,-1),(-1,0)):
        k=(r+d[0],c+d[1])
        if k not in s.cell:f[k]=f.get(k,0)+1
    return f
  def step(s,verbose=0,minm=1.0,limit=None):
    best=None
    for rc,n in s.frontier().items():
      if limit and not limit(rc): continue
      r=s.evalcell(rc)
      if r is None: continue
      m=r[0,0]-(np.logaddexp.reduce(r[1:,0]) if len(r)>1 else -5)
      m=min(m,r[0,0]-4.5)  # prior: log(#cands)
      if best is None or m>best[0]:best=(m,rc,r)
    if best is None or best[0]<minm: return best and (best[0],None)
    m,rc,r=best;s.place(rc,r[0,2],r[0,3],r[0,4],r[0,5],m);
    if m>1.5: s.autoline(rc)
    return m,rc
def s_y(s,rc): return 0
def render(s,fn,sc=2):
  X0=min(c[2] for c in s.cell.values());Y0=min(c[3] for c in s.cell.values());X1=max(c[2] for c in s.cell.values())+40;Y1=max(c[3] for c in s.cell.values())+40
  im=np.full((Y1-Y0,X1-X0),110,np.uint8)
  for rc,(j,q,X,Y,_) in s.cell.items():
    a=orient(AL[j],q);v=((1-orient(INK[j],q)).clip(0,1)*255).astype(np.uint8);sl=im[Y-Y0:Y-Y0+a.shape[0],X-X0:X-X0+a.shape[1]];sl[a]=v[a]
  im=Image.fromarray(im);im=im.resize((im.width*sc,im.height*sc),Image.LANCZOS) if sc!=1 else im;im.save(fn);return X0,Y0
