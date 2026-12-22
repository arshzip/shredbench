from chk import *
import json
def write(s,box=None):
  X0=min(v[2] for v in s.cell.values());Y0=min(v[3] for v in s.cell.values());pc={}
  if box: X0,Y0=box[:2]
  mx=my=0
  for k,(j,q,X,Y,_) in s.cell.items():
    q=int(q)
    # orient(q): rot90 k=q%4 CCW, then LR mirror if q>=4
    pc[names[j]]={"rot":90*(q%4),"flip":q>=4,"x":int(X-X0),"y":int(Y-Y0)}
  disc=[n for n in names if n not in pc]
  json.dump({"pieces":pc,"discard":disc},open('solution.json','w'),indent=0)
  from PIL import ImageOps
  sol=json.load(open('solution.json'));W=max(v['x'] for v in pc.values())+42;Hh=max(v['y'] for v in pc.values())+42
  if box: W,Hh=box[2:]
  im=Image.new('RGB',(W,Hh),(200,200,200))
  for n,v in sol['pieces'].items():
    p=Image.open('/tmp/shredlab/L7/pieces/'+n).convert('RGBA').rotate(v['rot'],expand=True)
    if v['flip']:p=ImageOps.mirror(p)
    im.paste(p,(v['x'],v['y']),p)
  im.save('reconstruction.png');print('written',len(pc),len(disc),im.size)
if __name__=='__main__': write(load(sys.argv[1]))
