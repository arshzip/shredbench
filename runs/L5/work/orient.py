import numpy as np,pickle
from PIL import Image
F=pickle.load(open('feat.pkl','rb')); fs=sorted(F)
res={}
for f in fs:
    a=F[f]['img'].astype(float); m=a[...,3]>0
    g=a[...,:3].mean(2); ink=np.clip((235-g)/200,0,1)*m
    # exclude gray rule pixels (150,150,160)? keep dark only for text
    dark=np.clip((140-g)/100,0,1)*m
    tot=dark.sum()
    rv=dark.sum(1)/np.maximum(m.sum(1),1); cv=dark.sum(0)/np.maximum(m.sum(0),1)
    # direction: lines horizontal => rows profile has strong variation & columns smoother
    def roughness(p):
        p=p[3:-3]
        return np.var(p)
    vr,vc=roughness(rv),roughness(cv)
    def updown(p):
        p=np.convolve(p,np.ones(2)/2,'same')
        if p.max()<0.05: return 0.0
        thr=0.45*p.max(); core=p>thr
        sc=0;y=0;n=len(p)
        while y<n:
            if core[y]:
                a0=y
                while y<n and core[y]: y+=1
                b0=y; h=max(b0-a0,4)
                if a0-1<0 or b0>=n: continue
                ab=p[max(0,a0-int(h*0.7)):a0].sum(); be=p[b0:min(n,b0+int(h*0.7))].sum()
                sc+=np.log((ab+0.05)/(be+0.05))
            else: y+=1
        return sc
    res[f]=dict(tot=tot,vr=vr,vc=vc,ud_r=updown(rv),ud_c=updown(cv))
pickle.dump(res,open('orient.pkl','wb'))
t=np.array([res[f]['tot'] for f in fs]); print((t>30).sum())
for f in fs[:48]:
    r=res[f]; print(fs.index(f),f,round(r['tot']),round(r['vr']/(r['vc']+1e-6),2),round(r['ud_r'],2),round(r['ud_c'],2))
