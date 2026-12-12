import json,numpy as np,sys
from common import fs
Z=np.load('compat3.npz'); DLR,DTB,info=Z['DLR'],Z['DTB'],Z['info']
V=[(a,tuple(b)) for a,b in json.load(open('V3.json'))['V']]
n=len(V); piece=[v[0] for v in V]
C0=json.load(open(sys.argv[1]))
vidx={(a,tuple(b)):k for k,(a,b) in enumerate(V)}
clusters=[]
placed=set()
for c in C0:
    m={}
    for f,o,x,y in c: m[(x,y)]=vidx[(f,tuple(o))]; placed.add(f)
    clusters.append(m)
# singletons for unplaced pieces: all variants considered via separate candidate
INF=1.0
SMAX=float(sys.argv[4]) if len(sys.argv)>4 else 0.45
def adj_pairs(A,B,ox,oy):
    # B shifted by ox,oy; returns list of D for informative adjacencies, or None if overlap
    pa=set(A); 
    ds=[];nblank=0
    for (x,y),v in B.items():
        p=(x+ox,y+oy)
        if p in pa: return None
        for dx,dy,D,ia,ib,first in ((1,0,DLR,0,1,'A'),(-1,0,DLR,1,0,'B'),(0,1,DTB,3,2,'A'),(0,-1,DTB,2,3,'B')):
            q=(p[0]+dx,p[1]+dy)
            if q in pa:
                u=A[q]
                if first=='A': d=D[v,u]; inf=max(info[v,ia],info[u,ib])  # v then u
                else: d=D[u,v]; inf=max(info[v,ia],info[u,ib])
                if d>=9: return None
                if inf>=INF: ds.append(d)
    return ds
def best_merges():
    res=[]
    K=len(clusters)
    for a in range(K):
        A=clusters[a]
        for b in range(K):
            if a==b: continue
            B=clusters[b]
            # candidate offsets: from piece-level top matches: B piece v right-of A piece u
            offs=set()
            for (xa,ya),u in A.items():
                for (xb,yb),v in B.items():
                    for dx,dy in ((1,0),(0,1)):
                        offs.add((xa+dx-xb,ya+dy-yb))
            for ox,oy in offs:
                ds=adj_pairs(A,B,ox,oy)
                if not ds: continue
                res.append((np.mean(ds)-0.04*(len(ds)-1),len(ds),a,b,ox,oy))
    return res
def var_ok(A,B):
    pa={piece[v] for v in A.values()}
    return not any(piece[v] in pa for v in B.values())
it=0
while True:
    res=best_merges()
    if not res: break
    res.sort()
    # ratio test: best for a vs second best involving a or b
    done=False
    for s,cnt,a,b,ox,oy in res:
        if not var_ok(clusters[a],clusters[b]): continue
        others=[r[0] for r in res if (r[2] in (a,b) or r[3] in (a,b)) and not ({r[2],r[3]}=={a,b})]
        sec=min(others) if others else 9
        if s<SMAX and (s+0.02)/(sec+0.02)<float(sys.argv[2]):
            A=clusters[a]
            for (x,y),v in clusters[b].items(): A[(x+ox,y+oy)]=v
            del clusters[b]; done=True; it+=1; break
    if not done: break
print(it,sorted([len(c) for c in clusters],reverse=True)[:20])
out=[[[V[v][0],list(V[v][1]),x,y] for (x,y),v in c.items()] for c in sorted(clusters,key=lambda c:-len(c))]
json.dump(out,open(sys.argv[3],'w'))
