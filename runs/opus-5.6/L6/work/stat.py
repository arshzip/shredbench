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
ca=np.flatnonzero((ra>=3)&(AR.sum(1)>4));cb=np.flatnonzero((rb>=3)&(AL.sum(1)>4));print(len(ca),len(cb))
out=[]
for n in ca:
    if n%8>=4: continue
    for dy in range(-7,8):
        a=np.zeros(K);s=np.arange(K)+dy;ok=(s>=0)&(s<K);a[ok]=AR[n][s[ok]]
        va=np.zeros(K,bool);va[ok]=~np.isnan(gR[n][s[ok]])
        vb=~np.isnan(gL[cb]);v=va&vb
        A=np.where(v,a,0);B=np.where(v,AL[cb],0)
        cc=(A*B).sum(1)/np.sqrt((A**2).sum(1)*(B**2).sum(1)+1e-9)
        for j in np.flatnonzero((cc>.93)&(v.sum(1)>18)&(A.sum(1)>5)&(B.sum(1)>5)):
            b=cb[j]
            if b//8==n//8: continue
            g=(gL[b]-np.where(ok,gR[n][np.clip(s,0,K-1)],np.nan))[v[j]]
            t=np.arange(len(g));p=np.polyfit(t,g,1);rs=(g-np.polyval(p,t)).std()
            out.append((cc[j],n,b,dy,lenL[b]-lenR[n],p[0]*len(g),rs,g.std(),((A[j]>.35)[1:]&~(A[j]>.35)[:-1]).sum()))
out.sort(key=lambda r:-r[0]);np.set_printoptions(suppress=True)
print(len(out))
for r in out[:60]: print([round(float(x),2) for x in r])
print('----')
o=np.array(out);r4=o[(o[:,8]>=4)]
for thr in [.985,.97,.95,.93]:
    q=r4[r4[:,0]>thr];print(thr,len(q));print(' dl',np.histogram(q[:,4],np.arange(-12.5,13,1))[0]);print(' sl',np.histogram(q[:,5],np.arange(-8.5,9,1))[0]);print(' dy',np.histogram(q[:,3],np.arange(-7.5,8,1))[0])
    k=(abs(q[:,4])<2.6)&(abs(q[:,5])<2.1);print(' joint',k.sum(),'dy',np.histogram(q[k][:,3],np.arange(-7.5,8,1))[0]);print(q[k][:12].round(2))
