from full import *
from scipy.optimize import linear_sum_assignment
OR8=[(r,f) for r in (0,90,180,270) for f in (False,True)]
def colw(c): return 62 if c%2==0 else 63
def rowh(r): return 64 if r in (7,15) else 63
def run(L, pool):
    occ={p:i for i,p in L.items()}
    K={p:ink(orient(load(fs[i]),*ori(i))) for i,p in L.items()}
    slots=[(x,y) for y in range(16) for x in range(16) if (x,y) not in occ]
    # check placed sizes
    for (x,y),k in K.items():
        if k.shape!=(rowh(y),colw(x)): print('SIZE MISMATCH',occ[(x,y)],(x,y),k.shape)
    var={}
    for i in pool:
        im=load(fs[i]); var[i]=[(o,ink(orient(im,*o))) for o in OR8]
    C=np.full((len(slots),len(pool)),1e6); best={}
    for a,(x,y) in enumerate(slots):
        shp=(rowh(y),colw(x))
        nb={}
        if (x-1,y) in K: nb['L']=K[(x-1,y)][:,-1]
        if (x+1,y) in K: nb['R']=K[(x+1,y)][:,0]
        if (x,y-1) in K: nb['T']=K[(x,y-1)][-1,:]
        if (x,y+1) in K: nb['B']=K[(x,y+1)][0,:]
        for b,i in enumerate(pool):
            for o,k in var[i]:
                if k.shape!=shp: continue
                e={'L':k[:,0],'R':k[:,-1],'T':k[0,:],'B':k[-1,:]}
                c=0
                for s,v in e.items():
                    if s in nb: c+=np.abs(v-nb[s]).sum()
                    else: c+=v.sum()
                c+=0.01*k.sum()  # prefer emptier pieces in unconstrained slots
                if c<C[a,b]: C[a,b]=c; best[(a,b)]=o
    r,cidx=linear_sum_assignment(C)
    out={}
    for a,b in zip(r,cidx):
        out[pool[b]]=(slots[a],best.get((a,b)),C[a,b])
    return out,slots
if __name__=='__main__':
    L=layout()
    pool=[fs.index(f) for f in fs if fs.index(f) not in L]
    print(len(L),len(pool))
    out,slots=run(L,pool)
    bad=sorted([(round(c,2),i,p,o) for i,(p,o,c) in out.items() if c>0.5],reverse=True)
    print(bad)
    json.dump({str(i):[p,o] for i,(p,o,c) in out.items()},open('assign.json','w'))
