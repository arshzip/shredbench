import numpy as np,pickle,sys
from collections import defaultdict
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
R3=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb'))
PEN=30.0; GAP=3.0
M1,M2,M3,TC,INK=[float(x) for x in sys.argv[1:6]]
ink={s:np.nansum(R3[s+'6'],1) for s in 'EWNS'}
ew={};ns={}; ewrev=defaultdict(list); nsrev=defaultdict(list)
for a,l in EW.items():
    for b,t,g,c,s in l: ew[(a,b)]=(t,s); ewrev[b].append(a)
for a,l in NS.items():
    for b,t,g,c,s in l: ns[(a,b)]=(t,s); nsrev[b].append(a)
Cn=lambda i,k: np.array(F[i]['C'][k],float)
DIRS={'L':(0,-1),'R':(0,1),'U':(-1,0),'D':(1,0)}
used=set()
def pc(d,y,x):
    # cost of x placed with neighbor y in direction d (y is at d of x)
    if d=='L': v=ew.get((y,x)); e=min(ink['E'][y],ink['W'][x])
    elif d=='R': v=ew.get((x,y)); e=min(ink['E'][x],ink['W'][y])
    elif d=='U': v=ns.get((y,x)); e=min(ink['S'][y],ink['N'][x])
    else: v=ns.get((x,y)); e=min(ink['S'][x],ink['N'][y])
    return (v[0] if v else PEN), e
def grow(seed):
    cell={(0,0):seed}; pos={seed:(0.0,0.0)}; used.add(seed//8)
    frontier={}
    def nbrs(rc):
        return {d:cell[(rc[0]+dr,rc[1]+dc)] for d,(dr,dc) in DIRS.items() if (rc[0]+dr,rc[1]+dc) in cell}
    def evaluate(rc):
        nb=nbrs(rc); cand=set()
        if 'L' in nb: cand|={b for b,*_ in EW.get(nb['L'],[])}
        if 'R' in nb: cand|=set(ewrev[nb['R']])
        if 'U' in nb: cand|={b for b,*_ in NS.get(nb['U'],[])}
        if 'D' in nb: cand|=set(nsrev[nb['D']])
        res=[]
        for x in cand:
            if x//8 in used: continue
            t=0;ev=0
            for d,y in nb.items():
                c,e=pc(d,y,x); t+=c; ev+=e
            res.append((t,x,ev))
        if not res: return None
        res.sort(); nn=len(nb)
        best=res[0]; sec=res[1][0] if len(res)>1 else best[0]+PEN
        margin=sec-best[0]
        if nn==1: ok= (best[2]>=INK and margin>=M1) or (best[0]<=3 and margin>=2*M1)
        elif nn==2: ok= margin>=M2
        else: ok= margin>=M3
        ok = ok and best[0]/nn<TC
        return ((0 if ok else 1, -min(margin,40)/nn + 0.1*best[0]/nn), best[1])
    def position(idx,rc):
        ps=[]
        for d,y in nbrs(rc).items():
            P=np.array(pos[y])
            if d=='L': s=ew.get((y,idx),(0,0))[1]; tl=P+Cn(y,'TR')-Cn(y,'TL')+[GAP,s]
            elif d=='U': s=ns.get((y,idx),(0,0))[1]; tl=P+Cn(y,'BL')-Cn(y,'TL')+[s,GAP]
            elif d=='R': s=ew.get((idx,y),(0,0))[1]; tl=P-[GAP,s]-(Cn(idx,'TR')-Cn(idx,'TL'))
            else: s=ns.get((idx,y),(0,0))[1]; tl=P-[s,GAP]-(Cn(idx,'BL')-Cn(idx,'TL'))
            ps.append(tl)
        return tuple(np.mean(ps,0))
    def refresh(rc):
        for dr,dc in DIRS.values():
            q=(rc[0]+dr,rc[1]+dc)
            if q not in cell: frontier[q]=None
    refresh((0,0))
    while True:
        for q in list(frontier):
            if q in cell: del frontier[q]; continue
            v=frontier[q]
            if v is None or v[1]//8 in used: frontier[q]=evaluate(q)
        opts=[(v,q) for q,v in frontier.items() if v is not None]
        if not opts: break
        v,q=min(opts)
        if v[0][0]==1: break
        idx=v[1]; xy=position(idx,q)
        cell[q]=idx; pos[idx]=xy; used.add(idx//8)
        for dr,dc in DIRS.values():
            qq=(q[0]+dr,q[1]+dc)
            if qq in frontier: frontier[qq]=None
        refresh(q)
    return cell,pos
clusters=[]
while True:
    # seed: best mutual EW text pair with largest margin among unused
    best=None;bm=-1
    for a,l in EW.items():
        if a//8 in used or len(l)<2 or ink['E'][a]<INK: continue
        l2=[x for x in l if x[0]//8 not in used]
        if len(l2)<2: continue
        b=l2[0][0]
        if ink['W'][b]<INK: continue
        m=l2[1][1]-l2[0][1]
        if m>bm and l2[0][1]<TC: bm=m;best=a
    if best is None or bm<M1: break
    cell,pos=grow(best)
    if len(cell)<2: used.discard(best//8); break
    clusters.append((cell,pos))
    print('cluster',len(clusters),len(cell),'seedmargin',round(bm,1))
pickle.dump(clusters,open('/tmp/shredlab/L6/out/clusters.pkl','wb'))
print('used',len(used))
