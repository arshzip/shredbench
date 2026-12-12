import numpy as np,pickle
R=pickle.load(open('/tmp/shredlab/L6/out/f3.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
L=72
PR={s:np.array([f[s][0] for f in F]) for s in 'EWNS'}
_c={}
def _pc(sa,sb,a,b):
    key=(sa,a,b)
    if key in _c: return _c[key]
    VA=R[sa+'v'][a].astype(float); VB=R[sb+'v'][b].astype(float)
    geom0=0.5*((VB-VA)**2).sum()
    best=1e9
    for s in range(-2,3):
        sl_a=slice(s,L) if s>=0 else slice(0,L+s); sl_b=slice(0,L-s) if s>=0 else slice(-s,L)
        pa=PR[sa][a][sl_a]; pb=PR[sb][b][sl_b]
        D=pa-pb; V=~np.isnan(D); cnt=V.sum()
        if cnt<10: continue
        d=D[V]; mid=np.sort(d)[cnt//2]
        bm=max((d==mid+dd).sum() for dd in (-1,0,1))
        mism=cnt-bm
        a1=R[sa+'1'][a][sl_a]; b1=R[sb+'1'][b][sl_b]; a6=R[sa+'6'][a][sl_a]; b6=R[sb+'6'][b][sl_b]
        c=np.nansum(np.abs(a1-b1))+0.5*np.nansum(np.abs(a6-b6))
        t=geom0+3*mism+2*s*s+c
        best=min(best,t)
    _c[key]=best
    return best
def pc_ew(a,b): return _pc('E','W',a,b)
def pc_ns(a,b): return _pc('S','N',a,b)
def seam(ca,m):
    tot=0;n=0;costs=[]
    for rc,i in m.items():
        for (dr,dc),d in (((0,1),'R'),((0,-1),'L'),((1,0),'D'),((-1,0),'U')):
            q=(rc[0]+dr,rc[1]+dc)
            if q not in ca: continue
            j=ca[q]
            v={'R':lambda:pc_ew(i,j),'L':lambda:pc_ew(j,i),'D':lambda:pc_ns(i,j),'U':lambda:pc_ns(j,i)}[d]()
            costs.append(v)
    return costs
