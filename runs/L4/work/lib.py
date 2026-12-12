from common import *
from scipy import ndimage
F=json.load(open('feat.json'))
def comps(k):
    lab,n=ndimage.label(k>0.35)
    out=[]
    H,W=k.shape
    for j,sl in enumerate(ndimage.find_objects(lab)):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if h<7 or w<5 or h>30 or w>30: continue
        if sl[0].start==0 or sl[1].start==0 or sl[0].stop==H or sl[1].stop==W: continue
        c=k[sl]*(lab[sl]==j+1)
        out.append(c)
    return out
def sim(a,b):
    if abs(a.shape[0]-b.shape[0])>1 or abs(a.shape[1]-b.shape[1])>1: return 0
    h=max(a.shape[0],b.shape[0]); w=max(a.shape[1],b.shape[1])
    A=np.zeros((h,w));B=np.zeros((h,w))
    A[:a.shape[0],:a.shape[1]]=a;B[:b.shape[0],:b.shape[1]]=b
    best=0
    for dy in (0,h-b.shape[0]):
      for dx in (0,w-b.shape[1]):
        BB=np.zeros((h,w));BB[dy:dy+b.shape[0],dx:dx+b.shape[1]]=b
        az=A-A.mean();bz=BB-BB.mean()
        v=(az*bz).sum()/(np.sqrt((az**2).sum()*(bz**2).sum())+1e-6)
        best=max(best,v)
    return best
HOR=[(0,False),(180,False),(0,True),(180,True)]
def variants(f):
    base=F[f][0]
    im=load(f)
    return [((base+r)%360,fl) for r,fl in HOR]
