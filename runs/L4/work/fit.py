from full import *
OR8=[(r,f) for r in (0,90,180,270) for f in (False,True)]
def dpair(a,b,axis):
    # a left/top of b ; returns (d, info)
    if axis==0:
        if a.shape[0]!=b.shape[0] or a.shape[1]==b.shape[1]: return None
        x,y=a[:,-1],b[:,0]; x2,y2=a[:,-2],b[:,1]
    else:
        if a.shape[1]!=b.shape[1]: return None
        x,y=a[-1,:],b[0,:]; x2,y2=a[-2,:],b[1,:]
    v=np.minimum(np.abs(x-y),np.minimum(np.abs(x2-y),np.abs(x-y2))).sum()*0.5+np.abs(x-y).sum()*0.5
    return v/(x.sum()+y.sum()+1.0), max(x.sum(),y.sum())
def best_orient(i,pos,L,K):
    # K: pos->ink array of placed
    x,y=pos; res=[]
    for o in OR8:
        k=ink(orient(load(fs[i]),*o)); tot=0;n=0;ok=True;infs=0
        for (dx,dy,ax,first) in ((-1,0,0,'n'),(1,0,0,'s'),(0,-1,1,'n'),(0,1,1,'s')):
            q=(x+dx,y+dy)
            if q not in K: continue
            r=dpair(K[q],k,ax) if first=='n' else dpair(k,K[q],ax)
            if r is None: ok=False;break
            tot+=r[0]*(r[1]>0.5); n+=1; infs+=r[1]
        if ok and n: res.append((tot,-infs,o))
    return sorted(res)
