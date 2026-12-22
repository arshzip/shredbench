from feat import *
import pickle,collections
R=pickle.load(open('r2.pkl','rb'))
f=[];bad=[]
for i,r in R.items():
  k=min(r,key=lambda k:r[k][0][0]) if r else None
  if k is None: bad.append((i,'none'));continue
  f.append((k,r[k][0][0]))
  if r[k][0][0]>.75: bad.append((i,{a:b[0] for a,b in r.items()},round(float((INK[i]**2).sum()),1)))
for k in 'bgh':
  v=[x for a,x in f if a==k];print(k,len(v),np.percentile(v,[10,50,75,90,95]).round(2))
print(len(bad))
for b in bad:print(b)
