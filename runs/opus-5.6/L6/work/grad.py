from sides import *
import pickle,json
import scipy.ndimage as nd
S,best,mar=pickle.load(open('ori.pkl','rb'));LEV=np.load('LEV.npy')
def slope(p):
    m=p[...,3]>0;g=p[...,:3].astype(float);lu=g.mean(2);med=np.median(lu[m])
    ok=m&~nd.binary_dilation(lu<med-20,iterations=2)
    yy,xx=np.nonzero(ok);A=np.c_[np.ones(len(yy)),xx-xx.mean(),yy-yy.mean()]
    c=np.linalg.lstsq(A,g[ok],rcond=None)[0];cov=np.linalg.inv(A.T@A)*(6**2/3)
    return c.mean(1)[1:],np.sqrt(np.diag(cov))[1:]
c=json.load(open('cand.json'))[:240]
G=[];E=[];
for i in c:
    a,e=slope(orient(P[i],best[i]));G.append(a);E.append(e)
G=np.array(G);E=np.array(E);l=LEV[c]
for lo,hi in [(243,245),(245,247),(247,249),(249,251),(251,253),(253,256)]:
    k=(l>=lo)&(l<hi);w=1/E[k]**2;print(lo,k.sum(),(G[k]*w).sum(0)/w.sum(0),1/np.sqrt(w.sum(0)))
