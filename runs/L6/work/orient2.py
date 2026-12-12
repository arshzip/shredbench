import pickle,numpy as np,json
from util import oimg,fs
from scipy import ndimage as ndi
cell,pos,log=pickle.load(open('asm.pkl','rb'))
R=pickle.load(open('f3.pkl','rb')); valid=R['valid']
TD=json.load(open('textdir.json'))
def codes1(b,mi):
    H,W=b.shape
    if H<4 or W<4: return np.zeros(512)
    c=np.zeros((H-2,W-2),int);k=0
    for dy in range(3):
        for dx in range(3):
            c+=b[dy:H-2+dy,dx:W-2+dx]<<k; k+=1
    ok=mi[1:-1,1:-1]&(c!=0)&(c!=511)
    return np.bincount(c[ok],minlength=512)
def codes(idx):
    a=np.array(oimg(idx)).astype(float); m=a[...,3]>0
    d=np.where(m,(a[...,:3].mean(2)<150).astype(float),0)
    mi=ndi.binary_erosion(m,iterations=2)
    out=[codes1(d.astype(int),mi)]
    for s in (2,3):
        H,W=d.shape; H2,W2=H//s,W//s
        ds=d[:H2*s,:W2*s].reshape(H2,s,W2,s).mean((1,3))
        ms=mi[:H2*s,:W2*s].reshape(H2,s,W2,s).all((1,3))
        out.append(codes1((ds>0.3).astype(int),ms))
    return np.concatenate(out)
_cc={}
def C(i):
    if i not in _cc: _cc[i]=codes(i)
    return _cc[i]
lab=[i for rc,i in cell.items() if -16<=rc[0]<=-10 and -5<=rc[1]<=0 and TD[fs[i//8]]['ink']>30]
textpieces=[p for p in range(937) if TD[fs[p]]['ink']>30]
def fit(items):
    H=np.ones(1536)
    for i in items: H+=C(i)
    lp=np.concatenate([np.log(H[k*512:(k+1)*512]/H[k*512:(k+1)*512].sum()) for k in range(3)])
    return lp
def score_all(lp):
    res={}
    for p in textpieces:
        sc={p*8+o:float(C(p*8+o)@lp) for o in range(8) if valid[p*8+o]}
        res[p]=sorted(sc.items(),key=lambda x:-x[1])
    return res
lp=fit(lab)
# leave-one-out check on labeled
ok=0
for i in lab:
    lp2=fit([j for j in lab if j!=i])
    p=i//8
    sc={p*8+o:float(C(p*8+o)@lp2) for o in range(8) if valid[p*8+o]}
    ok+= max(sc,key=sc.get)==i
print('loo',ok,len(lab))
res=score_all(lp)
for it in range(2):
    sel=[s[0][0] for s in res.values() if len(s)>1 and s[0][1]-s[1][1]>8]
    lp=fit(sel); res=score_all(lp)
pickle.dump(res,open('orient.pkl','wb'))
print(sum(1 for i in lab if res[i//8][0][0]==i), len(lab))
# LOO with final model excluding the piece
ok=0
for i in lab:
    sel2=[x for x in sel if x//8!=i//8]
    lp2=fit(sel2); p=i//8
    sc={p*8+o:float(C(p*8+o)@lp2) for o in range(8) if valid[p*8+o]}
    ok+= max(sc,key=sc.get)==i
print('loo-final',ok,len(lab))
