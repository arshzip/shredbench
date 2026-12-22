s=open('beam.py').read()
s=s.replace('''    if len(ST)>=4:
      with mp.get_context('fork').Pool(2) as p: res=p.map(_bw,range(len(ST)),2)
    else: res=[_bw(k) for k in range(len(ST))]
''','''    keys=[]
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
''').replace("PITCHMIN=30","PITCHMIN=30;POOL=None")
# collapse duplicates states: same new cells
s=s.replace("ch.sort(key=lambda c:-c[0]);","ch.sort(key=lambda c:-c[0]);nev=len(U);").replace("len(B),s.lines[-1:]","len(B),nev,s.lines[-1:]")
open('beam.py','w').write(s)
