import sys,os
from PIL import Image,ImageDraw
out=sys.argv[1]; rows=[r.split(',') for r in sys.argv[2:]]
allf=sorted(os.listdir('/tmp/shredlab/L3/pieces'))
S=2;W=max(len(r) for r in rows)
m=Image.new('RGB',(W*(100*S+20),len(rows)*(101*S+24)),(60,60,200)); d=ImageDraw.Draw(m)
for j,r in enumerate(rows):
  for i,n in enumerate(r):
    if n=='_': continue
    f=next(f for f in allf if f.startswith(n))
    x=i*(100*S+20);y=j*(101*S+24)
    m.paste(Image.open('/tmp/shredlab/L3/pieces/'+f).resize((100*S,101*S)),(x+10,y+20)); d.text((x+10,y+5),f[:6],fill='yellow')
m.save(out)
