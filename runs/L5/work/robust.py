import numpy as np,pickle
S=pickle.load(open('sides.pkl','rb')); fs=sorted(S); n=len(fs)
R=pickle.load(open('pair.pkl','rb'))
amp=R['amp'];M=len(amp);pid=np.arange(M)//4
L=R['L']
P=np.array([[s['prof'] for s in S[f]] for f in fs]).reshape(M,-1)
out={}
for par in (0,1):
    Pb=P[:,::-1] if par==0 else P
    diff=np.abs(P[:,None,:]+Pb[None,:,:])
    med=np.median(diff,2)
    q=np.sort(diff,2)[:,:,int(0.75*diff.shape[2])]
    out[par]=(med,q)
pickle.dump(out,open('robust.pkl','wb'))
G=np.minimum(0.5*R[0]['dL']+R[0]['dP'],0.5*R[1]['dL']+R[1]['dP'])
G[pid[:,None]==pid[None,:]]=1e9
ex=G.min(1)<1e-6
Rm=np.minimum(out[0][1]+0.3*R[0]['dL'],out[1][1]+0.3*R[1]['dL'])
Rm[pid[:,None]==pid[None,:]]=1e9
o=np.sort(Rm,1)
st=amp<0.3
sel=~ex&~st
print('nonexact: best',np.percentile(o[sel,0],[5,25,50,75,95]),'second',np.percentile(o[sel,1],[5,25,50,75]))
print('exact: second',np.percentile(o[ex,1],[5,25,50]))
