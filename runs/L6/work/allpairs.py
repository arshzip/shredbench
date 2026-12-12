import pickle,sys,os
os.environ.setdefault('MAXC','1')
sys.argv=['x']
exec(open('/tmp/shredlab/L6/out/guided.py').read().split("if __name__")[0])
cl,lk=pickle.load(open(os.environ['ST'],'rb'))
ks=sorted(cl,key=lambda c:-len(cl[c]))[:int(os.environ.get('TOPN','20'))]
out=[]
for ia,A in enumerate(ks):
    for ib,B in enumerate(ks):
        if ib<=ia: continue
        for r in offsets(cl[A],cl[B],3):
            q,dr,dc,n,miss,tot,conf=r
            if n>=2 and miss<=n/2: out.append((round(q,2),ia,ib,dr,dc,n,miss,tot,conf))
out.sort()
for o in out[:25]: print(o)
