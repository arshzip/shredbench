from feat import *
import pickle
R=pickle.load(open('r2.pkl','rb'))
H=[(i,r['h'][0]) for i,r in R.items() if 'h' in r and r['h'][0][0]<r['b'][0][0]-.3 and r['h'][0][0]<3]
print(len(H))
H.sort(key=lambda h:h[1][3])
im=Image.new('L',(10*200,((len(H)+9)//10)*230),90);d=ImageDraw.Draw(im) if 0 else None
from PIL import ImageDraw,ImageFont
d=ImageDraw.Draw(im)
for n,(i,h) in enumerate(H):
  alt=[(x[0],x[1],x[3]) for x in R[i]['h'][:4]];print(i,h[:5],alt[1:3])
  I=orient(INK[i],h[1]);A=orient(AL[i],h[1]);v=np.where(A,(1-I).clip(0,1)*255,120).astype(np.uint8)
  x0,y0=(n%10)*200,(n//10)*230;b=h[2]
  im.paste(Image.fromarray(v).resize((v.shape[1]*4,v.shape[0]*4),0),(x0,y0+int(140-b*4)))
  d.line((x0,y0+140,x0+190,y0+140),fill=200);d.text((x0,y0),f"{i} {h[3]} {h[0]:.2f}",fill=255,font=ImageFont.truetype(FD+'DejaVuSans.ttf',16) if 0 else None)
im.save('h1.png')
