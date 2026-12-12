import pickle,numpy as np
P=pickle.load(open('/tmp/shredlab/L7/out/P.pkl','rb'))
fs=sorted(P)
def orient(a,o):
    rot,flip=o
    b=np.rot90(a,k=rot//90)
    if flip: b=b[:,::-1]
    return np.ascontiguousarray(b)
ORS=[(r,f) for f in (False,True) for r in (0,90,180,270)]
LM=44
N=len(fs)
RV=np.zeros((N,8,LM),np.float32); RW=np.zeros((N,8,LM),np.float32); RX=np.zeros((N,8,LM),np.float32)
LV=np.zeros((N,8,LM),np.float32); LW=np.zeros((N,8,LM),np.float32); LX=np.zeros((N,8,LM),np.float32)
HH=np.zeros((N,8),int); WW=np.zeros((N,8),int)
for i,f in enumerate(fs):
    for j,o in enumerate(ORS):
        a=orient(P[f],o); m=a[:,:,3]>127; g=a[:,:,:3].mean(2)
        H,W=m.shape; HH[i,j]=H; WW[i,j]=W
        any_=m.any(1)
        xr=np.where(any_, W-1-np.argmax(m[:,::-1],1), -99)
        xl=np.where(any_, np.argmax(m,1), 999)
        vr=any_&(xr>=xr.max()-2)&(xr>=1)
        vl=any_&(xl<=xl.min()+2)&(xl<=W-2)
        ys=np.arange(H)
        for vv,xx,V,Wt,X,d in ((vr,xr,RV,RW,RX,-1),(vl,xl,LV,LW,LX,1)):
            y=ys[vv]; x=xx[vv]
            V[i,j,y]=(g[y,x]+g[y,x+d])/2
            Wt[i,j,y]=1
            X[i,j,y]=x if d==-1 else x-0
np.savez('/tmp/shredlab/L7/out/desc.npz',RV=RV,RW=RW,RX=RX,LV=LV,LW=LW,LX=LX,HH=HH,WW=WW,fs=np.array(fs))
# composition table: COMP[j] = index of orientation R90ccw o ORS[j]
t=np.arange(12).reshape(3,4)
comp=[]
for o in ORS:
    b=np.rot90(orient(t,o))
    for jj,o2 in enumerate(ORS):
        c=orient(t,o2)
        if c.shape==b.shape and (c==b).all(): comp.append(jj)
print(comp)
