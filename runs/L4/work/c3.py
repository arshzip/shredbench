from common import *
OJ=json.load(open('orient.json')); O=OJ['orient']; eight=set(OJ['eight'])
OR8=[(r,f) for r in (0,90,180,270) for f in (False,True)]
V=[]
for f in O:
    if f in eight: V+=[(f,o) for o in OR8]
    else: V.append((f,tuple(O[f])))
IM=[ink(orient(load(f),*o)) for f,o in V]
def E(k):  # right, left, top, bottom 2-px edges (outer, inner)
    return (k[:,-1],k[:,-2]),(k[:,0],k[:,1]),(k[0,:],k[1,:]),(k[-1,:],k[-2,:])
EE=[E(k) for k in IM]
from base import baselines
BL=[baselines(k) for k in IM]
SZ=[(k.shape[1],k.shape[0]) for k in IM]
def dist(ea,eb,S=0):
    a,a2=ea; b,b2=eb
    best=9;bs=0
    for s in range(-S,S+1):
        if s>=0: x,x2,y,y2=a[s:],a2[s:],b,b2
        else: x,x2,y,y2=a,a2,b[-s:],b2[-s:]
        n=min(len(x),len(y)); x,x2,y,y2=x[:n],x2[:n],y[:n],y2[:n]
        # prediction both ways
        v=np.minimum(np.abs(x-y),np.minimum(np.abs(x2-y),np.abs(x-y2))).sum()*0.5+np.abs(x-y).sum()*0.5
        v=v/(x.sum()+y.sum()+1.0)
        if v<best: best,bs=v,s
    return best,bs
if __name__=='__main__':
    n=len(V)
    DLR=np.full((n,n),9.);DTB=np.full((n,n),9.);SLR=np.zeros((n,n),int);STB=np.zeros((n,n),int)
    for i in range(n):
        for j in range(n):
            if V[i][0]==V[j][0]: continue
            DLR[i,j],SLR[i,j]=dist(EE[i][0],EE[j][1])
            if SZ[i][1]!=SZ[j][1] or SZ[i][0]==SZ[j][0]: DLR[i,j]=9
            if BL[i] and BL[j] and not any(abs(a-b)<=1 for a in BL[i] for b in BL[j]): DLR[i,j]+=0.5
            DTB[i,j],STB[i,j]=dist(EE[i][3],EE[j][2])
            if SZ[i][0]!=SZ[j][0]: DTB[i,j]=9
    info=np.array([[e[0].sum() for e in ee] for ee in EE])
    np.savez('compat3.npz',DLR=DLR,SLR=SLR,DTB=DTB,STB=STB,info=info)
    json.dump({'V':V},open('V3.json','w'))
