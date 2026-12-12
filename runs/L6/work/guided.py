import pickle,sys,numpy as np,os
MAXC=int(os.environ.get('MAXC','0'))
EW,NS=pickle.load(open('/tmp/shredlab/L6/out/pairs4.pkl','rb'))
ew={(a,b):t for a,l in EW.items() for b,t,g,c,s in l}
ns={(a,b):t for a,l in NS.items() for b,t,g,c,s in l}
def seam(ca,cb):
    tot=0;n=0;miss=0;det=[]
    for rc,i in cb.items():
        for (dr,dc),d in (((0,1),'R'),((0,-1),'L'),((1,0),'D'),((-1,0),'U')):
            q=(rc[0]+dr,rc[1]+dc)
            if q not in ca: continue
            j=ca[q]
            v={'R':ew.get((i,j)),'L':ew.get((j,i)),'D':ns.get((i,j)),'U':ns.get((j,i))}[d]
            n+=1
            if v is None: miss+=1; tot+=30
            else: tot+=v
    return tot,n,miss
def offsets(ca,cb,top=10):
    ra=[r for r,c in ca]; caa=[c for r,c in ca]; rb=[r for r,c in cb]; cbb=[c for r,c in cb]
    res=[]
    for dr in range(min(ra)-max(rb)-1,max(ra)-min(rb)+2):
        for dc in range(min(caa)-max(cbb)-1,max(caa)-min(cbb)+2):
            m={(r+dr,c+dc):i for (r,c),i in cb.items()}
            conf=sum(1 for k in m if k in ca)
            if conf>MAXC: continue
            m={k:v for k,v in m.items() if k not in ca}
            tot,n,miss=seam(ca,m)
            if n==0: continue
            res.append(((tot/n)+5*miss/n-2*np.log(n)+3*conf,dr,dc,n,miss,round(tot,1),conf))
    res.sort()
    return res[:top]
if __name__=='__main__':
    cl,lk=pickle.load(open(sys.argv[1],'rb'))
    ks=sorted(cl,key=lambda c:-len(cl[c]))
    A=ks[int(sys.argv[2])]; B=ks[int(sys.argv[3])]
    for r in offsets(cl[A],cl[B]): print(r)
