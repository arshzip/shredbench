import numpy as np,sys,pickle
sys.path.insert(0,'/tmp/shredlab/L7/out')
from dgroup import MAT,MUL,INV,idx
C=np.load('/tmp/shredlab/L7/out/cost2.npz')
I1,C1,I2,C2=C['I1'],C['C1'],C['I2'],C['C2']
N=I1.shape[0]//8
V=idx(np.array([[1,0],[0,-1]])); Hm=idx(np.array([[-1,0],[0,1]])); R2=idx(np.array([[-1,0],[0,-1]]))
def canon(A,oA,B,oB):
    return min([(A,oA,B,oB),(A,MUL[V,oA],B,MUL[V,oB]),(B,MUL[Hm,oB],A,MUL[Hm,oA]),(B,MUL[R2,oB],A,MUL[R2,oA])])
def second(I,Cc,q):
    top=I[q,0]//8
    for k in range(1,I.shape[1]):
        if I[q,k]//8!=top: return Cc[q,k]
    return Cc[q,0]*2
edges={}
for q in range(N*8):
    b=I1[q,0]; A,oA,B,oB=q//8,q%8,b//8,b%8
    c=C1[q,0]; s2=min(second(I1,C1,q),second(I2,C2,b))
    bb=I2[b,0]==q
    k=canon(A,oA,B,oB)
    sc=(c/(s2+1e-3), c, bb)
    if k not in edges or sc<edges[k]: edges[k]=sc
E=sorted(edges.items(),key=lambda kv:(not kv[1][2], kv[1][0]))
MAXRAT=float(sys.argv[1]) if len(sys.argv)>1 else 0.9
MAXC=float(sys.argv[2]) if len(sys.argv)>2 else 8
cl={p:p for p in range(N)}; mem={p:{p:((0,0),0)} for p in range(N)}; occ={p:{(0,0):p} for p in range(N)}
nm=0
for (A,oA,B,oB),(r,c,bb) in E:
    if r>MAXRAT or c>MAXC: continue
    c1,c2=cl[A],cl[B]
    if c1==c2: continue
    cA,g1A=mem[c1][A]; T=MUL[g1A,INV[oA]]
    gB1=MUL[T,oB]; cB1=np.array(cA)+MAT[T]@np.array([1,0])
    cB2,g2B=mem[c2][B]; U=MUL[gB1,INV[g2B]]
    new={};ok=True
    for q,(cc,g) in mem[c2].items():
        nc=tuple(int(v) for v in cB1+MAT[U]@(np.array(cc)-np.array(cB2)))
        if nc in occ[c1]: ok=False;break
        new[q]=(nc,MUL[U,g])
    if not ok: continue
    cells=list(occ[c1].keys())+[v[0] for v in new.values()]
    xs={x for x,y in cells}; ys={y for x,y in cells}
    if len(xs)>1 and len(ys)>1: continue
    for q,v in new.items(): mem[c1][q]=v; occ[c1][v[0]]=q; cl[q]=c1
    del mem[c2],occ[c2]; nm+=1
# normalise each chain to horizontal, left->right with x from 0
out={}
for c,m in mem.items():
    cells=[v[0] for v in m.values()]
    if len({y for x,y in cells})>1:  # vertical: rotate frame so it is horizontal
        G=idx(np.array([[0,-1],[1,0]]))
        m={q:(tuple(int(v) for v in MAT[G]@np.array(cc)),MUL[G,g]) for q,(cc,g) in m.items()}
    x0=min(cc[0] for cc,g in m.values()); y0=m[next(iter(m))][0][1]
    out[c]={q:((cc[0]-x0,0),g) for q,(cc,g) in m.items()}
pickle.dump(out,open('/tmp/shredlab/L7/out/chains.pkl','wb'))
L=sorted([len(m) for m in out.values()],reverse=True)
print('merges',nm,'chains',len(out),L[:40],sum(1 for l in L if l==1))
