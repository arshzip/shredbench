import json,numpy as np
from common import *
Z=np.load('compat3.npz'); DLR,DTB=Z['DLR'],Z['DTB']
VJ=json.load(open('V3.json')); V=[tuple([a,tuple(b)]) for a,b in VJ['V']]
info=Z['info']  # R,L,T,B sums
n=len(V)
eps=1e-3
import sys
THR=float(sys.argv[1]) if len(sys.argv)>1 else 0.95
cands=[]
def add(D,dirn,iR,iL):
    # D[i,j]: i then j
    for i in range(n):
        row=D[i]; srt=np.sort(row)
        for j in range(n):
            col=D[:,j]
            if row[j]>=9: continue
            inf=min(info[i,iR],info[j,iL])
            if max(info[i,iR],info[j,iL])<1.0: continue
            sec_i=srt[1] if srt[0]==row[j] else srt[0]
            cs=np.sort(col); sec_j=cs[1] if cs[0]==col[i] else cs[0]
            sc=(row[j]+eps)/(min(sec_i,sec_j)+eps)
            if sc<THR: cands.append((sc,row[j],dirn,i,j))
add(DLR,'LR',0,1); add(DTB,'TB',3,2)
cands.sort()
print(len(cands))
# clusters
piece_of=[v[0] for v in V]
cl={}  # cluster id -> {var: (x,y)}
where={}  # piece file -> (cid,var)
nid=0
def place_new(v):
    global nid
    cl[nid]={v:(0,0)}; where[piece_of[v]]=(nid,v); nid+=1
used_edges=[]
for sc,d,dirn,i,j in cands:
    pi,pj=piece_of[i],piece_of[j]
    if pi in where and where[pi][1]!=i: continue
    if pj in where and where[pj][1]!=j: continue
    if pi not in where: place_new(i)
    if pj not in where: place_new(j)
    ci,cj=where[pi][0],where[pj][0]
    if ci==cj:
        continue
    xi,yi=cl[ci][i]; xj,yj=cl[cj][j]
    dx,dy=(1,0) if dirn=='LR' else (0,1)
    ox=xi+dx-xj; oy=yi+dy-yj
    occ=set(cl[ci].values())
    if any((x+ox,y+oy) in occ for (x,y) in cl[cj].values()): continue
    for v,(x,y) in cl[cj].items():
        cl[ci][v]=(x+ox,y+oy); where[piece_of[v]]=(ci,v)
    del cl[cj]
    used_edges.append((sc,dirn,i,j))
# drop singleton-unplaced
out=[]
for cid,m in sorted(cl.items(),key=lambda t:-len(t[1])):
    out.append([[V[v][0],list(V[v][1]),x,y] for v,(x,y) in m.items()])
json.dump(out,open('clusters.json','w'))
print([len(c) for c in out])
