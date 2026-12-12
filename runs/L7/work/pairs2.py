import numpy as np,sys
from PIL import Image
sys.path.insert(0,'/tmp/shredlab/L7/out')
from render import orient,P,fs
D=np.load('desc2.npz');RT,LT,RX,LX,RL=D['RT'],D['LT'],D['RX'],D['LX'],D['RL']
C=np.load('cost2.npz');I1,C1,D1=C['I1'],C['C1'],C['D1']
def pairimg(A,oA,k=0):
    q=A*8+oA;b=I1[q,k];B,oB=b//8,b%8;dl=int(D1[q,k])
    a=orient(P[fs[A]],oA);bb=orient(P[fs[B]],oB)
    # B row (y-dl) in B side coords aligns to A side row y: B_top_side = A_top_side + dl
    yB=RT[A,oA]+dl-LT[B,oB]
    L=RL[A,oA]; xa=RX[A,oA,:L].mean(); xb=LX[B,oB,:L].mean()
    xB=int(round(xa+1-xb))
    im=Image.new('RGB',(80,70),(255,0,255))
    ta=Image.fromarray(a.astype(np.uint8),'RGBA');tb=Image.fromarray(bb.astype(np.uint8),'RGBA')
    im.paste(ta,(10,20),ta);im.paste(tb,(10+xB,20+yB),tb)
    return im,C1[q,k]
if __name__=='__main__':
    inks=np.load('inks.npy');sel=np.where(inks>0.15)[0][int(sys.argv[1]):int(sys.argv[1])+12]
    M=Image.new('RGB',(4*82,len(sel)*72),(0,0,0))
    for i,A in enumerate(sel):
        for o in range(4):
            im,c=pairimg(A,o);M.paste(im,(o*82,i*72))
    M.resize((M.width*2,M.height*2),Image.NEAREST).save(sys.argv[2])
