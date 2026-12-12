import numpy as np,pickle,sys
R=pickle.load(open('pair.pkl','rb')); RB=pickle.load(open('robust.pkl','rb'))
cl=pickle.load(open('clusters.pkl','rb'))
fs=sorted(pickle.load(open('sides.pkl','rb')))
DIRS=[(-1,0),(0,1),(1,0),(0,-1)]
def sideat(d,m,s): return ((d+s)%4) if m==0 else ((s-d)%4)
g=cl[0]
cell=tuple(map(int,sys.argv[1:3]))
used=set(v[0] for v in g.values())
n=len(fs)
res=[]
for q in range(n):
    if q in used: continue
    for mq in (0,1):
        for sq in range(4):
            comps=[]
            for d in range(4):
                nb=(cell[0]+DIRS[d][0],cell[1]+DIRS[d][1])
                if nb not in g: continue
                p,m,s=g[nb]; i=4*q+sideat(d,mq,sq); j=4*p+sideat((d+2)%4,m,s); par=m^mq
                comps.append((round(R[par]['dL'][i,j],2),round(R[par]['dP'][i,j],2),round(RB[par][1][i,j],2),round(R[par]['dC'][i,j],2)))
            tot=sum(c[0]*0.5+c[1]+c[3] for c in comps)
            res.append((tot,q,mq,sq,comps))
res.sort(key=lambda r:r[0])
for r in res[:8]: print(round(r[0],2),fs[r[1]],r[2],r[3],r[4])
