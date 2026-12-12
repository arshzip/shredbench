import pickle,sys
from util import *
from posit import solve
from PIL import ImageDraw
cl,lk=pickle.load(open(sys.argv[1],'rb'))
k=int(sys.argv[3]); cm=cl[k]
P=solve(cm)
im=render([(i,x,y) for i,(x,y) in P.items()],bg=(255,255,255))
x0=min(P[i][0] for i in cm.values()); y0=min(P[i][1] for i in cm.values())
from util import oimg
sc=float(sys.argv[4]); im=im.resize((int(im.width*sc),int(im.height*sc)))
d=ImageDraw.Draw(im)
for rc,i in cm.items():
    w,h=oimg(i).size
    d.text(((P[i][0]-x0+w/2-12)*sc,(P[i][1]-y0+h/2-6)*sc),'%d,%d'%rc,fill=(255,0,0))
if len(sys.argv)>5:
    a,b,c,e=[int(v) for v in sys.argv[5].split(',')]; im=im.crop((a,b,c,e))
im.save(sys.argv[2]); print(im.size)
