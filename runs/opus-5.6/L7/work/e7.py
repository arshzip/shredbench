s=open('core.py').read()
s=s.replace("s.vc=np.array(s.vc);s.va=","s.setup(HF,WM);s.vc=np.array(s.vc);s.va=")
s=s.replace("@nb.njit(cache=True,fastmath=True)\ndef vitc(",'''  def setup(s,HF,WM):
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
    s.bc=B.transpose(1,0,2).reshape(HF,-1).copy();s.bc2=s.bc**2;s.nb=len(B)
@nb.njit(cache=True,fastmath=True)
def accum(CC,nbase,WM,n,vb,va):
  m=len(vb);out=np.zeros((n,m),np.float32);L=CC.shape[0]
  mx=np.zeros(nbase,np.int64)
  for v in range(m): mx[vb[v]]=max(mx[vb[v]],va[v])
  acc=np.zeros(WM+1,np.float32);
  # variants per base
  order=np.argsort(vb);st=np.zeros(nbase+1,np.int64)
  for v in range(m): st[vb[v]+1]+=1
  for b in range(nbase): st[b+1]+=st[b]
  for i in range(n):
    for b in range(nbase):
      a=0.0
      for c in range(mx[b]):
        a+=CC[i+c,b*WM+c];acc[c+1]=a
      for z in range(st[b],st[b+1]):
        v=order[z];out[i,v]=acc[va[v]]
  return out
@nb.njit(cache=True,fastmath=True)
def vitc(''')
s=s.replace("c=stripcost(S,M,F.GF,F.CF,F.G2,HF,WM)","c=stripcost(S,M,F,HF,WM)")
a=s.index("def stripcost(");b=s.index("T25=TF(")
s=s[:a]+'''def stripcost(S,M,F,HF,WM):
  CC=(S*S).sum(0)[:,None]-2*(S.T@F.bc)+M.T@F.bc2
  return accum(CC.astype(np.float32),F.nb,WM,S.shape[1]-WM+1,F.vb,F.va)
'''+s[b:]
open('core.py','w').write(s)
