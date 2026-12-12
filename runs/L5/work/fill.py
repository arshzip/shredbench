import numpy as np,pickle
import kruskal as K
R=K.R; fs=K.fs; n=K.n
L=pickle.load(open('kcl_1000000000.0.pkl','rb'))
g=dict(L[0])
rs=[c[0] for c in g];cs=[c[1] for c in g]
print(min(rs),max(rs),min(cs),max(cs))
holes=[(r,c) for r in range(min(rs),max(rs)+1) for c in range(min(cs),max(cs)+1) if (r,c) not in g]
print('holes',holes)
used=set(v[0] for v in g.values())
Gr={par:0.5*R[par]['dL']+R[par]['dP'] for par in (0,1)}
for h in holes:
    res=[]
    for q in range(n):
        if q in used: continue
        for mq in (0,1):
            for sq in range(4):
                tot=0;comps=[]
                for d in range(4):
                    nb=(h[0]+K.DIRS[d][0],h[1]+K.DIRS[d][1])
                    if nb not in g: continue
                    p,m,s=g[nb]; i=4*q+K.sideat(d,mq,sq); j=4*p+K.sideat((d+2)%4,m,s)
                    c=Gr[m^mq][i,j]; tot+=c; comps.append(round(float(c),2))
                res.append((tot,q,mq,sq,comps))
    res.sort(key=lambda r:r[0])
    print(h,[(round(r[0],2),fs[r[1]],r[2],r[3],r[4]) for r in res[:3]])
