import numpy as np,pickle
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
ews={(a,b):s for a,l in EW.items() for b,t,g,c,s in l}
nss={(a,b):s for a,l in NS.items() for b,t,g,c,s in l}
Cn=lambda i,k: np.array(F[i]['C'][k],float)
def solve(cmap,GAP=3.0):
    cells=list(cmap); idx={rc:k for k,rc in enumerate(cells)}
    rows=[];rhs=[]
    for rc,a in cmap.items():
        for d,(dr,dc) in (('E',(0,1)),('S',(1,0))):
            q=(rc[0]+dr,rc[1]+dc)
            if q not in cmap: continue
            b=cmap[q]
            if d=='E': off=Cn(a,'TR')-Cn(a,'TL')+[GAP,ews.get((a,b),0)]
            else: off=Cn(a,'BL')-Cn(a,'TL')+[nss.get((a,b),0),GAP]
            rows.append((idx[q],idx[rc])); rhs.append(off)
    n=len(cells)
    A=np.zeros((len(rows)+1,n)); Bx=np.zeros((len(rows)+1,2))
    for k,(i,j) in enumerate(rows): A[k,i]=1;A[k,j]=-1;Bx[k]=rhs[k]
    A[-1,0]=1
    X=np.linalg.lstsq(A,Bx,rcond=None)[0]
    # piece top-left = TL corner pos - TL corner coords
    return {cmap[rc]:(X[k][0]-F[cmap[rc]]['C']['TL'][0], X[k][1]-F[cmap[rc]]['C']['TL'][1]) for rc,k in idx.items()}
