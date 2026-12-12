import numpy as np,sys,pickle
from PIL import Image
sys.path.insert(0,'/tmp/shredlab/L7/out')
from render import orient,P,fs
from pc import pair
C=np.load('cost.npz');I1,C1=C['I1'],C['C1']
def ink(a):
  m=a[:,:,3]>127; return (a[:,:,:3].mean(2)[m]<128).mean()
inks=np.array([ink(P[f]) for f in fs])
qs=[q for q in range(len(fs)*8) if q%8==0 and inks[q//8]>0.12][:40]
tiles=[]
for q in qs:
    A,oA=q//8,q%8
    row=[]
    for k in range(3):
        b=I1[q,k];B,oB=b//8,b%8
        c,s,dx=pair(A,oA,B,oB)
        a=orient(P[fs[A]],oA);bb=orient(P[fs[B]],oB)
        W=int(dx)+bb.shape[1]+2;H=max(a.shape[0],bb.shape[0]+s)+8
        im=Image.new('RGB',(70,50),(255,0,255))
        ta=Image.fromarray(a.astype(np.uint8),'RGBA');tb=Image.fromarray(bb.astype(np.uint8),'RGBA')
        im.paste(ta,(5,10),ta);im.paste(tb,(5+int(round(dx)),10+s),tb)
        row.append(im)
    tiles.append(row)
M=Image.new('RGB',(3*72,len(tiles)*52),(0,0,0))
for i,r in enumerate(tiles):
    for k,t in enumerate(r): M.paste(t,(k*72,i*52))
M=M.resize((M.width*2,M.height*2),Image.NEAREST)
M.crop((0,0,M.width,M.height//2)).save('pairs1.png');M.crop((0,M.height//2,M.width,M.height)).save('pairs2.png')
