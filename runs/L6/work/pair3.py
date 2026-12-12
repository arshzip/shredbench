import numpy as np,pickle
R=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb'))
valid=R['valid']; n=len(valid); L=72
fid=np.arange(n)//8
def build(sa,sb,K=40):
    VA=R[sa+'v'].astype(float); VB=R[sb+'v'].astype(float)
    A1=R[sa+'1']; A6=R[sa+'6']; B1=R[sb+'1']; B6=R[sb+'6']
    res={}
    vidx=np.nonzero(valid)[0]
    for a in vidx:
        dv=VB[vidx]-VA[a]
        ok=(np.abs(dv)<=4).all(1)&(fid[vidx]!=fid[a])
        cand=vidx[ok]
        if len(cand)==0: res[a]=[];continue
        geom=((VB[cand]-VA[a])**2).sum(1)
        tots=[]
        for s in range(-2,3):
            if s>=0:
                a1=A1[a][s:]; a6=A6[a][s:]; b1=B1[cand][:,:L-s]; b6=B6[cand][:,:L-s]
            else:
                a1=A1[a][:L+s]; a6=A6[a][:L+s]; b1=B1[cand][:,-s:]; b6=B6[cand][:,-s:]
            c=np.nansum(np.abs(a1-b1),1)+0.5*np.nansum(np.abs(a6-b6),1)
            cnt=(~np.isnan(a1-b1)).sum(1)
            c=np.where(cnt<10,99,c)
            tots.append(c+0.5*s*s)
        T=np.stack(tots); si=np.argmin(T,0); cc=T[si,np.arange(len(cand))]
        tot=geom+cc
        order=np.argsort(tot)[:K]
        res[a]=[(int(cand[j]),float(tot[j]),float(geom[j]),float(cc[j]),int(si[j])-2) for j in order]
    return res
EW=build('E','W'); NS=build('S','N')
pickle.dump((EW,NS),open('/tmp/shredlab/L6/out/pairs3.pkl','wb'))
