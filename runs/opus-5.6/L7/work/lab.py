from look import *
from PIL import ImageDraw
def labr(s,fn,box=None,sc=2):
  """box in cells r0,r1,c0,c1"""
  C={k:v for k,v in s.cell.items() if not box or (box[0]<=k[0]<=box[1] and box[2]<=k[1]<=box[3])}
  t=Asm();t.cell=C;X0,Y0=render(t,fn,sc);im=Image.open(fn).convert('RGB');d=ImageDraw.Draw(im)
  for (r,c),(j,q,X,Y,_) in C.items(): d.text(((X-X0+6)*sc,(Y-Y0+2)*sc-6),f"{r},{c}",fill=(255,60,0))
  im.save(fn)
if __name__=='__main__':
  s=load(sys.argv[1]);labr(s,sys.argv[2],[int(x) for x in sys.argv[3:7]] if len(sys.argv)>4 else None)
