import numpy as np, pickle
R=pickle.load(open('pair.pkl','rb'))
amp=R['amp']; M=len(amp); n=M//4
def comb(par,wl=0.3,wp=1.0,wc=6.0):
    r=R[par]; return wl*r['dL']+wp*r['dP']+wc*(r['dC']+r['dC2'])/2
D=np.minimum(comb(0),comb(1))
pid=np.arange(M)//4
D[pid[:,None]==pid[None,:]]=1e9
D[amp<0.3,:]=1e9; D[:,amp<0.3]=1e9
o=np.sort(D,1)
ok=amp>=0.3
best=o[ok,0]; sec=o[ok,1]
print(np.percentile(best,[5,25,50,75,95]))
print('ratio',np.percentile(sec/best,[5,25,50,75,95]))
# mutual best buddies
am=D.argmin(1)
bb=[(i,am[i]) for i in range(M) if ok[i] and am[am[i]]==i and i<am[i]]
print('best buddies',len(bb),'of',ok.sum()/2)
