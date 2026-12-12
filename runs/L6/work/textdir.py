from PIL import Image;import os,numpy as np,json
D='/tmp/shredlab/L6/pieces/'
fs=sorted(os.listdir(D))
out={}
for f in fs:
  a=np.array(Image.open(D+f)).astype(float); m=a[...,3]>0
  d=np.where(m,np.clip(235-a[...,:3].mean(2),0,None),0)
  # crop inner region
  ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min()+3,ys.max()-3,xs.min()+3,xs.max()-3
  d=d[y0:y1,x0:x1]
  ink=(d>80).sum()
  rp=d.sum(1); cp=d.sum(0)
  # fraction of empty rows vs empty cols
  er=(rp< 0.02*rp.max()+1).mean() if ink else 0; ec=(cp<0.02*cp.max()+1).mean() if ink else 0
  out[f]=dict(ink=int(ink),er=float(er),ec=float(ec),vr=float(rp.std()),vc=float(cp.std()))
json.dump(out,open('/tmp/shredlab/L6/out/textdir.json','w'))
v=[(o['ink'],o['er']-o['ec']) for o in out.values() if o['ink']>30]
print(len(v)); import collections
print(np.histogram([x[1] for x in v],bins=10))
