from common import *
from numpy.lib.stride_tricks import sliding_window_view as swv
G=json.load(open('guess2.json'))
def comp(i,y0,y1,x0,x1,p=1):
    f=fs[i]; k=ink(orient(load(f),G[f][0],G[f][1]))
    return k[max(0,y0-p):y1+p, max(0,x0-p):x1+p]
T={'e':comp(11,25,38,7,20)[:,::-1],'a':comp(46,35,48,9,22),'s':comp(46,35,48,24,35),'c':comp(11,25,38,51,62)[:,::-1],'t':comp(30,12,29,47,56)[:,::-1]}
def ncc_map(k,t):
    W=swv(k,t.shape)  # (H',W',th,tw)
    tz=t-t.mean(); tn=np.sqrt((tz**2).sum())
    Wm=W.mean(axis=(2,3),keepdims=True); Wz=W-Wm
    num=(Wz*tz).sum(axis=(2,3)); den=np.sqrt((Wz**2).sum(axis=(2,3)))*tn+1e-6
    return num/den
OR=[(r,f) for r in (0,90,180,270) for f in (False,True)]
def scores(f):
    im=load(f); out=[]
    for r,fl in OR:
        k=ink(orient(im,r,fl)); s=0
        for t in T.values():
            if k.shape[0]<t.shape[0] or k.shape[1]<t.shape[1]: continue
            m=ncc_map(k,t); s+=np.clip(m.max()-0.5,0,None)  # best match
        out.append(s)
    return out
from scipy.ndimage import maximum_filter
def scores2(f,thr=0.6):
    im=load(f); out=[]
    for r,fl in OR:
        k=ink(orient(im,r,fl)); s=0
        for t in T.values():
            m=ncc_map(k,t)
            pk=(m==maximum_filter(m,size=7))&(m>thr)
            s+=(m[pk]-thr).sum()
        out.append(s)
    return out
