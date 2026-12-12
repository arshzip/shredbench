import pickle,numpy as np
P=pickle.load(open('/tmp/shredlab/L7/out/P.pkl','rb'))
fs=sorted(P)
ORS=[(r,f) for f in (False,True) for r in (0,90,180,270)]
def orient(a,o):
    rot,flip=o
    b=np.rot90(a,k=rot//90)
    if flip: b=b[:,::-1]
    return np.ascontiguousarray(b)
LM=40
N=len(fs)
BG=[]
for f in fs:
    a=P[f];m=a[:,:,3]>127;g=a[:,:,:3].mean(2)[m];BG.append(np.percentile(g,75))
BG=np.array(BG)
np.save('/tmp/shredlab/L7/out/bg.npy',BG)
# right side descriptor: rows from TR.y..BR.y
RV=np.zeros((N,8,LM),np.float32);RX=np.zeros((N,8,LM),np.float32);RL=np.zeros((N,8),int);RT=np.zeros((N,8),int);RS=np.zeros((N,8),np.float32)
LV=np.zeros((N,8,LM),np.float32);LX=np.zeros((N,8,LM),np.float32);LL=np.zeros((N,8),int);LT=np.zeros((N,8),int);LS=np.zeros((N,8),np.float32)
for i,f in enumerate(fs):
    for j,o in enumerate(ORS):
        a=orient(P[f],o); m=a[:,:,3]>127; g=a[:,:,:3].mean(2); g=g*(245.0/BG[i])
        H,W=m.shape
        ys,xs=np.where(m)
        tr=np.argmax(xs-ys); br=np.argmax(xs+ys); tl=np.argmin(xs+ys); bl=np.argmin(xs-ys)
        any_=m.any(1)
        xr=np.where(any_, W-1-np.argmax(m[:,::-1],1), 0)
        xl=np.where(any_, np.argmax(m,1), 0)
        for (t,b,xx,V,X,L,T,Sl,d) in ((ys[tr],ys[br],xr,RV,RX,RL,RT,RS,-1),(ys[tl],ys[bl],xl,LV,LX,LL,LT,LS,1)):
            yy=np.arange(t,b+1); x=xx[yy]
            n=min(len(yy),LM)
            V[i,j,:n]=np.minimum(np.minimum(g[yy,x],g[yy,np.clip(x+d,0,W-1)]),g[yy,np.clip(x+2*d,0,W-1)])[:n]
            X[i,j,:n]=x[:n]; L[i,j]=len(yy); T[i,j]=t
            Sl[i,j]=x[-3:].mean()-x[:3].mean()
np.savez('/tmp/shredlab/L7/out/desc3.npz',RV=RV,RX=RX,RL=RL,RT=RT,RS=RS,LV=LV,LX=LX,LL=LL,LT=LT,LS=LS,fs=np.array(fs))
print(np.percentile(RL,[1,10,50,90,99]),np.percentile(RS,[1,10,50,90,99]))
