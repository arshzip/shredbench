from feat import *
print(np.unique(np.concatenate([p[...,3].ravel() for p in P]),return_counts=True))
area=np.array([(p[...,3]>0).sum() for p in P]);print(area.sum(), np.percentile(area,[0,1,10,50,90,99,100]))
R=[]
for p in P:
    m=p[...,3]>0; g=p[...,:3].astype(float); 
    lum=g.mean(2); med=np.median(lum[m]); 
    ink=(lum<med-20)
    import scipy.ndimage as nd
    ok=m&~nd.binary_dilation(ink,iterations=2)&nd.binary_erosion(m)
    if ok.sum()<100: ok=m&~ink
    yy,xx=np.nonzero(ok); A=np.c_[np.ones(len(yy)),xx-p.shape[1]/2,yy-p.shape[0]/2]
    c,res,_,_=np.linalg.lstsq(A,g[ok],rcond=None)
    sd=(g[ok]-A@c).std(0)
    R.append(np.r_[c[0],np.hypot(c[1].mean(),c[2].mean()),sd,ink.sum()/m.sum(),np.corrcoef((g[ok]-A@c).T)[0,1]])
R=np.array(R);np.save('R.npy',R)
np.set_printoptions(suppress=True,precision=3)
print(np.percentile(R,[0,5,25,50,75,95,100],axis=0))
print((R[:,7]<0.002).mean())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(2,3,figsize=(16,9));ax=ax.ravel()
ax[0].scatter(R[:,0],R[:,2],s=3);ax[1].scatter(R[:,0],R[:,0]-R[:,2],s=3);ax[2].hist(R[:,0],100);ax[3].scatter(R[:,0]-R[:,2],R[:,0]-R[:,1],s=3);ax[4].scatter(R[:,0],R[:,3],s=3);ax[5].scatter(R[:,0],R[:,4],s=3)
plt.savefig('a.png')
