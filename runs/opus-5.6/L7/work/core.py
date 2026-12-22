from dec4 import *
import pickle,math
# ---- side profiles for every orientation. side 0=L 1=R 2=T 3=B ; start,len,pos
SS=np.zeros((N,8,4),np.int16);SN=np.zeros((N,8,4),np.int16);SP=np.zeros((N,8,4,K),np.int16)
HW=np.zeros((N,8,2),np.int16)
def _prof(R):
  ok=R>-900;ys=np.nonzero(ok)[0];return ys
for i in range(N):
  for o in range(8):
    A=orient(AL[i],o);H,W=A.shape;HW[i,o]=(H,W)
    r=A.any(1);c=A.any(0)
    L=np.where(r,A.argmax(1),999);R=np.where(r,W-1-A[:,::-1].argmax(1),-999)
    T=np.where(c,A.argmax(0),999);B=np.where(c,H-1-A[::-1].argmax(0),-999)
    for s,(E,ok,sg) in enumerate(((L,r,1),(R,r,-1),(T,c,1),(B,c,-1))):
      ys=np.nonzero(ok)[0];m=np.median(E[ok]);y0,y1=ys[0],ys[-1]
      while sg*(E[y0]-m)>3:y0+=1
      while sg*(E[y1]-m)>3:y1-=1
      SS[i,o,s]=y0;SN[i,o,s]=y1-y0+1;SP[i,o,s,:y1-y0+1]=E[y0:y1+1]
EC=np.array([2.0,1.15,-1.2,-3.5],np.float32)
@nb.njit(cache=True)
def side_all(sa,na,pa,far,SS,SN,SP,sb):
  """neighbor abs profile: start sa, len na, pos pa (abs). candidate side sb. far=+1 if candidate lies at larger coordinate.
  returns score[n,8,5], along-origin U0 (candidate offset along the edge), perp origin V"""
  n=SS.shape[0];S=np.full((n,8,5),-1e3,np.float32);U=np.zeros((n,8,5),np.int32);V=np.zeros((n,8,5),np.int32)
  for j in nb.prange(n):
    for q in range(8):
      s2=SS[j,q,sb];l2=SN[j,q,sb]
      for t in range(5):
        u=sa+(t-2)-s2 # candidate origin so that its start = sa+t-2
        e=abs((sa+na)-(u+s2+l2))
        if e>2: continue
        d0=t-2 # row k abs= sa+k ; cand index = k-d0
        k0=max(1,1+d0);k1=min(na-1,l2+d0-1)
        if k1-k0<4: continue
        km=(k0+k1)//2;c0=pa[km]-SP[j,q,sb,km-d0]
        best=-1e3;bc=0
        for c in (c0-1,c0,c0+1):
          sc=0.0;pd=0
          for k in range(k0,k1):
            if pa[k]-SP[j,q,sb,k-d0]!=c:
              sc-=8.0 if pd==0 else 1.5;pd=1
            else:
              pd=0
              if k>k0:
                sc+=3.0 if pa[k]!=pa[k-1] else 0.055
          if sc>best:best=sc;bc=c
        S[j,q,t]=best+EC[abs(d0)]+EC[e];U[j,q,t]=u;V[j,q,t]=bc+7*far
  return S,U,V
