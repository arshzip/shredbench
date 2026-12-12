import numpy as np
ORS=[(r,f) for f in (False,True) for r in (0,90,180,270)]
R=np.array([[0,1],[-1,0]]); Mi=np.array([[-1,0],[0,1]])
MAT=[]
for r,f in ORS:
    G=np.linalg.matrix_power(R,r//90)
    if f: G=Mi@G
    MAT.append(G)
MAT=np.array(MAT)
def idx(G):
    for i,m in enumerate(MAT):
        if (m==G).all(): return i
    raise Exception
MUL=np.array([[idx(MAT[a]@MAT[b]) for b in range(8)] for a in range(8)])
INV=np.array([idx(np.round(np.linalg.inv(MAT[a])).astype(int)) for a in range(8)])
COMP=MUL[idx(R)]  # R o G
