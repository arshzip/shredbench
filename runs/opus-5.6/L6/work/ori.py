from sides import *
import cv2,json,sys
cv2.setNumThreads(1)
import scipy.ndimage as nd
from multiprocessing import Pool
R=np.load('R.npy')
def dark(p):
    lu=lumi(p).astype(np.float32);m=p[...,3]>0;med=max(np.median(lu[m]),235)
    d=np.clip((med-15-lu)/200,0,1);d[~m]=0
    return d
D=[dark(p) for p in P]
inked=[i for i in range(len(P)) if D[i].sum()>8]
def run(lib,todo):
    global MO
    ims=[cv2.copyMakeBorder(orient(D[i],o).copy(),6,6,6,6,cv2.BORDER_CONSTANT) for i,o in lib.items()]
    h=max(x.shape[0] for x in ims);MO=np.concatenate([cv2.copyMakeBorder(x,0,h-x.shape[0],0,0,cv2.BORDER_CONSTANT) for x in ims],1).astype(np.float32)
    # owner map to exclude self
    own=np.concatenate([np.full(x.shape[1],i) for x,i in zip(ims,lib)])
    global OWN;OWN=own;MO+=np.random.default_rng(0).normal(0,.02,MO.shape).astype(np.float32)
    with Pool(2) as p: return dict(p.map(score,todo,chunksize=8))
def score(i):
    s=np.zeros(8)
    for o in range(8):
        q=cv2.copyMakeBorder(orient(D[i],o).copy(),2,2,2,2,cv2.BORDER_CONSTANT)
        m=orient(P[i][...,3],o)>0
        # patches 15x15 centred on grid w/ enough ink
        ps=[]
        w=15
        for y in range(0,q.shape[0]-w+1,5):
            for x in range(0,q.shape[1]-w+1,5):
                t=q[y:y+w,x:x+w]
                if t.sum()>14: ps.append((t.sum(),y,x))
        ps.sort(reverse=True);sc=[]
        for _,y,x in ps[:7]:
            t=q[y:y+w,x:x+w]
            r=cv2.matchTemplate(MO,t,cv2.TM_CCOEFF_NORMED)
            r[:,:][:,(OWN[:r.shape[1]]==i)]=0
            sc.append(r.max())
        s[o]=np.mean(sc) if sc else 0
    return i,s
if __name__=='__main__':
    order=[167,222,273,95,430,435,671,559,251,146,832,7,660,532,377,2,546,629,274,250,733,620,907,400,161,843,812,685,328,289,425,702,9,819,542,373,916,663,201,306,452,350,745,147,116,40,564,885]
    lab={0:7,1:7,8:2,10:0,12:0,15:1,16:7,19:0,23:2,24:0,25:1,26:2,28:4,30:4,32:1,33:4,36:1,37:3,39:1,40:5,42:2,44:2,46:2}
    lib={order[k]:o for k,o in lab.items()}
    print(len(inked))
    for it in range(4):
        S=run(lib,inked)
        mar={i:(np.sort(s)[-1]-np.sort(s)[-2]) for i,s in S.items()}
        best={i:int(np.argmax(s)) for i,s in S.items()}
        base={order[k]:o for k,o in lab.items()}
        print(it,len(lib),'agree w/ labels',sum(best[i]==o for i,o in base.items()),len(base),{i:(o,best[i]) for i,o in base.items() if best[i]!=o})
        cand=sorted(S,key=lambda i:-mar[i]);n=[60,130,220,330][it]
        lib=dict(base);lib.update({i:best[i] for i in cand[:n] if i not in base})
    import pickle;pickle.dump((S,best,mar),open('ori.pkl','wb'))
    S0=62;W=Image.new('RGB',(24*S0,((len(cand)+23)//24)*S0),(255,0,255))
    for k,i in enumerate(cand):
        im=Image.fromarray(orient(P[i],best[i]).copy());W.paste(im,(k%24*S0+2,k//24*S0+2),im)
    W.save('ori.png');json.dump([int(i) for i in cand],open('cand.json','w'))
