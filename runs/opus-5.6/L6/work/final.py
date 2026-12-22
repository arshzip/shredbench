from rend import *
import json,scipy.ndimage as nd
cl=load('cl7.txt')[0]
# gap estimate from text baselines: rows darkness edges
from ori import dark
acc={}
import collections
b=[]
for r,c,p,o,x,y in cl:
    d=orient(dark(P[p]),o).sum(1);dd=d[:-1]-d[1:]
    for k in np.flatnonzero(dd>4): b.append((y+k,r,dd[k]))
Y=np.array(b)
print('median offs')
for g in (1,2,3):
    pos=np.rint(Y[:,0]+g*Y[:,1]).astype(int);h=np.bincount(pos-pos.min(),weights=Y[:,2])
    print(g,'sharpness',(h**2).sum()/h.sum(),[int(v+pos.min()) for v in np.flatnonzero(h>60)])
