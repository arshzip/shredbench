from common import *
OJ=json.load(open('orient.json')); B=OJ['orient']
fixed={f:1 for f in B if f not in OJ['eight']}
OR8=[(r,f) for r in (0,90,180,270) for f in (False,True)]
blank=[f for f in fs if f not in B]
uncertain=[f for f in B if f not in fixed]
# also treat all uncertain as 8-way
V=[]  # (file, orient)
for f in B:
    if f in fixed: V.append((f,tuple(B[f])))
    else:
        for o in OR8: V.append((f,o))
K={}
def edges(k,n=3):
    from scipy.ndimage import uniform_filter1d as u
    r= k[:,-n:].mean(1), k[:,:n].mean(1), k[:n,:].mean(0), k[-n:,:].mean(0)
    return tuple(u(x,3) for x in r)
    return k[:,-n:].mean(1), k[:,:n].mean(1), k[:n,:].mean(0), k[-n:,:].mean(0)
E=[]
for f,o in V:
    k=ink(orient(load(f),*o)); E.append(edges(k))
def dist(a,b,S=2):
    best=9;bs=0
    for s in range(-S,S+1):
        if s>=0: x=a[s:];y=b[:len(b)]
        else: x=a;y=b[-s:]
        n=min(len(x),len(y)); 
        v=np.abs(x[:n]-y[:n]).sum()/(x[:n].sum()+y[:n].sum()+0.5)
        if v<best: best=v;bs=s
    return best,bs
n=len(V)
DLR=np.zeros((n,n));SLR=np.zeros((n,n),int);DTB=np.zeros((n,n));STB=np.zeros((n,n),int)
IL=np.array([max(e[0].sum(),0) for e in E])
for i in range(n):
    for j in range(n):
        if V[i][0]==V[j][0]: DLR[i,j]=DTB[i,j]=9; continue
        DLR[i,j],SLR[i,j]=dist(E[i][0],E[j][1])
        DTB[i,j],STB[i,j]=dist(E[i][3],E[j][2])
np.savez('compat.npz',DLR=DLR,SLR=SLR,DTB=DTB,STB=STB)
json.dump({'V':V,'blank':blank},open('V.json','w'))
info=np.array([[e[0].sum(),e[1].sum(),e[2].sum(),e[3].sum()] for e in E])
np.save('info.npy',info)
print(n)
