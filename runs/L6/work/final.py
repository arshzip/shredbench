import pickle,json,os
from util import fs,oimg
from posit import solve
from PIL import Image,ImageOps
cl,lk=pickle.load(open('t2.pkl','rb'))
main=dict(cl[2])
for rc in [(8,-1),(9,-1),(11,-1)]: main.pop(rc)
P=solve(main)
heni=set(pickle.load(open('sub_ni.pkl','rb'))[rc] for rc in [(15,8),(15,9),(15,10)])
for i in heni: P[i]=(P[i][0]-15,P[i][1]-31)
x0=min(x for x,y in P.values()); y0=min(y for x,y in P.values())
sol={"pieces":{},"discard":[]}
placed=set()
for i,(x,y) in P.items():
    i=int(i); f=fs[i//8]; o=i%8
    sol["pieces"][f]={"rot":int((o%4)*90),"flip":bool(o>=4),"x":int(round(x-x0)),"y":int(round(y-y0))}
    placed.add(f)
allf=sorted(os.listdir('/tmp/shredlab/L6/pieces'))
sol["discard"]=[f for f in allf if f not in placed]
assert len(sol["pieces"])+len(sol["discard"])==len(allf)
json.dump(sol,open('solution.json','w'),indent=1)
# rebuild reconstruction from json only
S=json.load(open('solution.json'))
ims={}
W=H=0
for f,p in S["pieces"].items():
    im=Image.open('/tmp/shredlab/L6/pieces/'+f).convert('RGBA')
    if p["rot"]: im=im.rotate(p["rot"],expand=True)
    if p["flip"]: im=ImageOps.mirror(im)
    ims[f]=im; W=max(W,p["x"]+im.width); H=max(H,p["y"]+im.height)
M=Image.new('RGB',(W,H),(255,255,255))
for f,p in S["pieces"].items(): M.paste(ims[f],(p["x"],p["y"]),ims[f])
M.save('reconstruction.png')
print(len(S["pieces"]),len(S["discard"]),M.size)
