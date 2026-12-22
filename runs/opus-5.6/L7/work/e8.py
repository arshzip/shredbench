s=open('core.py').read()
a=s.index("@nb.njit(cache=True,fastmath=True)\ndef accum(");b=s.index("@nb.njit(cache=True,fastmath=True)\ndef vitc(")
s=s[:a]+'''@nb.njit(cache=True,fastmath=True)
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
'''+s[b:]
a=s.index("def stripcost(");b=s.index("T25=TF(")
s=s[:a]+'''def stripcost(S,M,F,HF,WM):
  CT=(S*S).sum(0)[None]-2*(F.bcT@S)+F.bc2T@M
  return accum(CT,F.nb,WM,S.shape[1]-WM+1,F.vb,F.va)
'''+s[b:]
s=s.replace("s.bc2=s.bc**2;","s.bc2=s.bc**2;s.bcT=np.ascontiguousarray(s.bc.T).astype(np.float32);s.bc2T=s.bcT**2;")
open('core.py','w').write(s)
