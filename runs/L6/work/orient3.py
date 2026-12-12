import pickle,numpy as np,json,sys
from util import oimg,fs
from scipy import ndimage as ndi
cell,pos,log=pickle.load(open('asm.pkl','rb'))
R=pickle.load(open('f3.pkl','rb')); valid=R['valid']
TD=json.load(open('textdir.json'))
Rot=np.array([[0,1],[-1,0]]); Mir=np.array([[-1,0],[0,1]])
MO=[(Mir if o>=4 else np.eye(2,dtype=int))@np.linalg.matrix_power(Rot,o%4) for o in range(8)]
def m2o(M): return [o for o in range(8) if (MO[o]==M).all()][0]
def tf_idx(idx,t): return (idx//8)*8+m2o(MO[t]@MO[idx%8])
def codes1(b,mi,K=3):
    H,W=b.shape
    if H<K+1 or W<K+1: return np.zeros(2**(K*K))
    c=np.zeros((H-K+1,W-K+1),int);k=0
    for dy in range(K):
        for dx in range(K):
            c+=b[dy:H-K+1+dy,dx:W-K+1+dx]<<k; k+=1
    ok=mi[:H-K+1,:W-K+1]&mi[K-1:,K-1:]&(c!=0)&(c!=2**(K*K)-1)
    return np.bincount(c[ok],minlength=2**(K*K))
def codes(idx):
    a=np.array(oimg(idx)).astype(float); m=a[...,3]>0
    g=a[...,:3].mean(2)
    mi=ndi.binary_erosion(m,iterations=2)
    out=[]
    for th in (170,):
        d=np.where(m,(g<th),0).astype(int)
        out.append(codes1(d,mi,3))
        for s in (2,):
            H,W=d.shape; H2,W2=H//s,W//s
            ds=d[:H2*s,:W2*s].reshape(H2,s,W2,s).mean((1,3))
            ms=mi[:H2*s,:W2*s].reshape(H2,s,W2,s).all((1,3))
            out.append(codes1((ds>0.25).astype(int),ms,3))
    return np.concatenate(out)
_cc={}
def C(i):
    if i not in _cc: _cc[i]=codes(i)
    return _cc[i]
def inked(i): return TD[fs[i//8]]['ink']>30
U=[i for rc,i in cell.items() if -18<=rc[0]<=-7 and -9<=rc[1]<=1 and inked(i)]
V=[tf_idx(i,6) for rc,i in cell.items() if -1<=rc[0]<=6 and -30<=rc[1]<=-19 and inked(i)]
print(len(U),len(V))
NB=len(C(U[0]))
def fit(items):
    H=np.ones(NB)
    for i in items: H+=C(i)
    lp=[];k=0
    for blk in (512,512):
        h=H[k:k+blk]; lp.append(np.log(h/h.sum())); k+=blk
    return np.concatenate(lp)
def predict(lp,i):
    p=i//8
    sc={p*8+o:float(C(p*8+o)@lp) for o in range(8) if valid[p*8+o]}
    s=sorted(sc.items(),key=lambda x:-x[1]); return s
for tr,te,nm in [(U,V,'U->V'),(V,U,'V->U')]:
    lp=fit(tr); ok=0; ms=[]
    for i in te:
        s=predict(lp,i); ok+= s[0][0]==i; ms.append(s[0][1]-s[1][1])
    print(nm,ok,len(te))
V0=[i for rc,i in cell.items() if -1<=rc[0]<=6 and -30<=rc[1]<=-19 and inked(i)]
lpU=fit(U)
for t in (0,2,4,6):
    Vt=[tf_idx(i,t) for i in V0]
    ok=sum(predict(lpU,i)[0][0]==i for i in Vt)
    print('t',t,ok,len(Vt))
# LOO within U
ok=0
for i in U:
    lp=fit([j for j in U if j!=i]); ok+=predict(lp,i)[0][0]==i
print('LOO U',ok,len(U))
