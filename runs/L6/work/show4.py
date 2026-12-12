import pickle,sys
import numpy as np
from util import *
from posit import solve
from PIL import ImageDraw
Rot=np.array([[0,1],[-1,0]]); Mir=np.array([[-1,0],[0,1]])
MO=[(Mir if o>=4 else np.eye(2,dtype=int))@np.linalg.matrix_power(Rot,o%4) for o in range(8)]
def m2o(M): return [o for o in range(8) if (MO[o]==M).all()][0]
def tf_idx(idx,t): return (idx//8)*8+m2o(MO[t]@MO[idx%8])
def tf_cell(rc,t):
    v=MO[t]@np.array([rc[1],rc[0]]); return (int(v[1]),int(v[0]))
def tf_map(cm,t): return {tf_cell(rc,t):tf_idx(i,t) for rc,i in cm.items()}
if __name__=='__main__':
    cl=pickle.load(open(sys.argv[1],'rb'))
    rows=[]
    for k in [int(x) for x in sys.argv[3].split(',')]:
        ims=[]
        for t in (0,2,4,6):
            P=solve(tf_map(cl[k],t)); im=render([(i,x,y) for i,(x,y) in P.items()],bg=(255,255,255))
            ImageDraw.Draw(im).text((1,1),'%d t%d'%(k,t),fill=(255,0,0)); ims.append(im)
        rows.append(ims)
    sc=float(sys.argv[4])
    W=max(sum(i.width+10 for i in r) for r in rows); H=sum(max(i.height for i in r)+10 for r in rows)
    M=Image.new('RGB',(W,H),(90,90,90)); y=0
    for r in rows:
        x=0
        for im in r: M.paste(im,(x,y)); x+=im.width+10
        y+=max(i.height for i in r)+10
    M=M.resize((int(W*sc),int(H*sc))); M.save(sys.argv[2]); print(M.size)
