import numpy as np,pickle
exec(open('t2.py').read().split("print(len(ex)")[0])
S,best,mar=pickle.load(open('ori.pkl','rb'))
aR=np.fromfile('aR.bin',np.float32).reshape(-1,56);aL=np.fromfile('aL.bin',np.float32).reshape(-1,56)
# rel orientation check: global transform G applied to both: orient(p, compose)
def comp(o,G): # apply orientation o then G to array -> index; o:(k,f): rot k then flip f
    k,f=o%4,o//4;K,F=G%4,G//4
    # flip then rot K = rot(-K) then flip
    return ((k+(K if not f else -K))%4)+4*(f^F)
import itertools
a=np.arange(12).reshape(3,4)
for o in range(8):
    for G in range(8): assert np.array_equal(orient(orient(a,o),G),orient(a,comp(o,G)))
ok=[];
for n,b,dy in ex:
    p,o=divmod(n,8);q,u=divmod(b,8)
    r=np.arange(1,lL[b]);s=r+dy;k=(s>=0)&(s<=lR[n]);A=np.clip(aR[n][s[k]],0,1);B=np.clip(aL[b][r[k]],0,1)
    pad=np.pad(A,1);D=np.minimum(np.abs(B-A),np.minimum(np.abs(B-pad[2:]),np.abs(B-pad[:-2])))
    if p in best and q in best:
        Gs=[G for G in range(8) if comp(o,G)==best[p]];con=comp(u,Gs[0])==best[q]
        ok.append((min(mar[p],mar[q]),con))
    if A.sum()+B.sum()>2: print(round(A.sum(),1),round(B.sum(),1),'raw',round(np.abs(A-B).sum(),1),'tol',round(D.sum(),1),'max',round(D.max(),2))
ok.sort();print([(round(float(m),3),c) for m,c in ok])