# ---- text decode on composites
AB=[c for c in CH if c not in '%+=#•$/’‘“”·–&']+['—']
class TF:
  def __init__(s,name,size,amp,HF,BL):
    f=ImageFont.truetype(FD+name,size);s.HF=HF;s.BL=BL;s.f=f
    U,B=lm(CH);ix={c:i for i,c in enumerate(CH)};a=np.array([ix[c] for c in AB])
    s.U=U[a].astype(np.float32);s.B=B[a][:,a].astype(np.float32);sp=AB.index(' ');s.B[sp,sp]=.4
    G=[];C=[];s.vc=[];s.va=[];s.vp=[]
    WM=int(max(f.getlength(c) for c in AB))+3;s.WM=WM
    s.ext=[]
    for k,c in enumerate(AB):
      l=f.getlength(c);fl=math.floor(l+.02);ce=math.ceil(l-.02)
      vs={fl:.2,ce:.2} if fl!=ce else {fl:0}
      for d in(fl-1,ce+1): vs[d]=4.
      im=Image.new('L',(WM+20,HF),0);ImageDraw.Draw(im).text((0,BL),c,font=f,fill=255,anchor='ls')
      g=np.array(im)[:,:WM].astype(np.float32)/255*amp
      for w,p in vs.items():
        h=g.copy()
        h[:,w:]=0;m=np.zeros_like(h);m[:,:w]=1
        G.append(h);C.append(m);s.vc.append(k);s.va.append(w);s.vp.append(p)
    # f overhang composites: treat 'f'+x as char x reached from f : approximated by blended glyphs
    s.vf=[0]*len(G);fi=AB.index('f');s.fi=fi
    im=Image.new('L',(WM+20,HF),0);ImageDraw.Draw(im).text((0,BL),'f',font=f,fill=255,anchor='ls');gf=np.array(im).astype(np.float32)/255*amp
    n0=len(G)
    for x in range(n0):
      k=s.vc[x];w=s.va[x]
      if s.vp[x]>3 or not (AB[k].islower() or AB[k] in ' .,-'):continue
      for fw,fp in ((9,.15),(10,.7)) if size==25 else ((int(f.getlength('f')),.2),(int(f.getlength('f'))+1,.7)):
        h=G[x].copy();o=gf[:,fw:fw+WM];h[:,:o.shape[1]]=np.maximum(h[:,:o.shape[1]],o);h[:,w:]=0
        G.append(h);C.append(C[x]);s.vc.append(k);s.va.append(w);s.vp.append(s.vp[x]+fp);s.vf.append(1)
    s.vf=np.array(s.vf)
    m=len(G);s.GF=np.array(G).reshape(m,-1);s.CF=np.array(C).reshape(m,-1);s.G2=s.GF**2
    s.setup(HF,WM);s.vc=np.array(s.vc);s.va=np.array(s.va);s.vp=np.array(s.vp,np.float32)
  def setup(s,HF,WM):
    """unique base bitmaps: group variants with same prefix bitmap"""
    m=len(s.GF);G=s.GF.reshape(m,HF,WM);base=[];vb=np.zeros(m,int)
    for x in range(m):
      w=s.va[x]
      for y,(g,wy) in enumerate(base):
        c=min(w,wy)
        if np.array_equal(g[:,:c],G[x][:,:c]) and abs(w-wy)<=4 and s.vc[x]==base_c[y]:
          if w>wy: base[y]=(G[x],w)
          vb[x]=y;break
      else:
        if not base: base_c=[]
        base.append((G[x],w));base_c.append(s.vc[x]);vb[x]=len(base)-1
    s.vb=vb;B=np.array([b[0] for b in base]) # nb,HF,WM
    s.bc=B.transpose(1,0,2).reshape(HF,-1).copy();s.bc2=s.bc**2;s.bcT=np.ascontiguousarray(s.bc.T).astype(np.float32);s.bc2T=s.bcT**2;s.nb=len(B)
@nb.njit(cache=True,fastmath=True)
def accum(CT,nbase,WM,n,vb,va):
  # CT [col, L] contiguous per column
  m=len(vb);out=np.zeros((n,m),np.float32)
  mx=np.zeros(nbase,np.int64)
  for v in range(m): mx[vb[v]]=max(mx[vb[v]],va[v])
  order=np.argsort(vb);st=np.zeros(nbase+1,np.int64)
  for v in range(m): st[vb[v]+1]+=1
  for b in range(nbase): st[b+1]+=st[b]
  acc=np.zeros(n,np.float32)
  for b in range(nbase):
    acc[:]=0
    for c in range(mx[b]):
      row=CT[b*WM+c]
      for i in range(n): acc[i]+=row[i+c]
      for z in range(st[b],st[b+1]):
        v=order[z]
        if va[v]==c+1:
          for i in range(n): out[i,v]=acc[i]
  return out
