from PIL import Image
import numpy as np, os, pickle
d='/tmp/shredlab/L5/pieces'
fs=sorted(os.listdir(d))
data={}
for f in fs:
    a=np.array(Image.open(os.path.join(d,f)))
    m=a[...,3]>0
    ys,xs=np.nonzero(m)
    # corners: extremes of x+y, x-y
    s=xs+ys; t=xs-ys
    tl=(xs[s.argmin()],ys[s.argmin()]); br=(xs[s.argmax()],ys[s.argmax()])
    tr=(xs[t.argmax()],ys[t.argmax()]); bl=(xs[t.argmin()],ys[t.argmin()])
    data[f]=dict(shape=m.shape,tl=tl,tr=tr,br=br,bl=bl,fill=m.mean())
pickle.dump(data,open('corners.pkl','wb'))
for f in fs[:15]:
    D=data[f]; print(f,D['shape'],D['tl'],D['tr'],D['br'],D['bl'],round(D['fill'],2))
