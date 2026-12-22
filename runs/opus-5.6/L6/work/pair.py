import numpy as np, time
from multiprocessing import Pool
N=937;d=np.load('prof.npz');gR,aR,gL,aL=[d[k] for k in ['gR','aR','gL','aL']]
C=np.load('C.npy');LEV=np.load('LEV.npy');K=56
lenR=(C[:,:,2,1]-C[:,:,1,1]).ravel();lenL=(C[:,:,3,1]-C[:,:,0,1]).ravel()
levf=np.repeat(LEV,8)
def f(n):
    # A orientation o in all 8
    c=np.flatnonzero((abs(lenL-lenR[n])<=3.1)&(abs(levf-levf[n])<1.3)&(np.arange(N*8)//8!=n//8))
    best=np.full(len(c),1e9);out=np.zeros((len(c),5))
    a=gR[n];ia=aR[n]
    for dy in range(-2,3):
        # B row j aligned with A row j+dy
        aa=np.full(K,np.nan);ii=np.full(K,np.nan)
        s=np.arange(K)+dy;ok=(s>=0)&(s<K);aa[ok]=a[s[ok]];ii[ok]=ia[s[ok]]
        g=gL[c]-aa;v=~np.isnan(g);v[:,:1]=False
        nn=v.sum(1);g0=np.where(v,g,0);m=g0.sum(1)/nn
        # trim corner ends: ignore 1 row at each end by using robust capped residual
        r=np.where(v,np.abs(g-m[:,None]),0);r=np.minimum(r,3);sd=np.sqrt((r**2).sum(1)/nn)
        ib=aL[c];df=np.where(v,np.abs(ib-ii),0)
        # tolerance shift: min over +-1
        iu=np.r_[ii[1:],np.nan];idn=np.r_[np.nan,ii[:-1]]
        df=np.where(v,np.fmin(np.fmin(df,np.abs(ib-iu)+.05),np.abs(ib-idn)+.05),0)
        ink=df.sum(1)
        cost=(sd/.45)**2*4+ink*2.0+abs(dy)*.7
        t=cost<best;best[t]=cost[t];out[t]=np.c_[sd,ink,np.full(len(c),dy),m,np.zeros(len(c))][t]
    dl=lenL[c]-lenR[n];dL=levf[c]-levf[n]
    tot=best+(dl/1.0)**2*.7+(dL/.3)**2*.5
    k=np.argsort(tot)[:60]
    return n,c[k],tot[k],out[k],dl[k],dL[k],float(np.nansum(ia))
if __name__=='__main__':
    t=time.time()
    with Pool(2) as p: res=p.map(f,range(N*8),chunksize=50)
    import pickle;pickle.dump(res,open('pair.pkl','wb'));print(time.time()-t)
    np.set_printoptions(suppress=True,precision=2,linewidth=200)
    b=np.array([r[2][0] for r in res]);b2=np.array([r[2][1] for r in res]);ink=np.array([r[6] for r in res])
    print(np.percentile(b,[5,25,50,75,95]));print(np.percentile(b2-b,[5,25,50,75,95]))
    s=[r for r in res if r[6]>5]
    s.sort(key=lambda r:r[2][0]-r[2][1])
    for r in s[:25]: print(r[0]//8,r[0]%8,r[1][0]//8,r[1][0]%8,r[2][:3],r[3][0],r[4][0],r[5][0],r[6])
