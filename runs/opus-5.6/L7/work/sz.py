from feat import *
import cv2
from PIL import ImageFont,ImageDraw,features
print(features.check('raqm'))
F='/tmp/shredlab/L7/out/lib/matplotlib/mpl-data/fonts/ttf/DejaVuSerif.ttf'
import string
txt="the and ing her ere ent tha nth was eth for dth hat she ion int his sth ers ver ter wit all oft ith ear est our out are over one two keep work ship back give from this most very after thing people because every which would there their water light make take well also even could first other time some them then than when what where who now how its may only any see new way day did get come made part long little place name year old great man good much before right think same still around ought being those both never under last ask went men read need land here must big high such follow act why ask form off play spell air away animal house point page letter mother answer found study learn should world".split()
rng=np.random.RandomState(0)
cand=[i for i in range(N) if (INK[i]>.5).sum()>=45 and (INK[i]>.8).sum()<110]
sub=rng.choice(cand,50,replace=False)
import sys
tot={}
for s in (20,21,22,23,24,25,26,28):
  f=ImageFont.truetype(F,s);rows=[' '.join(txt[k::6]) for k in range(6)]
  im=Image.new('L',(2000,6*60),255);d=ImageDraw.Draw(im)
  for k,r in enumerate(rows): d.text((20,10+k*60),r,font=f,fill=30)
  T=1-np.array(im).astype(np.float32)/255
  c=[]
  for i in sub:
    b=9e9
    for o in range(8):
      I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
      r=cv2.matchTemplate(T,I,cv2.TM_SQDIFF,mask=A);b=min(b,r.min()/(I**2).sum())
    c.append(b)
  tot[s]=c;print(s,np.mean(c),np.median(c),flush=True)
