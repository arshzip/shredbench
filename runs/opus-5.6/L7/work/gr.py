from rule import *
s=load('w10.pkl')
bx={};by={}
for (r,c),(j,q,X,Y,_) in s.cell.items():
  k=(r,c+1)
  if k in s.cell:
    v=s.cell[k];a=X+np.median(SP[j,q,1,:SN[j,q,1]]);b=v[2]+np.median(SP[v[0],v[1],0,:SN[v[0],v[1],0]]);bx.setdefault(c,[]).append((a+b)/2)
  k=(r+1,c)
  if k in s.cell:
    v=s.cell[k];a=Y+np.median(SP[j,q,3,:SN[j,q,3]]);b=v[3]+np.median(SP[v[0],v[1],2,:SN[v[0],v[1],2]]);by.setdefault(r,[]).append((a+b)/2)
for nme,B in(('x',bx),('y',by)):
  k=sorted(c for c in B if len(B[c])>=6);m=np.array([np.mean(B[c]) for c in k]);sd=np.array([np.std(B[c]) for c in k]);p=np.polyfit(k,m,1);print(nme,'pitch',p[0],'phase',p[1],'resid',(m-np.polyval(p,k)).round(1).tolist());print(k[0],k[-1],m.round(1).tolist(),'sd',sd.mean())
