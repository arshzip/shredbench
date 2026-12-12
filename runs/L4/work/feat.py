from common import *
from scipy import ndimage
def feats(k):
    # k: ink array, assumed text horizontal
    r=k.sum(1)
    # up/down: lines
    nz=r>0.5
    ud=0; 
    # runs
    i=0;H=len(r)
    while i<H:
        if nz[i]:
            j=i
            while j<H and nz[j]: j+=1
            seg=r[i:j]
            if j-i>=6 and i>0 and j<H:
                core=seg>0.45*seg.max()
                idx=np.where(core)[0]; a,b=idx[0],idx[-1]
                ud+=seg[:a].sum()-seg[b+1:].sum()
            i=j
        else: i+=1
    lab,n=ndimage.label(k>0.4)
    lr=0;cnt=0
    for sl in ndimage.find_objects(lab):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if w<4 or h<5 or sl[1].start==0 or sl[1].stop==k.shape[1]: continue
        sub=k[sl]
        cx=(sub.sum(0)*np.arange(w)).sum()/sub.sum()
        lr+=(cx-(w-1)/2)/w; cnt+=1
    return ud,lr,cnt
