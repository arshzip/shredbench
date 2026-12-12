import numpy as np, pickle
R=pickle.load(open('pair.pkl','rb'))
amp=R['amp']; M=len(amp); n=M//4
fs=sorted(pickle.load(open('sides.pkl','rb')))
for par in (0,1):
    r=R[par]
    pid=np.arange(M)//4
    z=(r['dL']<1e-6)&(r['dP']<1e-6)&(pid[:,None]!=pid[None,:])
    z&=(amp[:,None]>=0.3)
    ii,jj=np.nonzero(z)
    print(par,len(ii))
    for i,j in list(zip(ii,jj))[:10]:
        print(fs[i//4],i%4,fs[j//4],j%4,R['L'][i],r['dC'][i,j])
