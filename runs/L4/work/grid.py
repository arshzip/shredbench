import json,sys
from common import fs
def show(c):
    xs=[p[2] for p in c]; ys=[p[3] for p in c]
    g={(p[2],p[3]):fs.index(p[0]) for p in c}
    for y in range(min(ys),max(ys)+1):
        print(' '.join('%4s'%g.get((x,y),'.') for x in range(min(xs),max(xs)+1)))
if __name__=='__main__':
    C=json.load(open(sys.argv[1]))
    for k,c in enumerate(C):
        if len(c)>=2: print('C%d'%k); show(c)
