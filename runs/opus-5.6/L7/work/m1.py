import numpy as np
from feat import INK,AL,orient,N
import sys
f=np.load('feat.npz');Y0,LN,VV,MM,BB=[f[k] for k in('Y0','LN','VV','MM','BB')]
Q=12
def q(x): return np.clip((x*Q).round().astype(int),0,Q)
def table(g):
  T=np.ones((Q+1,Q+1))*.5
  for I,A in zip(INK,AL):
    for t in(0,1):
      i=I.T if t else I;a=A.T if t else A
      x=q(i[:,:-g]);y=q(i[:,g:]);m=a[:,:-g]&a[:,g:]
      np.add.at(T,(x[m],y[m]),1);np.add.at(T,(y[m],x[m]),1)
  T/=T.sum();return np.log(T/(T.sum(1,keepdims=True)*T.sum(0,keepdims=True)))
if __name__=='__main__':
  L=table(3)
  F=q(VV[:,:,0]);F1=F.reshape(-1,F.shape[-1]);M1=MM.reshape(-1,MM.shape[-1])
  # onehot
  inkrows=((F1>=3)&M1).sum(1)
  import scipy.sparse as sp
  K=36
  OH=np.zeros((F1.shape[0],K+8,Q+1),np.float32)
  for k in range(K): OH[np.arange(len(F1)),k+4,F1[:,k]]=M1[:,k]
  G=OH@L.astype(np.float32) # match score table lookups
  sel=np.nonzero(inkrows>=2)[0]
  left=sel[(sel%8)<4] # piece orient for right edge, restrict to unflipped
  print(len(left),len(sel))
  res=[]
  for s in range(-3,4):
    A=np.roll(G[left],s,1).reshape(len(left),-1);B=OH[sel].reshape(len(sel),-1)
    res.append(A@B.T)
  R=np.stack(res);S=R.max(0);sh=R.argmax(0)-3
  S[(left[:,None]//8)==(sel[None]//8)]=-99
  dl=np.abs(LN.reshape(-1)[left][:,None]-LN.reshape(-1)[sel][None]);S[dl>4]=-99
  np.savez('m1.npz',S=S,sh=sh,left=left,sel=sel)
  o=np.argsort(-S,1);best=np.take_along_axis(S,o[:,:3],1)
  print(np.percentile(best[:,0],[5,25,50,75,95]),np.percentile(best[:,0]-best[:,1],[5,25,50,75,95]))
  # view top
  from PIL import Image
  r=np.argsort(-(best[:,0]-best[:,1]))[:120]
  im=Image.new('L',(12*170,10*130),128)
  for n,i in enumerate(r):
    j=o[i,0];pi,oi=divmod(left[i],8);pj,oj=divmod(sel[j],8);oj^=4
    a=orient(INK[pi],oi);am=orient(AL[pi],oi);b=orient(INK[pj],oj);bm=orient(AL[pj],oj)
    c=np.full((44,75),.4)
    ya=6;Ra=int(np.median(BB[pi,oi][MM[pi,oi]]));xa=35-Ra
    # row yA0+k of A matches row yB0+k+s? roll(G,s): A idx k -> k+s equals B idx => B k = A k + s
    yb=ya+Y0[pi,oi]-Y0[pj,oj^4]-sh[i,j]
    Lb=bm.shape[1]-1-int(np.median(BB[pj,oj^4][MM[pj,oj^4]]));xb=38-Lb
    def put(I,A,y,x):
      for yy,xx in zip(*np.nonzero(A)):
        if 0<=yy+y<44 and 0<=xx+x<75:c[yy+y,xx+x]=1-I[yy,xx]
    put(a,am,ya,xa);put(b,bm,yb,xb)
    im.paste(Image.fromarray((c.clip(0,1)*255).astype(np.uint8)).resize((165,97),Image.LANCZOS),((n%12)*170,(n//12)*130))
  im.save('m1v.png')
