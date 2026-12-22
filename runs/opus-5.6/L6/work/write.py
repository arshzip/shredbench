from rend import *
import json
cl=load('cl7.txt')[0];r0=min(c[0] for c in cl);c0=min(c[1] for c in cl)
xs=min(np.nonzero(orient(P[p],o)[...,3])[1].min()+x for r,c,p,o,x,y in cl if c==c0)
ys=min(np.nonzero(orient(P[p],o)[...,3])[0].min()+y for r,c,p,o,x,y in cl if r==r0)
sol={'pieces':{},'discard':[]}
for r,c,p,o,x,y in cl:
    sol['pieces'][fs[p]]={'rot':90*(o%4),'flip':o>=4,'x':int(x-xs+1+2*(c-c0)),'y':int(y-ys+1+2*(r-r0))}
sol['discard']=[f for f in fs if f not in sol['pieces']]
json.dump(sol,open('solution.json','w'),indent=1)
# rebuild from json
from PIL import ImageOps
sol=json.load(open('solution.json'));W=Image.new('RGB',(950,960),(249,248,241));ov=np.zeros((960,950),int)
for f,s in sol['pieces'].items():
    im=Image.open('../pieces/'+f).convert('RGBA').rotate(s['rot'],expand=True)
    if s['flip']: im=ImageOps.mirror(im)
    W.paste(im,(s['x'],s['y']),im);a=np.array(im)[...,3]>0;yy,xx=np.nonzero(a);ov[yy+s['y'],xx+s['x']]+=1
W.save('reconstruction.png');print(len(sol['pieces']),len(sol['discard']),'overlap px',(ov>1).sum(),'uncovered',(ov==0).mean())
W.crop((60,60,900,920)).resize((1680,1720),3).save('z.png')
