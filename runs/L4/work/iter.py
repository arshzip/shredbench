from lib import *
import pickle
seeds={3:(180,False),46:(180,False),45:(0,False),30:(0,False),11:(0,False)}
tx=[f for f in fs if F[f] is not None]
CV={f:[comps(ink(orient(load(f),*o))) for o in variants(f)] for f in tx}
pickle.dump(CV,open('CV.pkl','wb'))
fixed={fs[i]:variants(fs[i]).index(o) for i,o in seeds.items()}
for it in range(6):
    L=[]
    for f,vi in fixed.items(): L+=[(f,c) for c in CV[f][vi]]
    res={}
    for f in tx:
        sc=[]
        for vi in range(4):
            s=0
            for c in CV[f][vi]:
                m=max([sim(c,l) for g,l in L if g!=f]+[0])
                s+=max(m-0.6,0)
            sc.append(s)
        res[f]=sc
    new={}
    for f in tx:
        s=np.array(res[f]);o=np.argsort(-s)
        if s[o[0]]>0.4 and s[o[0]]>2.5*s[o[1]]: new[f]=int(o[0])
    for f in fixed: new.setdefault(f,fixed[f])
    print(it,len(L),len(new))
    if len(new)==len(fixed) and it>0: break
    fixed=new
json.dump({'res':res,'fixed':fixed},open('iter.json','w'))
