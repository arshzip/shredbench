from hyp2 import *
s=load('w9.pkl')
for k,(j,q,X,Y,_) in sorted(s.cell.items()):
  if j in LINES:
    I=orient(INK[j],q);A=orient(AL[j],q);r=(I*A).sum(1)/np.maximum(A.sum(1),1);t=r.argmax();print(k,j,X,Y+t,r[t-2:t+4].round(2),'cols',[ (X+c) for c in np.nonzero(A[t])[0][[0,-1]]],(I[t][A[t]]).round(1)[:3])
g=load('g3.pkl')
for k,(j,q,X,Y,_) in sorted(g.cell.items()):
  if j in LINES:
    I=orient(INK[j],q);A=orient(AL[j],q);r=(I*A).sum(1)/np.maximum(A.sum(1),1);t=r.argmax();print(k,j,X+398,Y+t-582,r[t-2:t+4].round(2))
# partial rule pieces
for i in range(N):
  if i in LINES or HASINK[i]: continue
  I=INK[i];n=(I>.3).sum()
  if n>=2: 
    ys,xs=np.nonzero(I>.3);print('small',i,n,(int(np.ptp(ys))+1,int(np.ptp(xs))+1),end=' ')
