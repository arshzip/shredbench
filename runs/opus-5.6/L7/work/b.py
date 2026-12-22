from load import *
import collections
c=collections.Counter()
bb=[]
for p in P:
  a=p[...,3]>0;ys=np.where(a.any(1))[0];xs=np.where(a.any(0))[0]
  bb.append((ys[0],a.shape[0]-1-ys[-1],xs[0],a.shape[1]-1-xs[-1],ys[-1]-ys[0]+1,xs[-1]-xs[0]+1))
bb=np.array(bb)
for k in range(4):print(sorted(collections.Counter(bb[:,k].tolist()).items()))
print(sorted(collections.Counter(bb[:,4].tolist()).items()));print(sorted(collections.Counter(bb[:,5].tolist()).items()))
import scipy.ndimage as nd
print(collections.Counter(nd.label(p[...,3])[1] for p in P))
for i in range(4):
  print(names[i],P[i].shape)
  for r in P[i][...,3]: print(''.join('#' if v else '.' for v in r))
s=np.array([p[p[...,3]>0][:,:3].std(0).mean() for p in P])
b=np.where(s<11.5)[0];m=np.array([P[i][P[i][...,3]>0][:,:3].astype(float).mean(0) for i in b])
print(len(b)); h=np.histogram(m.mean(1),60);
for x,y in zip(*h[::-1]):print(round(x,1),y)
print(s[b][:20], np.corrcoef(m.T))
