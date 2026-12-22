s=open('grow.py').read()
a=s.index("  def quick(");b=s.index("  def autoline(")
s=s[:a]+'''  def quick(s,o,keep=45):
    j=o[:,1].astype(int);q=o[:,2].astype(int);Y=o[:,4].astype(int);H=HW[j,q,0]
    tot=np.zeros(len(o));expl=np.zeros(len(o));anyl=np.zeros(len(o),bool)
    for Yb,fn in s.lines:
      F=FN[fn];b=Yb-Y;hit=(Yb-F.BL<Y+H-3)&(Yb-F.BL+F.HF>Y+3);anyl|=hit
      lo=np.clip(b-F.BL,0,K);hi=np.clip(b-F.BL+F.HF,0,K);bi=CI[j,q,hi]-CI[j,q,lo]
      bb=b+BO;ok=hit&(bb>=0)&(bb<110);tb=np.where(ok,TB[fn][j,q,np.clip(bb,0,109)],0)
      tot+=np.where(ok,tb-(EI[j]-bi),0);expl+=np.where(ok,bi,0)
    ql=(tot+(EI[j]-expl)-Smin[j])/LAMB
    p=o[:,0]+np.where(HASINK[j]&anyl,5-np.minimum(ql,60),0)
    k=np.argsort(-p)[:keep];k=k[p[k]>p[k[0]]-22]
    # always keep some blanks
    bl=np.nonzero(~HASINK[j])[0][:12];k=np.unique(np.r_[k,bl]);return o[k]
'''+s[b:]
s=s.replace("@nb.njit(cache=True)\ndef combine(",'''EI=np.array([(I**2).sum() for I in INK])
CI=np.zeros((N,8,K+1),np.float32)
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
def combine(''',1)
s=s.replace("top=150","top=2500").replace("    if len(o)>25: o=s.quick(o)\n","    if len(o)>25: o=s.quick(o)\n    if len(o)==0: s.cache[rc]=None;return None\n")
s=s.replace("if j in LINES or not ln:","if not ln:")
open('grow.py','w').write(s)
