import pickle,sys,numpy as np,os
sys.path.insert(0,'/tmp/shredlab/L6/out')
from direct import seam
def best_offsets(ca,cb,maxc=2,top=5,minn=2):
    ra=[r for r,c in ca]; caa=[c for r,c in ca]; rb=[r for r,c in cb]; cbb=[c for r,c in cb]
    res=[]
    for dr in range(min(ra)-max(rb)-1,max(ra)-min(rb)+2):
        for dc in range(min(caa)-max(cbb)-1,max(caa)-min(cbb)+2):
            m={(r+dr,c+dc):i for (r,c),i in cb.items()}
            conf=sum(1 for k in m if k in ca)
            if conf>maxc: continue
            # quick adjacency count
            m2={k:v for k,v in m.items() if k not in ca}
            adj=sum(1 for (r,c) in m2 for q in ((r,c+1),(r,c-1),(r+1,c),(r-1,c)) if q in ca)
            if adj<minn: continue
            cs=np.minimum(seam(ca,m2),80)
            res.append((float(np.mean(cs))+10*conf-3*np.log(len(cs)),dr,dc,len(cs),conf,round(float(np.median(cs)),1)))
    res.sort(); return res[:top]
if __name__=='__main__':
    cl,lk=pickle.load(open(sys.argv[1],'rb'))
    ks=sorted(cl,key=lambda c:-len(cl[c]))
    A=ks[0]; B=int(sys.argv[2])
    for r in best_offsets(cl[A],cl[B],int(os.environ.get('MAXC','2'))): print(r)
