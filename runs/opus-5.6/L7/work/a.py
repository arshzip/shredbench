from load import *
import collections
al=collections.Counter()
for p in P: al.update(np.unique(p[...,3]).tolist())
print(list(al.items())[:20])
A=np.array([(p[...,3]>0).sum() for p in P]);print(A.mean(),np.percentile(A,[0,5,50,95,100]),A.sum())
m=np.array([p[p[...,3]>0][:,:3].mean(0) for p in P]);s=np.array([p[p[...,3]>0][:,:3].std(0).mean() for p in P])
med=np.array([np.median(p[p[...,3]>0][:,:3],0) for p in P])
print(np.percentile(s,[5,25,50,75,95])); print(collections.Counter(tuple((x//4*4).astype(int)) for x in med).most_common(30))
o=np.argsort(s)
W=60
for k in range(2):
  im=np.full((24*40,W*40//1,3),(255,0,255),np.uint8)
im=Image.new('RGB',(W*40,40*40),(255,0,255))
for i in range(2400):
  q=Image.fromarray(P[i]);im.paste(q,((i%W)*40,(i//W)*40),q)
im.crop((0,0,1200,800)).resize((1800,1200),Image.LANCZOS).save('m1.png')
im.save('mall.png')
Image.fromarray(P[5]).resize((P[5].shape[1]*20,P[5].shape[0]*20),0).save('p5.png')
