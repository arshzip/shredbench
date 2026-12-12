from PIL import Image;import numpy as np,os,pickle
fs=sorted(os.listdir('/tmp/shredlab/L7/pieces'))
P={}
for f in fs:
  a=np.array(Image.open('/tmp/shredlab/L7/pieces/'+f)).astype(np.float32)
  m=a[:,:,3]>127
  ys,xs=np.where(m)
  a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
  P[f]=a
pickle.dump(P,open('/tmp/shredlab/L7/out/P.pkl','wb'))