@nb.njit(cache=True,fastmath=True)
def vitc(c,vc,va,vp,vf,fi,WM,W,U,B,lam):
  g=len(U);nv=len(vc);L=WM+W+WM+2
  D=np.full((L,g),1e9,np.float32);best=1e9;be=0;bg=0;m=np.zeros(g,np.float32)
  bp=np.full((L,g),-2,np.int32)
  pb=np.zeros(g,np.int32)
  for i in range(1,WM+W):
    if i<=WM:
      for k in range(g): m[k]=lam*U[k];pb[k]=-1
    else:
      m[:]=1e9
      for q in range(g):
        dq=D[i,q]
        if dq<1e8:
          if q==fi: continue
          for k in range(g):
            v=dq+lam*B[q,k]
            if v<m[k]:m[k]=v;pb[k]=q
    for x in range(nv):
      k=vc[x];e=i+va[x]
      if e<=WM: continue
      if vf[x]:
        if i<=WM: continue
        v=D[i,fi]+lam*B[fi,k]+c[i,x]+lam*vp[x];pq=fi
      else:
        v=m[k]+c[i,x]+lam*vp[x];pq=pb[k]
      if v>1e8: continue
      if v<D[e,k]:
        D[e,k]=v;bp[e,k]=pq*100+va[x] if pq>=0 else -1000-va[x]
        if e>=WM+W and v<best:best=v;be=e;bg=k
  out=[(be,bg)];e,k=be,bg
  while True:
    r=bp[e,k]
    if r==-2: break
    if r<=-1000:
      out.append((e+r+1000,-1));break
    q=r//100;s=e-r%100;out.append((s,q));e,k=s,q
  return best,out
LAMB=.012
def strip_decode(I,A,F,b,txt=False):
  """decode line with baseline row b over composite; cost only of band rows. unobserved ok"""
  t=b-F.BL;H,W=I.shape;HF,WM=F.HF,F.WM
  S=np.zeros((HF,W+2*WM),np.float32);M=np.zeros_like(S);r0,r1=max(0,t),min(H,t+HF)
  if r1<=r0:return 0.,'' 
  S[r0-t:r1-t,WM:WM+W]=I[r0:r1]*A[r0:r1];M[r0-t:r1-t,WM:WM+W]=A[r0:r1]
  c=stripcost(S,M,F,HF,WM)
  v,p=vitc(c,F.vc,F.va,F.vp,F.vf,F.fi,WM,W,F.U,F.B,LAMB)
  if txt: return float(v),''.join(AB[g] for _,g in p[::-1] if g>=0),p[-1][0]-WM,[ (e-WM,AB[g]) for e,g in p[::-1] if g>=0]
  return float(v),''
def colcost(I,A,F):
  """I,A are [HF,w] band images -> CT columns"""
  S=I*A;return (S*S).sum(0)[None]-2*(F.bcT@S)+F.bc2T@A
def decode_ct(CT,W,F):
  Z=np.zeros((CT.shape[0],W+2*F.WM),np.float32);Z[:,F.WM:F.WM+W]=CT
  c=accum(Z,F.nb,F.WM,W+F.WM+1,F.vb,F.va)
  return vitc(c,F.vc,F.va,F.vp,F.vf,F.fi,F.WM,W,F.U,F.B,LAMB)[0]
def stripcost(S,M,F,HF,WM):
  CT=(S*S).sum(0)[None]-2*(F.bcT@S)+F.bc2T@M
  return accum(CT,F.nb,WM,S.shape[1]-WM+1,F.vb,F.va)
T25=TF('DejaVuSerif.ttf',25,.88,29,21)
T22=TF('DejaVuSerif.ttf',22,.64,26,19)
B40=TF('DejaVuSerif-Bold.ttf',40,.88,42,31)
