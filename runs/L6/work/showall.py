import pickle,sys
from util import *
from posit import solve
from PIL import ImageDraw
cl=pickle.load(open(sys.argv[1],'rb'))
keys=sorted(cl,key=lambda c:-len(cl[c]))
a,b=[int(x) for x in sys.argv[3].split(':')]
ims=[]
for k in keys[a:b]:
    P=solve(cl[k]); im=render([(i,x,y) for i,(x,y) in P.items()])
    ImageDraw.Draw(im).text((2,2),'#%d n=%d'%(k,len(cl[k])),fill=(0,0,255)); ims.append(im)
# pack in rows of width 1400
Wmax=int(sys.argv[4]) if len(sys.argv)>4 else 1400
x=y=0;rowh=0;pl=[]
for im in ims:
    if x+im.width>Wmax: x=0;y+=rowh+8;rowh=0
    pl.append((im,x,y)); x+=im.width+8; rowh=max(rowh,im.height)
M=Image.new('RGB',(Wmax,y+rowh),(90,90,90))
for im,x,y in pl: M.paste(im,(x,y))
M.save(sys.argv[2]); print(M.size)
