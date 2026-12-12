import pickle,sys
from util import *
from PIL import ImageDraw
cell,pos,log=pickle.load(open(sys.argv[3] if len(sys.argv)>3 else '/tmp/shredlab/L6/out/asm.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
pl=[(i,pos[i][0]-F[i]['C']['TL'][0],pos[i][1]-F[i]['C']['TL'][1]) for i in cell.values()]
x0=min(p[1] for p in pl); y0=min(p[2] for p in pl)
M=render(pl,bg=(255,0,255))
sc=float(sys.argv[2]); M=M.resize((int(M.width*sc),int(M.height*sc)))
d=ImageDraw.Draw(M)
for rc,i in cell.items():
    x=(pos[i][0]-x0)*sc+2; y=(pos[i][1]-y0)*sc+2
    d.text((x,y),'%d,%d'%rc,fill=(0,0,255))
M.save(sys.argv[1])
