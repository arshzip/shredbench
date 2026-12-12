import sys,os
from PIL import Image,ImageDraw
names=sys.argv[3:]; out=sys.argv[1]; W=int(sys.argv[2])
allf=sorted(os.listdir('/tmp/shredlab/L3/pieces'))
fl=[next(f for f in allf if f.startswith(n)) for n in names]
H=(len(fl)+W-1)//W
m=Image.new('RGB',(W*130,H*130),(90,90,200)); d=ImageDraw.Draw(m)
for i,f in enumerate(fl):
  x=(i%W)*130;y=(i//W)*130
  m.paste(Image.open('/tmp/shredlab/L3/pieces/'+f),(x+15,y+22)); d.text((x+15,y+5),f[:6],fill='yellow')
m.save(out)
