import numpy as np,pickle
from multiprocessing import Pool
d=np.load('prof.npz');gR,aR,gL,aL=[d[k] for k in ['gR','aR','gL','aL']];C=np.load('C.npy');N=937;K=56
lenR=np.rint((C[:,:,2,1]-C[:,:,1,1]).ravel());lenL=np.rint((C[:,:,3,1]-C[:,:,0,1]).ravel())
def f(n):
    c=np.flatnonzero((abs(lenL-lenR[n])<=4)&(np.arange(N*8)//8!=n//8))
    out=[]
    for dy in range(-3,4):
        s=np.arange(K)+dy;ok=(s>=0)&(s<K);aa=np.full(K,np.nan);aa[ok]=gR[n][s[ok]]
        # trim 2 rows at each end of A
        aa[(s<2)|(s>lenR[n]-2)]=np.nan
        G=gL[c].copy();r=np.arange(K)[None];G[(r<2)|(r>lenL[c][:,None]-2)]=np.nan
        g=G-aa;v=~np.isnan(g);g0=np.where(v,g,0);nn=v.sum(1)
        md=np.nanmedian(np.where(v,g,np.nan),1);mm=((np.abs(g-md[:,None])>.6)&v).sum(1)
        for j in np.flatnonzero(mm<=6): out.append((mm[j],nn[j],dy,c[j],lenL[c[j]]-lenR[n],md[j]))
    p=gR[n][2:int(lenR[n])-1];return n,int((np.diff(p)!=0).sum()),out
if __name__=='__main__':
    with Pool(2) as p: res=p.map(f,range(N*8),chunksize=30)
    pickle.dump(res,open('ex.pkl','wb'))
    for st in range(0,9):
        rr=[r for r in res if r[1]==st and r[0]%8<4]
        if not rr: continue
        for mx in (0,1,2):
            print(st,len(rr),mx,'cands',np.mean([sum(o[0]<=mx for o in r[2]) for r in rr]),'dy hist',np.histogram([o[2] for r in rr for o in r[2] if o[0]<=mx],np.arange(-3.5,4))[0])
