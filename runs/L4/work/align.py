import json,numpy as np,sys
from common import fs
Z=np.load('compat3.npz'); DTB=Z['DTB']; info=Z['info']
V=[(a,tuple(b)) for a,b in json.load(open('V3.json'))['V']]
vid={}
for k,(f,o) in enumerate(V): vid.setdefault(fs.index(f),[]).append(k)
def offs(top,bot,rng=range(-6,7)):
    res=[]
    for o in rng:
        ds=[];bad=False
        for x,i in enumerate(bot):
            xt=x+o
            if 0<=xt<len(top) and top[xt] is not None and i is not None:
                d=DTB[vid[top[xt]][0],vid[i][0]]
                if d>=9: bad=True;break
                if max(info[vid[top[xt]][0],3],info[vid[i][0],2])>=1: ds.append(d)
        if not bad and ds: res.append((round(float(np.mean(ds)),3),len(ds),o))
    return sorted(res)[:4]
if __name__=='__main__':
    a=[int(x) for x in sys.argv[1].split(',')]; b=[int(x) for x in sys.argv[2].split(',')]
    print(offs(a,b))
