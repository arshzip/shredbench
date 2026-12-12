import numpy as np,pickle
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
n=len(F); L=72
fid=np.array([i//8 for i in range(n)])
def build(sideA,cA0,cA1,sideB,cB0,cB1,axis):
    # axis: index into corner coords for along-edge coordinate (1 for vertical edges, 0 horizontal)
    PA=np.array([f[sideA][0] for f in F]); XA=np.array([f[sideA][1] for f in F])
    PB=np.array([f[sideB][0] for f in F]); XB=np.array([f[sideB][1] for f in F])
    lenA=np.array([f['C'][cA1][axis]-f['C'][cA0][axis] for f in F])
    lenB=np.array([f['C'][cB1][axis]-f['C'][cB0][axis] for f in F])
    o=1-axis
    tiltA=np.array([f['C'][cA1][o]-f['C'][cA0][o] for f in F])
    tiltB=np.array([f['C'][cB1][o]-f['C'][cB0][o] for f in F])
    res={}
    for a in range(n):
        cand=np.nonzero((np.abs(lenB-lenA[a])<=5)&(np.abs(tiltB-tiltA[a])<=4)&(fid!=fid[a]))[0]
        if len(cand)==0: res[a]=[];continue
        best=[]
        for s in range(-2,3):
            # compare PA[a][k] with PB[b][k-s]
            if s>=0:
                pa=PA[a][s:]; xa=XA[a][s:]; pb=PB[cand][:,:L-s]; xb=XB[cand][:,:L-s]
            else:
                pa=PA[a][:L+s]; xa=XA[a][:L+s]; pb=PB[cand][:,-s:]; xb=XB[cand][:,-s:]
            e=pa[None,:]-pb
            valid=~np.isnan(e)
            cnt=valid.sum(1)
            med=np.nanmedian(np.where(valid,e,np.nan),1) if True else None
            r=np.nanmean(np.abs(e-med[:,None]),1)
            c=np.nanmean(np.abs(xa[None,:]-xb),1)
            # dark content measure for informativeness
            dk=np.nanmean(np.maximum(255-xa[None,:],255-xb)>60,1)
            best.append((r,c,cnt,med,np.full(len(cand),s),dk))
        R=np.stack([b[0] for b in best]); Cc=np.stack([b[1] for b in best]); N_=np.stack([b[2] for b in best])
        M=np.stack([b[3] for b in best]); Dk=np.stack([b[5] for b in best])
        R=np.where(N_<15,99,R); 
        tot=R*4+Cc/4
        tot=np.nan_to_num(tot,nan=99)
        si=np.argmin(tot,0)
        ii=np.arange(len(cand))
        sc=tot[si,ii]
        order=np.argsort(sc)[:30]
        res[a]=[(int(cand[j]),float(sc[j]),float(R[si[j],j]),float(Cc[si[j],j]),int(si[j])-2,float(M[si[j],j]),float(Dk[si[j],j])) for j in order]
    return res
import sys
EW=build('E','TR','BR','W','TL','BL',1)
pickle.dump(EW,open('/tmp/shredlab/L6/out/EW.pkl','wb'))
NS=build('S','BL','BR','N','TL','TR',0)
pickle.dump(NS,open('/tmp/shredlab/L6/out/NS.pkl','wb'))
