import numpy as np,pickle
R=pickle.load(open('pair.pkl','rb'))
cl=pickle.load(open('clusters.pkl','rb'))
DIRS=[(-1,0),(0,1),(1,0),(0,-1)]
def sideat(d,m,s): return ((d+s)%4) if m==0 else ((s-d)%4)
g=cl[0]
rows=[]
for c,(p,m,s) in g.items():
    for d in (1,2):
        nb=(c[0]+DIRS[d][0],c[1]+DIRS[d][1])
        if nb in g:
            q,mq,sq=g[nb]; i=4*p+sideat(d,m,s); j=4*q+sideat((d+2)%4,mq,sq); par=m^mq
            r=R[par]; rows.append((r['dL'][i,j],r['dP'][i,j],r['dC'][i,j],r['dC2'][i,j],R['amp'][i]))
rows=np.array(rows); np.set_printoptions(suppress=True,precision=3)
print(len(rows)); print(np.percentile(rows,[50,90,100],axis=0))
