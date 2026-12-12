import numpy as np, pickle
S=pickle.load(open('sides.pkl','rb'))
fs=sorted(S); n=len(fs)
L=np.array([[s['L'] for s in S[f]] for f in fs]).reshape(-1)
P=np.array([[s['prof'] for s in S[f]] for f in fs]).reshape(n*4,-1)
C=np.array([[s['strip'][0] for s in S[f]] for f in fs]).reshape(n*4,-1)
C2=np.array([[s['strip'][1] for s in S[f]] for f in fs]).reshape(n*4,-1)
amp=np.abs(P).max(1)
M=n*4
res={}
for par in (0,1):  # 0: opposite traversal (same handedness), 1: same traversal (one mirrored)
    Pb=P[:,::-1] if par==0 else P
    Cb=C[:,::-1] if par==0 else C
    Cb2=C2[:,::-1] if par==0 else C2
    dL=np.abs(L[:,None]-L[None,:])
    dP=np.sqrt(((P[:,None,:]+Pb[None,:,:])**2).mean(2))
    dC=np.abs(C[:,None,:]-Cb[None,:,:]).mean(2)
    dC2=np.abs(C2[:,None,:]-Cb2[None,:,:]).mean(2)
    res[par]=dict(dL=dL,dP=dP,dC=dC,dC2=dC2)
res['amp']=amp; res['L']=L
pickle.dump(res,open('pair.pkl','wb'))
