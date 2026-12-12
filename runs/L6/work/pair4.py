import numpy as np,pickle
R=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
valid=R['valid']; n=len(valid); L=72
fid=np.arange(n)//8
PR={s:np.array([f[s][0] for f in F]) for s in 'EWNS'}
def build(sa,sb,K=40):
    VA=R[sa+'v'].astype(float); VB=R[sb+'v'].astype(float)
    A1=R[sa+'1']; A6=R[sa+'6']; B1=R[sb+'1']; B6=R[sb+'6']
    PA=PR[sa]; PB=PR[sb]
    res={}
    vidx=np.nonzero(valid)[0]
    for a in vidx:
        dv=VB[vidx]-VA[a]
        ok=(np.abs(dv)<=3).all(1)&(fid[vidx]!=fid[a])
        cand=vidx[ok]
        if len(cand)==0: res[a]=[];continue
        geom0=0.5*((VB[cand]-VA[a])**2).sum(1)
        tots=[];gs=[];cs=[]
        for s in range(-2,3):
            if s>=0:
                sl_a=slice(s,L); sl_b=slice(0,L-s)
            else:
                sl_a=slice(0,L+s); sl_b=slice(-s,L)
            a1=A1[a][sl_a]; a6=A6[a][sl_a]; b1=B1[cand][:,sl_b]; b6=B6[cand][:,sl_b]
            pa=PA[a][sl_a]; pb=PB[cand][:,sl_b]
            D=pa[None,:]-pb
            V=~np.isnan(D)
            cnt=V.sum(1)
            Dz=np.where(V,D,-999)
            # candidate offsets: use per-row median approx via sorting valid values
            Ds=np.sort(np.where(V,D,np.inf),1)
            mid=Ds[np.arange(len(cand)),np.maximum(cnt//2,0)]
            best=np.zeros(len(cand))
            for dd in (-1,0,1):
                best=np.maximum(best,(Dz==(mid+dd)[:,None]).sum(1))
            mism=cnt-best
            c=np.nansum(np.abs(a1-b1),1)+0.5*np.nansum(np.abs(a6-b6),1)
            g=geom0+3*mism+2*s*s
            t=np.where(cnt<10,999,g+c)
            tots.append(t);gs.append(g);cs.append(c)
        T=np.stack(tots); si=np.argmin(T,0); ii=np.arange(len(cand))
        tot=T[si,ii]; G=np.stack(gs)[si,ii]; Cc=np.stack(cs)[si,ii]
        order=np.argsort(tot)[:K]
        res[a]=[(int(cand[j]),float(tot[j]),float(G[j]),float(Cc[j]),int(si[j])-2) for j in order]
    return res
EW=build('E','W'); NS=build('S','N')
pickle.dump((EW,NS),open('/tmp/shredlab/L6/out/pairs4.pkl','wb'))
