import pickle,sys
from util import *
from PIL import ImageDraw
cell,pos,log=pickle.load(open('/tmp/shredlab/L6/out/asm.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
pl=[(i,pos[i][0]-F[i]['C']['TL'][0],pos[i][1]-F[i]['C']['TL'][1]) for i in cell.values()]
M=render(pl,bg=(255,0,255))
sc=float(sys.argv[2]) if len(sys.argv)>2 else 1
if sc!=1: M=M.resize((int(M.width*sc),int(M.height*sc)))
M.save(sys.argv[1]); print(M.size)
