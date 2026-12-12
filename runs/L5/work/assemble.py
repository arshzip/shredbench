import numpy as np, pickle, heapq
R=pickle.load(open('pair.pkl','rb'))
fs=sorted(pickle.load(open('sides.pkl','rb')))
amp=R['amp']; M=len(amp); n=M//4
def comb(par):
    r=R[par]; return 0.5*r['dL']+r['dP']+1.0*(r['dC']+r['dC2'])
Cst=np.stack([comb(0),comb(1)])  # [par,i,j]
pid=np.arange(M)//4
for p in (0,1):
    Cst[p][pid[:,None]==pid[None,:]]=1e9
    Cst[p][amp<0.3,:]=1e9; Cst[p][:,amp<0.3]=1e9
THR=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 1.0
DIRS=[(-1,0),(0,1),(1,0),(0,-1)]
def dirof(k,m,s): return ((k-s)%4) if m==0 else ((s-k)%4)
def sideat(d,m,s): return ((d+s)%4) if m==0 else ((s-d)%4)
used=np.zeros(n,bool)
clusters=[]
# candidate list per side sorted
order=np.argsort(np.minimum(Cst[0],Cst[1]),axis=1)[:,:10]
while not used.all():
    # seed: unused piece with most low-cost sides
    best=None
    for p in np.nonzero(~used)[0]:
        sc=sum(min(Cst[0][4*p+k].min(),Cst[1][4*p+k].min())<0.05 for k in range(4))
        if best is None or sc>best[0]: best=(sc,p)
    p0=best[1]
    grid={(0,0):(p0,0,0)}; used[p0]=True
    heap=[]
    def push(cell):
        p,m,s=grid[cell]
        for d in range(4):
            nc=(cell[0]+DIRS[d][0],cell[1]+DIRS[d][1])
            if nc in grid: continue
            k=sideat(d,m,s); i=4*p+k
            for par in (0,1):
                js=np.argsort(Cst[par][i])[:6]
                for j in js:
                    c=Cst[par][i,j]
                    if c>THR: break
                    q=j//4
                    if used[q]: continue
                    mq=m^par; kq=j%4; dq=(d+2)%4
                    # find s for q: dirof(kq,mq,sq)=dq
                    sq=[ss for ss in range(4) if dirof(kq,mq,ss)==dq][0]
                    heapq.heappush(heap,(c,nc,q,mq,sq))
    push((0,0))
    while heap:
        c,cell,q,mq,sq=heapq.heappop(heap)
        if cell in grid or used[q]: continue
        # check consistency with all placed neighbours
        tot=0;cnt=0;bad=False
        for d in range(4):
            nb=(cell[0]+DIRS[d][0],cell[1]+DIRS[d][1])
            kq=sideat(d,mq,sq)
            if nb in grid:
                p,m,s=grid[nb]; k=sideat((d+2)%4,m,s)
                cc=Cst[mq^m][4*q+kq,4*p+k]
                if cc>THR: bad=True
                tot+=cc;cnt+=1
        if bad: continue
        grid[cell]=(q,mq,sq); used[q]=True
        push(cell)
    clusters.append(grid)
clusters.sort(key=lambda g:-len(g))
for g in clusters[:10]:
    rs=[k[0] for k in g]; cs=[k[1] for k in g]
    print(len(g), min(rs),max(rs),min(cs),max(cs))
print('n clusters',len(clusters), [len(g) for g in clusters][:30])
pickle.dump(clusters,open('clusters.pkl','wb'))
