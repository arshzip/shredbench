from PIL import Image, ImageOps
import os,numpy as np,pickle
D='/tmp/shredlab/L6/pieces/'
fs=sorted(os.listdir(D))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
def orient(im,rot,flip):
    o=im.rotate(rot,expand=True) if rot else im
    if flip: o=ImageOps.mirror(o)
    return o
from scipy import ndimage as ndi
G=[]
for f in fs:
    im=Image.open(D+f).convert('RGBA')
    for o in range(8):
        a=np.array(orient(im,(o%4)*90,o>=4)).astype(float)
        m=a[...,3]>0; g=a[...,:3].mean(2)
        dist=ndi.distance_transform_edt(m)
        H,W=m.shape
        idx=len(G); C=F[idx]['C']
        cx=(C['TL'][0]+C['TR'][0]+C['BR'][0]+C['BL'][0])/4; cy=(C['TL'][1]+C['TR'][1]+C['BR'][1]+C['BL'][1])/4
        yy,xx=np.mgrid[:H,:W]
        strip=(dist>=3)&(dist<=9)&(g>200)
        out={}
        # side assignment by relative position to center, using direction
        dx=xx-cx; dy=yy-cy
        sides={'E':(dx>np.abs(dy)),'W':(-dx>np.abs(dy)),'S':(dy>np.abs(dx)),'N':(-dy>np.abs(dx))}
        for s,msk in sides.items():
            q=strip&msk
            out[s]=a[q][:,:3].mean(0) if q.sum()>20 else np.array([np.nan]*3)
        inner=(dist>=3)&(g>200)
        out['all']=a[inner][:,:3].mean(0)
        G.append(out)
pickle.dump(G,open('/tmp/shredlab/L6/out/strips.pkl','wb'))
