import numpy as np,pickle,sys
from collections import defaultdict
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
R3=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb')); valid=R3['valid']
ink={s:np.nansum(R3[s+'6'],1) for s in 'EWNS'}
PEN=float(sys.argv[2]) if len(sys.argv)>2 else 25
ew={};ns={}
for a,l in EW.items():
    for b,t,g,c,s in l: ew[(a,b)]=t
for a,l in NS.items():
    for b,t,g,c,s in l: ns[(a,b)]=t
Rot=np.array([[0,1],[-1,0]]); Mir=np.array([[-1,0],[0,1]])
MO=[]
for o in range(8):
    M=np.linalg.matrix_power(Rot,o%4)
    if o>=4: M=Mir@M
    MO.append(M)
def m2o(M):
    for o in range(8):
        if (MO[o]==M).all(): return o
TM=MO  # transforms indexed same way
def tf_idx(idx,t):
    return (idx//8)*8+m2o(TM[t]@MO[idx%8])
def tf_cell(rc,t):
    v=TM[t]@np.array([rc[1],rc[0]]); return (int(v[1]),int(v[0]))
import os
cl0,lk0=pickle.load(open(os.environ['INIT'],'rb'))
clusters={}; p2c={}; locked={}; cid=0
for k,cell in cl0.items():
    clusters[cid]=dict(cell); locked[cid]=lk0[k]
    for i in cell.values(): p2c[i//8]=cid
    cid+=1
for p in range(937):
    if p not in p2c:
        clusters[cid]={(0,0):p*8}; p2c[p]=cid; locked[cid]=False; cid+=1
def cur_idx(p):
    c=clusters[p2c[p]]
    for rc,i in c.items():
        if i//8==p: return rc,i
def adjcost(cellmap):
    pass
DIRS={(0,1):'R',(0,-1):'L',(1,0):'D',(-1,0):'U'}
import sys as _s; _s.path.insert(0,'/tmp/shredlab/L6/out')
from direct import pc_ew,pc_ns
def pair_cost(x,y,d):
    if d=='R': v=pc_ew(x,y); e=min(ink['E'][x],ink['W'][y])
    elif d=='L': v=pc_ew(y,x); e=min(ink['E'][y],ink['W'][x])
    elif d=='D': v=pc_ns(x,y); e=min(ink['S'][x],ink['N'][y])
    else: v=pc_ns(y,x); e=min(ink['S'][y],ink['N'][x])
    return v,e
def pair_cost_old(x,y,d):
    # x at cell, y at cell+d
    if d=='R': v=ew.get((x,y)); e=min(ink['E'][x],ink['W'][y])
    elif d=='L': v=ew.get((y,x)); e=min(ink['E'][y],ink['W'][x])
    elif d=='D': v=ns.get((x,y)); e=min(ink['S'][x],ink['N'][y])
    else: v=ns.get((y,x)); e=min(ink['S'][y],ink['N'][x])
    return v,e
def eval_hyp(A,B,t,off):
    ca=clusters[A]; cb=clusters[B]
    if locked[B] and t!=0: return None
    newb={}
    for rc,i in cb.items():
        r2=tf_cell(rc,t); r2=(r2[0]+off[0],r2[1]+off[1])
        if r2 in ca: return None
        i2=tf_idx(i,t)
        if not valid[i2]: return None
        newb[r2]=i2
    tot=0;n=0;miss=0;ev=0
    for rc,i in newb.items():
        for (dr,dc),d in DIRS.items():
            q=(rc[0]+dr,rc[1]+dc)
            if q in ca:
                v,e=pair_cost(i,ca[q],d); n+=1
                if v>60: miss+=1
                tot+=min(v,80); ev+=e
    return (tot,n,miss,ev,newb)
def hyps_for(A):
    H=set()
    ca=clusters[A]
    for rc,a in ca.items():
        for (dr,dc),d in DIRS.items():
            q=(rc[0]+dr,rc[1]+dc)
            if q in ca: continue
            if d=='R': cands=[b for b,*_ in EW.get(a,[])]
            elif d=='D': cands=[b for b,*_ in NS.get(a,[])]
            elif d=='L': cands=revEW.get(a,[])
            else: cands=revNS.get(a,[])
            for b2 in cands:
                B=p2c[b2//8]
                if B==A: continue
                rcb,b0=cur_idx(b2//8)
                # t such that TM[t]@MO[b0%8]==MO[b2%8]
                T=MO[b2%8]@np.linalg.inv(MO[b0%8]).round().astype(int)
                t=m2o(T)
                r2=tf_cell(rcb,t)
                off=(q[0]-r2[0],q[1]-r2[1])
                H.add((B,t,off))
    return H
revEW=defaultdict(list); revNS=defaultdict(list)
for a,l in EW.items():
    for b,*_ in l: revEW[b].append(a)
for a,l in NS.items():
    for b,*_ in l: revNS[b].append(a)
def quality(res):
    tot,n,miss,ev,_=res
    return tot/n + 6*miss/n - 2.0*np.log(n) 
MINQ=float(sys.argv[1]) if len(sys.argv)>1 else 4
hcache={}
def compute(A):
    out=[]
    for (B,t,off) in hyps_for(A):
        # evaluate with smaller cluster moving
        res=eval_hyp(A,B,t,off)
        if res is None: continue
        out.append((quality(res),B,t,off,res[1],res[2],res[3]))
    out.sort(key=lambda x:x[0])
    hcache[A]=out
for A in list(clusters): compute(A)
step=0
while True:
    # best hypothesis per moving cluster B and its margin
    byB=defaultdict(list)
    for A,lst in hcache.items():
        for q,B,t,off,n,miss,ev in lst:
            if A in clusters and B in clusters and (len(clusters[B])<len(clusters[A]) or (len(clusters[B])==len(clusters[A]) and B<A)):
                byB[B].append((q,A,t,off,n,miss,ev))
    cand=[]
    for B,l in byB.items():
        l.sort(key=lambda x:x[0])
        q=l[0][0]; sec=next((x[0] for x in l[1:] if (x[1],x[2],x[3])!=(l[0][1],l[0][2],l[0][3])),q+20)
        marg=sec-q
        n=l[0][4]; ev=l[0][6]
        # require evidence: multiple adjacencies or ink
        if l[0][5]>0 and l[0][5]>=n/3: continue
        need = (3.0 if ev>=2 else 99) if n==1 else (1.5 if n==2 else 0.7)
        if marg<need*MINQ: continue
        cand.append((-marg/need+0.3*q,B,l[0],marg))
    if not cand: break
    cand.sort(key=lambda x:x[0])
    sc,B,(q,A,t,off,n,miss,ev),marg=cand[0]
    if step==0: print([ (round(c[3],2),round(c[2][0],2),c[2][4],c[2][5]) for c in cand[:15]])
    # bigger cluster stays: but transform is of B relative to A; fine either way
    res=eval_hyp(A,B,t,off)
    for rc,i in res[4].items():
        clusters[A][rc]=i; p2c[i//8]=A
    locked[A]=locked[A] or locked[B]
    del clusters[B]; hcache.pop(B,None)
    compute(A)
    # other clusters' hyps referencing B are stale -> recompute those that referenced A or B
    for C in list(hcache):
        if C!=A and any(h[1] in (A,B) for h in hcache[C]): compute(C)
    step+=1
    if step%50==0: print(step,len(clusters),max(len(c) for c in clusters.values()),flush=True)
print('final clusters',len(clusters),sorted([len(c) for c in clusters.values()])[-10:])
pickle.dump((clusters,locked),open(os.environ['OUT'],'wb'))
byB=defaultdict(list)
for A,lst in hcache.items():
    for q,B,t,off,n,miss,ev in lst:
        if A in clusters and B in clusters: byB[B].append((q,A,t,off,n,miss,ev))
out=[]
for B,l in byB.items():
    l.sort(key=lambda x:x[0]); q=l[0][0]
    sec=next((x[0] for x in l[1:] if (x[1],x[2],x[3])!=(l[0][1],l[0][2],l[0][3])),q+20)
    out.append((round(sec-q,2),len(clusters[B]),l[0][4],l[0][5],round(l[0][6],1),round(q,2)))
out.sort(reverse=True)
print(out[:40])
