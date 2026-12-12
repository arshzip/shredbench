import numpy as np,sys,pickle
sys.path.insert(0,'/tmp/shredlab/L7/out')
from dgroup import MAT,MUL,INV,idx
C=np.load('/tmp/shredlab/L7/out/cost3.npz')
I1,C1,I2,C2=C['I1'],C['C1'],C['I2'],C['C2']
D=np.load('/tmp/shredlab/L7/out/desc3.npz');RV,RL,LV,LL=D['RV'],D['RL'],D['LV'],D['LL']
N=I1.shape[0]//8
V=idx(np.array([[1,0],[0,-1]])); Hm=idx(np.array([[-1,0],[0,1]])); R2=idx(np.array([[-1,0],[0,-1]]))
def canon(A,oA,B,oB):
    return min([(A,oA,B,oB),(A,MUL[V,oA],B,MUL[V,oB]),(B,MUL[Hm,oB],A,MUL[Hm,oA]),(B,MUL[R2,oB],A,MUL[R2,oA])])
def second(I,Cc,q):
    top=I[q,0]//8
    for k in range(1,I.shape[1]):
        if I[q,k]//8!=top: return Cc[q,k]
    return Cc[q,0]*3
def info(v,l): return (v[:l]<170).sum()
edges={}
for q in range(N*8):
    b=I1[q,0]; A,oA,B,oB=q//8,q%8,b//8,b%8
    inf=min(info(RV[A,oA],RL[A,oA]),info(LV[B,oB],LL[B,oB]))
    r=C1[q,0]/(min(second(I1,C1,q),second(I2,C2,b))+1e-3)
    bb=I2[b,0]==q
    k=canon(A,oA,B,oB)
    sc=(r,C1[q,0],inf,bb)
    if k not in edges or sc<edges[k]: edges[k]=sc
E=sorted(edges.items(),key=lambda kv:kv[1][0])
pickle.dump(E,open('/tmp/shredlab/L7/out/edges3.pkl','wb'))
r=np.array([v[0] for k,v in E]);inf=np.array([v[2] for k,v in E])
print(len(E),np.percentile(r,[5,25,50]),(inf>=2).sum(),np.percentile(r[inf>=2],[5,25,50,75]))
