import numpy as np,pickle,sys
from collections import defaultdict
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
K=int(sys.argv[1]); TMAX=float(sys.argv[2]); GAP=3.0; CL=float(sys.argv[3])
Cn=lambda i,k: np.array(F[i]['C'][k],float)
ewk={a:{b:(t,s) for b,t,g,c,s in l[:K] if t<=TMAX} for a,l in EW.items()}
nsk={a:{b:(t,s) for b,t,g,c,s in l[:K] if t<=TMAX} for a,l in NS.items()}
def tlE(a,b,s): return Cn(a,'TR')-Cn(a,'TL')+[GAP,s]   # offset of b's TL relative to a's TL
def tlS(a,b,s): return Cn(a,'BL')-Cn(a,'TL')+[s,GAP]
loops=[]
for A,eb in ewk.items():
    sc=nsk.get(A,{})
    for B,(t1,s1) in eb.items():
        for C,(t2,s2) in sc.items():
            if C//8==B//8: continue
            for D,(t3,s3) in nsk.get(B,{}).items():
                if D//8 in (A//8,B//8,C//8): continue
                v=ewk.get(C,{}).get(D)
                if v is None: continue
                t4,s4=v
                pB=tlE(A,B,s1); pC=tlS(A,C,s2)
                pD1=pB+tlS(B,D,s3); pD2=pC+tlE(C,D,s4)
                cl=np.abs(pD1-pD2).max()
                if cl>CL: continue
                loops.append((t1+t2+t3+t4+2*cl,A,B,C,D))
loops.sort()
print('loops',len(loops))
pickle.dump(loops,open('/tmp/shredlab/L6/out/loops.pkl','wb'))
