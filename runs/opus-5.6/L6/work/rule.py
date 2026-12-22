from sides import *
C=np.load('C.npy')
rows=[]
for i,p in enumerate(P):
    lu=lumi(p);m=p[...,3]>0
    for tr in (0,1):
        q=orient(p,tr);l=lumi(q);mm=q[...,3]>0
        # row where nearly all pixels between 110 and 190
        g=((l>100)&(l<200)&mm).sum(1)/np.maximum(mm.sum(1),1)
        y=int(np.argmax(np.where(mm.sum(1)>15,g,0)))
        if g[y]>.85:
            c=C[i,tr]; t=((lumi(q)<200)&mm&(np.abs(np.arange(q.shape[0])[:,None]-y)>1)).sum()
            rows.append((i,tr,y-c[0,1],c[3,1]-y,y-c[1,1],c[2,1]-y,int(t),round(float(l[y][mm[y]].mean())), c[1,0]-c[0,0]))
print(len(rows))
for r in rows: print(r[0],r[1],[float(x) for x in r[2:]])
