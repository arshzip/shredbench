from sides import *
from PIL import ImageDraw
R=np.load('R.npy');idx=np.argsort(-R[:,7]*(np.array([ (p[...,3]>0).sum() for p in P])))
# avoid big heading: prefer mid ink
idx=idx[60:120][:48]
print(list(idx))
S=60;s=1
W=Image.new('RGB',(3*(8*S+40),16*S),(255,0,255));D=ImageDraw.Draw(W)
for k,i in enumerate(idx):
    X=(k//16)*(8*S+40);Y=k%16*S
    D.text((X+2,Y+20),str(k),fill=(255,255,0))
    for o in range(8):
        im=Image.fromarray(orient(P[i],o).copy());W.paste(im,(X+22+o*S,Y+2),im)
W.save('lab.png')
