import numpy as np,time,sys
D=np.load('/tmp/shredlab/L7/out/desc.npz')
N=D['RV'].shape[0]
def flat(k): return D[k].reshape(N*8,-1)
H=D['HH'].reshape(-1)
S=3
def run(QV,QW,QX,CV,CW,CX,sign,K=12):
    # query right side (sign=+1) vs candidate left side; or query left vs candidate right (sign=-1)
    M=QV.shape[0]; LM=QV.shape[1]
    pad=lambda a: np.pad(a,((0,0),(S,S)))
    CVp,CWp,CXp=pad(CV),pad(CW),pad(CX)
    order=np.argsort(H,kind='stable'); Hs=H[order]
    bestI=np.zeros((M,K),np.int32); bestC=np.zeros((M,K),np.float32)
    ch=48
    for st in range(0,M,ch):
        qi=order[st:st+ch]; h0,h1=H[qi].min(),H[qi].max()
        lo=np.searchsorted(Hs,h0-S); hi=np.searchsorted(Hs,h1+S,side='right')
        ci=order[lo:hi]
        qv,qw,qx=QV[qi][:,None,:],QW[qi][:,None,:],QX[qi][:,None,:]
        best=np.full((len(qi),len(ci)),1e9,np.float32)
        for s in range(-S,S+1):
            # candidate row y-s aligned to query row y  (candidate top shifted down by s)
            sl=slice(S-s,S-s+LM)
            cv,cw,cx=CVp[ci][:,sl][None],CWp[ci][:,sl][None],CXp[ci][:,sl][None]
            w=qw*cw; n=w.sum(2)+1e-6
            col=(np.abs(qv-cv)*w).sum(2)/n
            d=(cx-qx)*w; md=d.sum(2)/n; sd=np.sqrt(np.maximum((d*d).sum(2)/n-md*md,0))
            un=qw.sum(2)+cw.sum(2)-2*n
            c=col+2*sd+1.0*un
            best=np.minimum(best,c)
        same=(qi[:,None]//8)==(ci[None,:]//8)
        best[same]=1e9
        k=min(K,best.shape[1])
        idx=np.argpartition(best,k-1,axis=1)[:,:k]
        cc=np.take_along_axis(best,idx,1); o=np.argsort(cc,1)
        bestI[qi,:k]=ci[np.take_along_axis(idx,o,1)]; bestC[qi,:k]=np.take_along_axis(cc,o,1)
    return bestI,bestC
t=time.time()
I1,C1=run(flat('RV'),flat('RW'),flat('RX'),flat('LV'),flat('LW'),flat('LX'),1)
print(time.time()-t,flush=True)
I2,C2=run(flat('LV'),flat('LW'),flat('LX'),flat('RV'),flat('RW'),flat('RX'),-1)
print(time.time()-t)
np.savez('/tmp/shredlab/L7/out/cost.npz',I1=I1,C1=C1,I2=I2,C2=C2)
