# side profiles: for each piece, orientation o in 0..7 (k rot ccw *90, then mirror if o>=4)
from feat import *
def orient(a,o):
    a=np.rot90(a,o%4)
    return a[:,::-1] if o>=4 else a
L=64
def prof(p):
    """right profile: for each row, rightmost opaque x+1 ; left: leftmost x; nan if none"""
    m=p[...,3]>0;h,w=m.shape
    r=np.full(L,np.nan);l=np.full(L,np.nan)
    any_=m.any(1)
    l[:h][any_]=m.argmax(1)[any_]; r[:h][any_]=w-m[:,::-1].argmax(1)[any_]
    return l,r
def lumi(p):
    g=p[...,:3].astype(float);return g.mean(2)
if __name__=='__main__':
    N=len(P)
    Lp=np.zeros((N,8,L));Rp=np.zeros((N,8,L));H=np.zeros((N,8),int);W=np.zeros((N,8),int)
    Li=np.full((N,8,L,3),np.nan);Ri=np.full((N,8,L,3),np.nan)
    for i,p in enumerate(P):
        for o in range(8):
            q=orient(p,o);H[i,o],W[i,o]=q.shape[:2]
            l,r=prof(q);Lp[i,o]=l;Rp[i,o]=r
            lu=lumi(q)
            for y in range(q.shape[0]):
                if not np.isnan(l[y]):
                    for d in range(3):
                        x=int(l[y])+d
                        if x<q.shape[1] : Li[i,o,y,d]=lu[y,x]
                        x=int(r[y])-1-d
                        if x>=0: Ri[i,o,y,d]=lu[y,x]
    np.savez('sides.npz',Lp=Lp,Rp=Rp,H=H,W=W,Li=Li,Ri=Ri)
