import numpy as np,pickle,json
import kruskal as K
from render import positions, upright, fs
from PIL import Image
L=pickle.load(open('kcl_1000000000.0.pkl','rb'))
g=dict(L[0])
idx={f:i for i,f in enumerate(fs)}
fills={(-3,-1):('3297fa8284.png',1,1),(2,1):('d899f409fb.png',1,1),(5,0):('3305c036f8.png',0,0),(8,-4):('092623d741.png',0,2),(8,3):('ab26b7750c.png',1,2)}
for c,(f,m,s) in fills.items(): g[c]=(idx[f],m,s)
# rotate CCW 90 = 3x CW
g2={}
for c,(p,m,s) in g.items():
    c2,st=K.apply(None,['r','r','r'],c,(m,s))
    g2[c2]=(p,)+st
pickle.dump(g2,open('page_grid.pkl','wb'))
P=positions(g2)
xs=[v[0] for v in P.values()]; ys=[v[1] for v in P.values()]
x0=min(xs);y0=min(ys)
sol={}
for c,(x,y,rot,flip) in P.items():
    sol[fs[g2[c][0]]]=dict(rot=int(rot),flip=bool(flip),x=int(round(x-x0)),y=int(round(y-y0)))
used=set(sol)
disc=[f for f in fs if f not in used]
json.dump({'pieces':sol,'discard':disc},open('solution.json','w'),indent=1)
print(len(sol),len(disc))
