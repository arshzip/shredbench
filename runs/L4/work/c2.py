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
def dist(ea,eb,S=1):
    a,a2=ea; b,b2=eb
    best=9;bs=0
    for s in range(-S,S+1):
        if s>=0: x,x2,y,y2=a[s:],a2[s:],b,b2
        else: x,x2,y,y2=a,a2,b[-s:],b2[-s:]
        n=min(len(x),len(y)); x,x2,y,y2=x[:n],x2[:n],y[:n],y2[:n]
        # prediction both ways
        pa=x+0.5*(x-x2); pb=y+0.5*(y-y2)
        v=(np.abs(pa-y).sum()+np.abs(pb-x).sum())/2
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
            DTB[i,j],STB[i,j]=dist(EE[i][3],EE[j][2])
    info=np.array([[e[0].sum() for e in ee] for ee in EE])
    np.savez('compat2.npz',DLR=DLR,SLR=SLR,DTB=DTB,STB=STB,info=info)
    json.dump({'V':V},open('V2.json','w'))
