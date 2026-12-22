from sides import *
import pickle
from ori import dark
import scipy.ndimage as nd
D=[dark(p) for p in P]
# boldness: ink surviving 3x3+ erosion
b=np.array([nd.binary_erosion(d>.4,np.ones((4,4))).sum() for d in D])
idx=np.argsort(-b)[:40];print(b[idx]);print(list(map(int,idx)))
S,best,mar=pickle.load(open('ori.pkl','rb'))
from PIL import ImageDraw
W=Image.new('RGB',(12*125,6*135),(255,0,255));dr=ImageDraw.Draw(W)
for k,i in enumerate(idx):
    im=Image.fromarray(orient(P[i],best.get(i,0)).copy());im=im.resize((im.width*2,im.height*2),0);W.paste(im,(k%12*125,k//12*135+12),im);dr.text((k%12*125,k//12*135),f'{i}:{best.get(i,0)}',fill=(255,255,0))
W.save('bold.png')
