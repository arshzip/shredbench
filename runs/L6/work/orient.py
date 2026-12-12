import pickle,numpy as np,json
from util import oimg,fs
cell,pos,log=pickle.load(open('asm.pkl','rb'))
R=pickle.load(open('f3.pkl','rb')); valid=R['valid']
TD=json.load(open('textdir.json'))
def codes(idx):
    a=np.array(oimg(idx)).astype(float); m=a[...,3]>0
    b=((a[...,:3].mean(2)<150)&m).astype(int)
    # erode mask to avoid edges
    from scipy import ndimage as ndi
    mi=ndi.binary_erosion(m,iterations=2)
    H,W=b.shape
    c=np.zeros((H-2,W-2),int)
    k=0
    for dy in range(3):
        for dx in range(3):
            c+=b[dy:H-2+dy,dx:W-2+dx]<<k; k+=1
    ok=mi[1:-1,1:-1]&(c!=0)&(c!=511)
    return np.bincount(c[ok],minlength=512)
lab=[i for rc,i in cell.items() if -17<=rc[0]<=-9 and -6<=rc[1]<=3]
H=np.ones(512)
for i in lab: H+=codes(i)
textpieces=[p for p in range(937) if TD[fs[p]]['ink']>30]
def score_all(H):
    lp=np.log(H/H.sum())
    res={}
    for p in textpieces:
        os_=[p*8+o for o in range(8) if valid[p*8+o]]
        sc={o:float(codes(o)@lp) for o in os_}
        res[p]=sc
    return res
for it in range(3):
    res=score_all(H)
    H=np.ones(512)
    for p,sc in res.items():
        o=sorted(sc.items(),key=lambda x:-x[1])
        if len(o)>1 and o[0][1]-o[1][1]>5: H+=codes(o[0][0])
best={p:sorted(sc.items(),key=lambda x:-x[1]) for p,sc in res.items()}
pickle.dump(best,open('orient.pkl','wb'))
m=[s[0][1]-s[1][1] for s in best.values() if len(s)>1]
print(len(best),np.percentile(m,[10,25,50,75]).round(1))
# check labeled agreement
print(sum(1 for i in lab if i//8 in best and best[i//8][0][0]==i), len([i for i in lab if i//8 in best]))
