import numpy as np,time
D=np.load('/tmp/shredlab/L7/out/desc3.npz')
N=D['RV'].shape[0]; M=N*8; LM=40
f=lambda k: D[k].reshape(M,-1) if D[k].ndim==3 else D[k].reshape(M)
RV,RX,RL,RS=f('RV'),f('RX'),f('RL'),f('RS')
LV,LX,LL,LS=f('LV'),f('LX'),f('LL'),f('LS')
def run(QV,QX,QL,QS,CV,CX,CL,CS,K=10,part=0):
    order=np.argsort(CL,kind='stable');Ls=CL[order]
    BI=np.zeros((M,K),np.int32);BC=np.full((M,K),1e9,np.float32);BD=np.zeros((M,K),np.int8)
    qord=np.argsort(QL,kind='stable')
    ch=64
    for st in range(part*ch,M,2*ch):
        qi=qord[st:st+ch]
        lo=np.searchsorted(Ls,QL[qi].min()-2);hi=np.searchsorted(Ls,QL[qi].max()+2,side='right')
        ci=order[lo:hi]
        best=np.full((len(qi),len(ci)),1e9,np.float32);bd=np.zeros((len(qi),len(ci)),np.int8)
        ql=QL[qi][:,None];cl=CL[ci][None]
        for dl in (-1,0,1):
            cv=np.roll(CV[ci],dl,1)[None];cx=np.roll(CX[ci],dl,1)[None]
            ys=np.arange(LM)[None,None]
            w=((ys<ql[...,None])&(ys>=dl)&(ys-dl<cl[...,None])&(ys>=0)).astype(np.float32)
            n=w.sum(2)+1e-6
            col=(np.abs(QV[qi][:,None]-cv)*w).sum(2)/n
            d=(cx-QX[qi][:,None])*w;md=d.sum(2)/n;sd=np.sqrt(np.maximum((d*d).sum(2)/n-md*md,0))
            # endpoints mismatch: top offset dl, bottom offset
            un=np.abs(dl)+np.abs(ql-(cl+dl))
            c=col+2*sd+1.5*un+1.0*np.abs(QS[qi][:,None]-CS[ci][None])
            better=c<best;best=np.where(better,c,best);bd=np.where(better,dl,bd)
        best[(qi[:,None]//8)==(ci[None]//8)]=1e9
        k=min(K,len(ci))
        idx=np.argpartition(best,k-1,1)[:,:k];cc=np.take_along_axis(best,idx,1);o=np.argsort(cc,1)
        idx=np.take_along_axis(idx,o,1)
        BI[qi,:k]=ci[idx];BC[qi,:k]=np.take_along_axis(cc,o,1);BD[qi,:k]=np.take_along_axis(bd,idx,1)
    return BI,BC,BD
import sys
part=int(sys.argv[1])
if part<2: I,Cc,Dd=run(RV,RX,RL,RS,LV,LX,LL,LS,part=part%2)
else: I,Cc,Dd=run(LV,LX,LL,LS,RV,RX,RL,RS,part=part%2)
np.savez('/tmp/shredlab/L7/out/cost3_%d.npz'%part,I=I,C=Cc,D=Dd)
