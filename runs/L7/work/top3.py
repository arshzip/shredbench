import numpy as np,sys
from PIL import Image
sys.path.insert(0,'/tmp/shredlab/L7/out')
from render import orient,P,fs
D=np.load('desc3.npz');RT,LT,RX,LX,RL,RV=D['RT'],D['LT'],D['RX'],D['LX'],D['RL'],D['RV']
C=np.load('cost3.npz');I1,C1,D1=C['I1'],C['C1'],C['D1']
def pimg(A,oA,B,oB,dl):
    a=orient(P[fs[A]],oA);bb=orient(P[fs[B]],oB)
    yB=RT[A,oA]+dl-LT[B,oB]
    L=RL[A,oA]; xB=int(round(RX[A,oA,:L].mean()+1-LX[B,oB,:L].mean()))
    im=Image.new('RGB',(80,60),(255,0,255))
    ta=Image.fromarray(a.astype(np.uint8),'RGBA');tb=Image.fromarray(bb.astype(np.uint8),'RGBA')
    im.paste(ta,(10,15),ta);im.paste(tb,(10+xB,15+yB),tb);return im
qs=[int(x) for x in sys.argv[2:]]
M=Image.new('RGB',(5*82,len(qs)*62),(0,0,0))
for i,q in enumerate(qs):
    for k in range(5):
        b=I1[q,k];M.paste(pimg(q//8,q%8,b//8,b%8,int(D1[q,k])),(k*82,i*62))
    print(q,np.round(C1[q,:5],2))
M.resize((M.width*2,M.height*2),Image.NEAREST).save(sys.argv[1])
