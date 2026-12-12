import numpy as np,sys,pickle
sys.path.insert(0,'/tmp/shredlab/L7/out')
from dgroup import MAT,MUL,INV,idx
from pc3 import pair,N,fs
R1=idx(np.array([[0,1],[-1,0]]))
E=pickle.load(open('/tmp/shredlab/L7/out/edges3.pkl','rb'))
THR=float(sys.argv[1]) if len(sys.argv)>1 else 12.0
MAXR=float(sys.argv[2]) if len(sys.argv)>2 else 0.95
MININF=int(sys.argv[3]) if len(sys.argv)>3 else 2
cl={p:p for p in range(N)}
mem={p:{p:((0,0),0)} for p in range(N)}
occ={p:{(0,0):p} for p in range(N)}
cache={}
def pc(P,gP,Q,gQ,d):
    if d==(1,0): key=(P,gP,Q,gQ)
    elif d==(-1,0): key=(Q,gQ,P,gP)
    elif d==(0,1): key=(P,MUL[R1,gP],Q,MUL[R1,gQ])
    else: key=(Q,MUL[R1,gQ],P,MUL[R1,gP])
    if key not in cache: cache[key]=pair(*key)[0]
    return cache[key]
nm=0;rej=0
for (A,oA,B,oB),sc in E:
    if sc[0]>MAXR or sc[2]<MININF: continue
    c1,c2=cl[A],cl[B]
    if c1==c2: continue
    cA,g1A=mem[c1][A]
    T=MUL[g1A,INV[oA]]
    gB1=MUL[T,oB]; cB1=tuple(np.array(cA)+MAT[T]@np.array([1,0]))
    cB2,g2B=mem[c2][B]
    U=MUL[gB1,INV[g2B]]
    new={}
    ok=True
    for q,(c,g) in mem[c2].items():
        nc=tuple(int(v) for v in np.array(cB1)+MAT[U]@(np.array(c)-np.array(cB2)))
        if nc in occ[c1]: ok=False;break
        new[q]=(nc,MUL[U,g])
    if not ok: rej+=1;continue
    # check new adjacencies
    costs=[]
    for q,(nc,g) in new.items():
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            nb=(nc[0]+d[0],nc[1]+d[1])
            if nb in occ[c1]:
                p=occ[c1][nb]; costs.append(pc(q,g,p,mem[c1][p][1],d))
    if np.mean(costs)>THR: rej+=1;continue
    if len(mem[c1])<len(mem[c2]): pass
    for q,v in new.items():
        mem[c1][q]=v; occ[c1][v[0]]=q; cl[q]=c1
    del mem[c2],occ[c2]
    nm+=1
sizes=sorted(((len(m),c) for c,m in mem.items()),reverse=True)
print('merges',nm,'rej',rej,'clusters',len(mem),sizes[:15])
pickle.dump((mem,cl),open('/tmp/shredlab/L7/out/clusters3.pkl','wb'))
