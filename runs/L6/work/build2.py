import numpy as np,pickle,sys
loops=pickle.load(open('/tmp/shredlab/L6/out/loops.pkl','rb'))
R3=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb')); valid=R3['valid']
Rot=np.array([[0,1],[-1,0]]); Mir=np.array([[-1,0],[0,1]])
MO=[(Mir if o>=4 else np.eye(2,dtype=int))@np.linalg.matrix_power(Rot,o%4) for o in range(8)]
def m2o(M): return [o for o in range(8) if (MO[o]==M).all()][0]
INV={o:m2o(np.round(np.linalg.inv(MO[o])).astype(int)) for o in range(8)}
def tf_idx(idx,t): return (idx//8)*8+m2o(MO[t]@MO[idx%8])
def tf_cell(rc,t):
    v=MO[t]@np.array([rc[1],rc[0]]); return (int(v[1]),int(v[0]))
import os
clusters={}; p2c={}; nid=0; locked={}
INIT=os.environ.get('INIT')
if INIT:
    cl0,lk0=pickle.load(open(INIT,'rb'))
    for k,c in cl0.items():
        if len(c)<2: continue
        clusters[nid]=dict(c); locked[nid]=lk0[k]
        for i in c.values(): p2c[i//8]=nid
        nid+=1
def transform_map(cmap,t,off):
    out={}
    for rc,i in cmap.items():
        r2=tf_cell(rc,t); out[(r2[0]+off[0],r2[1]+off[1])]=tf_idx(i,t)
    return out
def align(cmap_src, piece, target_rc, target_idx):
    # find t,off mapping src so that piece lands at target_rc with target_idx
    rc_s,i_s=[(rc,i) for rc,i in cmap_src.items() if i//8==piece][0]
    T=MO[target_idx%8]@np.round(np.linalg.inv(MO[i_s%8])).astype(int)
    t=m2o(T); r2=tf_cell(rc_s,t)
    return t,(target_rc[0]-r2[0],target_rc[1]-r2[1])
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
ewc={(a,b):t for a,l in EW.items() for b,t,g,c,s in l}
nsc={(a,b):t for a,l in NS.items() for b,t,g,c,s in l}
BADT=float(sys.argv[1]) if len(sys.argv)>1 else 30
def seam_ok(base,m):
    tot=0;bad=0
    for rc,i in m.items():
        if rc in base: continue
        for (dr,dc),kind in (((0,1),'E'),((0,-1),'W'),((1,0),'S'),((-1,0),'N')):
            q=(rc[0]+dr,rc[1]+dc)
            if q not in base or q in m and m[q]==base.get(q) and False: pass
            if q not in base: continue
            j=base[q]
            if kind=='E': v=ewc.get((i,j))
            elif kind=='W': v=ewc.get((j,i))
            elif kind=='S': v=nsc.get((i,j))
            else: v=nsc.get((j,i))
            tot+=1
            if v is None or v>BADT: bad+=1
    return tot,bad
def try_merge(base, other, other_locked=False):
    # other: cmap; base: cmap; find shared piece
    shared=[i//8 for i in other.values() if i//8 in {j//8 for j in base.values()}]
    if not shared: return None
    pf=shared[0]
    rcb,ib=[(rc,i) for rc,i in base.items() if i//8==pf][0]
    t,off=align(other,pf,rcb,ib)
    if other_locked and t!=0: return None
    m=transform_map(other,t,off)
    bfiles={i//8:(rc,i) for rc,i in base.items()}
    for rc,i in m.items():
        if not valid[i]: return None
        if rc in base and base[rc]!=i: return None
        if i//8 in bfiles and bfiles[i//8]!=(rc,i): return None
    tot,bad=seam_ok(base,m)
    if bad>0 and bad>0.15*tot: return None
    out=dict(base); out.update(m); return out
acc=0
for k,(sc,A,B,C,D) in enumerate(loops):
    lm={(0,0):A,(0,1):B,(1,0):C,(1,1):D}
    cids={p2c[i//8] for i in lm.values() if i//8 in p2c}
    if not cids:
        clusters[nid]=lm; locked[nid]=False
        for i in lm.values(): p2c[i//8]=nid
        nid+=1; acc+=1; continue
    cids=sorted(cids,key=lambda c:(-locked.get(c,False),-len(clusters[c])))
    base=clusters[cids[0]]
    new=try_merge(base,lm)
    if new is None: continue
    ok=True
    for c in cids[1:]:
        n2=try_merge(new,clusters[c],locked.get(c,False) and locked.get(cids[0],False))
        if n2 is None: ok=False;break
        new=n2
    if not ok: continue
    clusters[cids[0]]=new
    locked[cids[0]]=any(locked.get(c,False) for c in cids)
    for c in cids[1:]: del clusters[c]
    for i in new.values(): p2c[i//8]=cids[0]
    acc+=1
sz=sorted([len(c) for c in clusters.values()],reverse=True)
print('accepted',acc,'clusters',len(clusters),sz[:15],'pieces',sum(sz))
pickle.dump((clusters,locked),open(os.environ.get('OUT','/tmp/shredlab/L6/out/lclusters2.pkl'),'wb'))
