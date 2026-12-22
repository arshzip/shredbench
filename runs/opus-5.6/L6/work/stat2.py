import numpy as np,pickle
d=np.load('prof.npz');gR,aR,gL,aL=[d[k] for k in ['gR','aR','gL','aL']];C=np.load('C.npy')
S,best,mar=pickle.load(open('ori.pkl','rb'))
N=937;K=56
lenR=(C[:,:,2,1]-C[:,:,1,1]).ravel();lenL=(C[:,:,3,1]-C[:,:,0,1]).ravel()
# A sides: only pieces in 8 orients; dedupe by requiring o<... use mirrored-pair dedupe: keep orientation where vertical flip index smaller
def nz(a): return np.nan_to_num(a)
AR=nz(aR);AL=nz(aL)
runs=lambda a:((np.diff((a>.35).astype(int),axis=1)==1).sum(1)+(a[:,0]>.35))
ra=runs(AR);rb=runs(AL)
ca=np.flatnonzero((ra>=2)&(AR.sum(1)>4));cb=np.flatnonzero((rb>=2)&(AL.sum(1)>4));print(len(ca),len(cb))
out=[]
for n in ca:
    if n%8>=4: continue
    for dy in range(-7,8):
        a=np.zeros(K);s=np.arange(K)+dy;ok=(s>=0)&(s<K);a[ok]=AR[n][s[ok]]
        va=np.zeros(K,bool);va[ok]=~np.isnan(gR[n][s[ok]])
        vb=~np.isnan(gL[cb]);v=va&vb
        A=np.where(v,a,0);B=np.where(v,AL[cb],0)
        cc=(A*B).sum(1)/np.sqrt((A**2).sum(1)*(B**2).sum(1)+1e-9)
        for j in np.flatnonzero((cc>.7)&(v.sum(1)>18)&(A.sum(1)>5)&(B.sum(1)>5)):
            b=cb[j]
            if b//8==n//8: continue
            g=(gL[b]-np.where(ok,gR[n][np.clip(s,0,K-1)],np.nan))[v[j]]
            t=np.arange(len(g));p=np.polyfit(t,g,1);rs=(g-np.polyval(p,t)).std()
            out.append((cc[j],n,b,dy,lenL[b]-lenR[n],p[0]*len(g),rs,g.std(),((A[j]>.35)[1:]&~(A[j]>.35)[:-1]).sum()))

o=np.array(out);np.save('o.npy',o)
for lo,hi in [(.7,.8),(.8,.87),(.87,.92),(.92,1.01)]:
    q=o[(o[:,0]>lo)&(o[:,0]<=hi)]
    for nm,k in [('tight',(abs(q[:,4])<1.6)&(abs(q[:,5])<1.6)&(q[:,6]<.6)),('loose',(abs(q[:,4])>4))]:
        print(lo,nm,k.sum(),np.histogram(q[k][:,3],np.arange(-7.5,8,1))[0])
