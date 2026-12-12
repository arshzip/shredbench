from PIL import Image;import os,numpy as np,json
D='/tmp/shredlab/L6/pieces/'
fs=sorted(os.listdir(D))
res={}
bad=0
for f in fs:
  a=np.array(Image.open(D+f)); m=a[...,3]>0
  ys,xs=np.nonzero(m); P=np.stack([xs,ys],1).astype(float)
  C=[]
  for sx,sy in [(-1,-1),(1,-1),(1,1),(-1,1)]:  # TL,TR,BR,BL
    s=sx*P[:,0]+sy*P[:,1]; i=np.argmax(s); C.append(P[i].tolist())
  # polygon fill test
  from PIL import ImageDraw
  im=Image.new('L',(m.shape[1],m.shape[0]),0)
  ImageDraw.Draw(im).polygon([tuple(c) for c in C],fill=1)
  pm=np.array(im)>0
  err=(pm!=m).sum()/m.sum()
  res[f]=dict(C=C,err=float(err),w=m.shape[1],h=m.shape[0],area=int(m.sum()))
  if err>0.05: bad+=1
json.dump(res,open('/tmp/shredlab/L6/out/geom.json','w'))
e=np.array([r['err'] for r in res.values()])
print(bad,np.percentile(e,[50,90,99,100]))
