import json,numpy as np,sys
from common import fs
Z=np.load('compat3.npz'); DLR=Z['DLR']; info=Z['info']
V=[(a,tuple(b)) for a,b in json.load(open('V3.json'))['V']]
vid={}
for k,(f,o) in enumerate(V): vid.setdefault(fs.index(f),[]).append(k)
def path(ids):
    vs=[vid[i][0] for i in ids]
    n=len(vs); INF=1e9
    dp=np.full((1<<n,n),INF); par=np.full((1<<n,n),-1,int)
    for i in range(n): dp[1<<i,i]=0
    for m in range(1<<n):
        for i in range(n):
            if dp[m,i]>=INF: continue
            for j in range(n):
                if m>>j&1: continue
                d=DLR[vs[i],vs[j]]
                nm=m|1<<j
                if dp[m,i]+d<dp[nm,j]: dp[nm,j]=dp[m,i]+d; par[nm,j]=i
    full=(1<<n)-1; j=int(np.argmin(dp[full])); cost=dp[full,j]
    seq=[];m=full
    while j!=-1:
        seq.append(ids[j]); pj=par[m,j]; m^=1<<j; j=pj
    return seq[::-1],cost
if __name__=='__main__':
    ids=[int(x) for x in sys.argv[1:]]
    s,c=path(ids); print(s,round(c,2))
