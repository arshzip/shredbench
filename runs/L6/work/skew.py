import pickle,numpy as np,json
from util import oimg,fs
from scipy import ndimage as ndi
cell,pos,log=pickle.load(open('asm.pkl','rb'))
TD=json.load(open('textdir.json'))
def skew(idx):
    a=np.array(oimg(idx)).astype(float); m=a[...,3]>0
    mi=ndi.binary_erosion(m,iterations=1)
    d=(a[...,:3].mean(2)<160)&m
    lab,n=ndi.label(d)
    sx=sy=0;w=0
    for k in range(1,n+1):
        ys,xs=np.nonzero(lab==k)
        if len(ys)<6: continue
        # skip components touching mask border
        if not mi[ys,xs].all(): continue
        h=ys.max()-ys.min()+1; wd=xs.max()-xs.min()+1
        if h<4 or h>14: continue
        cx=xs.mean(); cy=ys.mean()
        sx+=(cx-(xs.min()+xs.max())/2)/wd; sy+=(cy-(ys.min()+ys.max())/2)/h; w+=1
    return sx,sy,w
U=[i for rc,i in cell.items() if -18<=rc[0]<=-8 and -9<=rc[1]<=-2 and TD[fs[i//8]]['ink']>30]
S=np.array([skew(i) for i in U])
print(S.round(2)[:40])
print('frac sx<0',(S[:,0]<0).mean(),'frac sy>0',(S[:,1]>0).mean(), S.sum(0))
