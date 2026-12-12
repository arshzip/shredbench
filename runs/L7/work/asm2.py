import numpy as np,sys,pickle
sys.path.insert(0,'/tmp/shredlab/L7/out')
from dgroup import MAT,MUL,INV,idx
from pc2 import pair,N,fs
C=np.load('/tmp/shredlab/L7/out/cost2.npz')
I1,C1,I2,C2=C['I1'],C['C1'],C['I2'],C['C2']
V=idx(np.array([[1,0],[0,-1]])); Hm=idx(np.array([[-1,0],[0,1]])); R2=idx(np.array([[-1,0],[0,-1]]))
R1=idx(np.array([[0,1],[-1,0]]))
def canon(A,oA,B,oB):
    c=[(A,oA,B,oB),(A,MUL[V,oA],B,MUL[V,oB]),(B,MUL[Hm,oB],A,MUL[Hm,oA]),(B,MUL[R2,oB],A,MUL[R2,oA])]
    return min(c)
def ratio(I,Cc,q):
    top=I[q,0]//8
    for k in range(1,I.shape[1]):
        if I[q,k]//8!=top: return Cc[q,0]/(Cc[q,k]+1e-3)
    return 0.5
edges={}
M=N*8
for q in range(M):
    b=I1[q,0]; A,oA,B,oB=q//8,q%8,b//8,b%8
    bb = I2[b,0]==q
    r=ratio(I1,C1,q); r2=ratio(I2,C2,b)
    k=canon(A,oA,B,oB)
    sc=(0 if bb else 1, max(r,r2) if bb else r, C1[q,0])
    if k not in edges or sc<edges[k]: edges[k]=sc
for q in range(M):
    a=I2[q,0]; B,oB,A,oA=q//8,q%8,a//8,a%8
    bb = I1[a,0]==q
    r=ratio(I2,C2,q)
    k=canon(A,oA,B,oB)
    sc=(0 if bb else 1, r, C2[q,0])
    if k not in edges or sc<edges[k]: edges[k]=sc
E=sorted(edges.items(),key=lambda kv:(kv[1][0],kv[1][1]))
print(len(E), sum(1 for k,v in E if v[0]==0))
pickle.dump(E,open('/tmp/shredlab/L7/out/edges2.pkl','wb'))
