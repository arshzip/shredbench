import numpy as np,pickle,sys,json
from collections import defaultdict
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
PEN=30.0
MR1,MR2,MR3,TC=[float(x) for x in (sys.argv[3:7] if len(sys.argv)>6 else (2,1,0.3,8))]
GAP=float(sys.argv[1]) if len(sys.argv)>1 else 3
ew={};ns={}; ewrev=defaultdict(list); nsrev=defaultdict(list)
for a,l in EW.items():
    for b,t,g,c,s in l: ew[(a,b)]=(t,s); ewrev[b].append(a)
for a,l in NS.items():
    for b,t,g,c,s in l: ns[(a,b)]=(t,s); nsrev[b].append(a)
def best_of(lst): return lst[0][1] if lst else 99
# best buddy check
def bbEW(a):
    l=EW.get(a,[])
    if not l: return None
    b=l[0][0]
    # is a the best left-neighbor of b?
    cands=[(ew[(x,b)][0],x) for x in ewrev[b]]
    return b if min(cands)[1]==a else None
def bbNS(a):
    l=NS.get(a,[])
    if not l: return None
    b=l[0][0]
    cands=[(ns[(x,b)][0],x) for x in nsrev[b]]
    return b if min(cands)[1]==a else None
R3=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb'))
seed=None;bs=-1
for a in EW:
    l=EW[a]
    if len(l)>1 and np.nansum(R3['E6'][a])>4 and bbEW(a) is not None:
        m=(l[1][1]-l[0][1])
        if m>bs: bs=m; seed=a
for a in []:
    sc=0
    b=bbEW(a); c=bbNS(a)
    if b is not None and c is not None:
        sc=1/(1+EW[a][0][1]+NS[a][0][1])
        if sc>bs: bs=sc; seed=a
print('seed',seed,bs)
cell={}; where={}; used=set(); pos={}
def place(idx,rc,xy):
    cell[rc]=idx; where[idx]=rc; used.add(idx//8); pos[idx]=xy
C=lambda i,k: np.array(F[i]['C'][k],float)
place(seed,(0,0),(0.0,0.0))
def evaluate(rc):
    r,c=rc
    nb={}
    for d,(dr,dc) in {'L':(0,-1),'R':(0,1),'U':(-1,0),'D':(1,0)}.items():
        q=(r+dr,c+dc)
        if q in cell: nb[d]=cell[q]
    cand=set()
    if 'L' in nb: cand|={b for b,*_ in EW.get(nb['L'],[])}
    if 'R' in nb: cand|=set(ewrev[nb['R']])
    if 'U' in nb: cand|={b for b,*_ in NS.get(nb['U'],[])}
    if 'D' in nb: cand|=set(nsrev[nb['D']])
    res=[]
    for x in cand:
        if x//8 in used: continue
        t=0
        for d,y in nb.items():
            if d=='L': v=ew.get((y,x))
            elif d=='R': v=ew.get((x,y))
            elif d=='U': v=ns.get((y,x))
            else: v=ns.get((x,y))
            t+= v[0] if v else PEN
        res.append((t,x))
    res.sort()
    if not res: return None
    nn=len(nb)
    best=res[0]; sec=res[1][0] if len(res)>1 else best[0]+PEN
    margin=(sec-best[0])
    mreq={1:MR1,2:MR2}.get(nn,MR3)
    ok = margin>=mreq and best[0]/nn<TC
    key=(0 if ok else 1, -min(margin,30)/nn**0.5 + best[0]/nn*0.2)
    return (key,best[0]/nn,nn,margin,best[1])
def position(idx,rc):
    r,c=rc; ps=[]
    for d,(dr,dc) in {'L':(0,-1),'R':(0,1),'U':(-1,0),'D':(1,0)}.items():
        q=(r+dr,c+dc)
        if q not in cell: continue
        y=cell[q]; P=np.array(pos[y])
        if d=='L':
            s=ew.get((y,idx),(0,0))[1]; tl=P+C(y,'TR')-C(y,'TL')+[GAP,s]
        elif d=='U':
            s=ns.get((y,idx),(0,0))[1]; tl=P+C(y,'BL')-C(y,'TL')+[s,GAP]
        elif d=='R':
            s=ew.get((idx,y),(0,0))[1]; tl=P-[GAP,s]-(C(idx,'TR')-C(idx,'TL'))
        else:
            s=ns.get((idx,y),(0,0))[1]; tl=P-[s,GAP]-(C(idx,'BL')-C(idx,'TL'))
        ps.append(tl)
    return tuple(np.mean(ps,0))
frontier={}
def refresh(rc):
    for q in [(rc[0],rc[1]-1),(rc[0],rc[1]+1),(rc[0]-1,rc[1]),(rc[0]+1,rc[1])]:
        if q not in cell: frontier[q]=None
refresh((0,0))
log=[]
MAXR=int(sys.argv[2]) if len(sys.argv)>2 else 999
while True:
    for q in list(frontier):
        if q in cell: del frontier[q]; continue
        v=frontier[q]
        if v is None or v[4]//8 in used: frontier[q]=evaluate(q)
    opts=[(v,q) for q,v in frontier.items() if v is not None]
    if not opts: break
    v,q=min(opts)
    if v[0][0]==1: break
    place(v[4],q,position(v[4],q)); log.append((q,v))
    # invalidate neighbors
    for qq in [(q[0],q[1]-1),(q[0],q[1]+1),(q[0]-1,q[1]),(q[0]+1,q[1])]:
        if qq in frontier: frontier[qq]=None
    refresh(q)
    if len(cell)>=MAXR: break
print('placed',len(cell))
rs=[q[0] for q in cell]; cs=[q[1] for q in cell]
print('rows',min(rs),max(rs),'cols',min(cs),max(cs))
pickle.dump((cell,pos,log),open('/tmp/shredlab/L6/out/asm.pkl','wb'))
