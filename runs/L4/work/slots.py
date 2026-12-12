from fit import *
L=layout()
occ={p:i for i,p in L.items()}
K={p:ink(orient(load(fs[i]),*ori(i))) for i,p in L.items()}
need=[]
for x in range(16):
    for y in range(16):
        if (x,y) in occ: continue
        s=0
        if (x-1,y) in K: s+=K[(x-1,y)][:,-1].sum()
        if (x+1,y) in K: s+=K[(x+1,y)][:,0].sum()
        if (x,y-1) in K: s+=K[(x,y-1)][-1,:].sum()
        if (x,y+1) in K: s+=K[(x,y+1)][0,:].sum()
        if s>0.3: need.append(((x,y),round(float(s),2)))
print(need)
cand=[21,38,41,49,80,114]
for i in cand:
    out=[]
    for (p,s) in need:
        r=best_orient(i,p,L,K)
        if r: out.append((round(float(r[0][0]),3),p,r[0][2]))
    print(i,sorted(out)[:4])
