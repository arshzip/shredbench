from lay import *
from base import baselines
from collections import defaultdict
OJ=json.load(open(D+'out/orient.json')); O=OJ['orient']
info={}
for f,o in O.items():
    i=fs.index(f)
    k=ink(orient(load(f),*o))
    r=k.sum(1)
    info[i]=(k.shape[1],k.shape[0],baselines(k))
if __name__=='__main__':
    g=defaultdict(list)
    for i,(w,h,b) in info.items():
        g[(h,tuple(b))].append(i)
    for key in sorted(g,key=lambda k:(k[1],k[0])): print(key,sorted(g[key]))
