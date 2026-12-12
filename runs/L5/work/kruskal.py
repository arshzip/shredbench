import numpy as np,pickle
R=pickle.load(open('pair.pkl','rb'))
fs=sorted(pickle.load(open('sides.pkl','rb'))); n=len(fs)
amp=R['amp'];M=len(amp);pid=np.arange(M)//4
DIRS=[(-1,0),(0,1),(1,0),(0,-1)]
def dirof(k,m,s): return ((k-s)%4) if m==0 else ((s-k)%4)
def sideat(d,m,s): return ((d+s)%4) if m==0 else ((s-d)%4)
G={par:0.5*R[par]['dL']+R[par]['dP'] for par in (0,1)}
Cc={par:R[par]['dC']+R[par]['dC2'] for par in (0,1)}
for par in (0,1):
    G[par][pid[:,None]==pid[None,:]]=1e9; G[par][amp<0.3,:]=1e9; G[par][:,amp<0.3]=1e9
def cost(par,i,j): return G[par][i,j]
# D4 ops on (cell,state)
def rot_cw(c,st):
    (r,cc)=c; m,s=st
    return (cc,-r),(m,(s-1)%4 if m==0 else (s+1)%4)
def mir(c,st):
    (r,cc)=c; m,s=st
    return (r,-cc),(1-m,s)
def apply(g,ops,c,st):
    for o in ops:
        c,st=(rot_cw if o=='r' else mir)(c,st)
    return c,st
OPS=[[],['r'],['r','r'],['r','r','r'],['m'],['m','r'],['m','r','r'],['m','r','r','r']]
def build(edges,gthr):
    clusters={p:{(0,0):(p,0,0)} for p in range(n)}
    where={p:(p,(0,0)) for p in range(n)}  # piece -> (clusterid, cell)
    for (c0,par,i,j) in edges:
        A=i//4;B=j//4;kA=i%4;kB=j%4
        X,cA=where[A];Y,cB=where[B]
        if X==Y: continue
        _,mA,sA=clusters[X][cA]; _,mB,sB=clusters[Y][cB]
        if (mA^mB)!=par and False: pass
        dA=dirof(kA,mA,sA)
        mB2=mA^par
        sB2=[s for s in range(4) if dirof(kB,mB2,s)==(dA+2)%4][0]
        op=None
        for ops in OPS:
            _,st=apply(None,ops,(0,0),(mB,sB))
            if st==(mB2,sB2): op=ops;break
        _,_=None,None
        cB2,_=apply(None,op,cB,(mB,sB))
        target=(cA[0]+DIRS[dA][0],cA[1]+DIRS[dA][1])
        sh=(target[0]-cB2[0],target[1]-cB2[1])
        newY={}
        for c,(p,m,s) in clusters[Y].items():
            c2,st2=apply(None,op,c,(m,s))
            newY[(c2[0]+sh[0],c2[1]+sh[1])]=(p,)+st2
        gx=clusters[X]
        if any(c in gx for c in newY): continue
        ok=True
        for c,(p,m,s) in newY.items():
            for d in range(4):
                nb=(c[0]+DIRS[d][0],c[1]+DIRS[d][1])
                if nb in gx:
                    q,mq,sq=gx[nb]
                    ii=4*p+sideat(d,m,s); jj=4*q+sideat((d+2)%4,mq,sq)
                    if G[m^mq][ii,jj]>gthr: ok=False;break
            if not ok: break
        if not ok: continue
        gx.update(newY); del clusters[Y]
        for c,(p,m,s) in newY.items(): where[p]=(X,c)
    return clusters
if __name__=='__main__':
    edges=[]
    for par in (0,1):
        ii,jj=np.nonzero(G[par]<1e-6)
        for i,j in zip(ii,jj):
            if i<j: edges.append((Cc[par][i,j],par,i,j))
    edges.sort()
    print(len(edges))
    cl=build(edges,1e-6)
    L=sorted(cl.values(),key=lambda g:-len(g))
    print([len(g) for g in L][:30])
    pickle.dump(L,open('kclusters.pkl','wb'))
