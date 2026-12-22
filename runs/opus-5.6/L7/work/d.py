from load import *
import collections
def prof(a):
  # returns left,right boundary per row; top,bottom per column
  H,W=a.shape
  L=np.where(a.any(1),a.argmax(1),-1);R=np.where(a.any(1),W-1-a[:,::-1].argmax(1),-1)
  T=np.where(a.any(0),a.argmax(0),-1);B=np.where(a.any(0),H-1-a[::-1].argmax(0),-1)
  return L,R,T,B
S=[];res=[]
for p in P:
  a=p[...,3]>0;L,R,T,B=prof(a)
  out=[]
  for e in (L,R,T,B):
    i=np.where(e>=0)[0];i=i[3:-3];c=np.polyfit(i,e[i],1) if len(i)>3 else (0,0);res.append(np.abs(np.polyval(c,i)-e[i]).max() if len(i)>3 else 0);out.append(c[0]*20)
  S.append(out)
S=np.array(S);print('slope*20 std',S.std(0),np.percentile(np.abs(S),[50,90,95,99,100]))
print('corr L/R slopes',np.corrcoef(S[:,0],S[:,1])[0,1],np.corrcoef(S[:,2],S[:,3])[0,1], 'L/T',np.corrcoef(S[:,0],S[:,2])[0,1],np.corrcoef(S[:,0],S[:,3])[0,1])
print('resid',np.percentile(res,[50,75,90,99]))
d=[];pr=[]
for p in P:
  a=p[...,3]>0
  for e in prof(a):
    e=e[e>=0]; d.append(int(np.median(e[-4:])-np.median(e[:4])));pr.append(e)
print(sorted(collections.Counter(d).items()))
for e in pr[800:860]:print(''.join(str(x)if x<10 else chr(87+x) for x in e))
