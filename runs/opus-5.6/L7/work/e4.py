s=open('grow.py').read()
s=s.replace("xl=X-46;xr=X+W+46","xl=X-36;xr=X+W+36")
s=s.replace('''    o=o[o[:,0]>o[0,0]-9]
''','''    o=o[o[:,0]>o[0,0]-9]
    if len(o)>25: o=s.quick(o)
''')
s=s.replace('''  def evalcell(''','''  def quick(s,o,keep=45):
    """prefilter by own-line cost"""
    p=o[:,0].copy()
    for n,(sc,j,q,X,Y) in enumerate(o):
      j,q,X,Y=int(j),int(q),int(X),int(Y)
      if HASINK[j]:
        H=HW[j,q][0];ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
        if ln:
          E=float((INK[j]**2).sum());tot=0;expl=0
          for Yb,fn in ln:
            b=Yb-Y;tb=RS[j].get(fn);F=FN[fn]
            if tb is None or not 0<=b+BO<110: continue
            I=orient(INK[j],q);lo=max(0,b-F.BL);hi=max(0,b-F.BL+F.HF);bi=float((I[lo:hi]**2).sum())
            expl+=bi;tot+=min(tb[q,b+BO],98)-(E-bi)
          ql=(tot+(E-expl)-Smin[j])/LAMB
          p[n]+=5-min(ql,60)
    k=np.argsort(-p)[:keep];k=k[p[k]>p[k[0]]-22];return o[np.sort(k)]
  def autoline(s,rc):
    j,q,X,Y,_=s.cell[rc]
    if not HASINK[j]: return
    H=HW[j,q][0]
    if any(l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3 for l in s.lines): return
    c=[(v,f,b-BO) for f,t in RS[j].items() for b,v in enumerate(t[q])];c.sort()
    alt=[x for x in c if x[0]<c[0][0]+.03]
    if len(alt)==1 or all(x[1:]==alt[0][1:] for x in alt): s.lines.append((Y+c[0][2],c[0][1]));print('LINE',s.lines[-1],'from',j)
  def evalcell(''',1)
s=s.replace("r[0,5],m);return m,rc","r[0,5],m);s.autoline(rc);return m,rc")
open('grow.py','w').write(s)
