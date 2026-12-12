# per oriented piece side features
from PIL import Image, ImageOps
import os,numpy as np,pickle,json
from util import fs,oimg
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
TD=json.load(open('/tmp/shredlab/L6/out/textdir.json'))
L=72
n=len(F)
def dark(a):
    g=a[...,:3].astype(float).mean(2)
    return np.clip((225-g)/120,0,1)
# side definitions: (start corner, end corner, along-axis, inward sign, boundary func)
out={'E':[], 'W':[], 'N':[], 'S':[]}
vec={'E':[], 'W':[], 'N':[], 'S':[]}
valid=np.ones(n,bool)
for i in range(n):
    f=fs[i//8]; o=i%8
    t=TD[f]
    if t['ink']>30 and abs(t['er']-t['ec'])>0.2:
        horiz_file = t['er']>t['ec']
        rot=(o%4)*90
        horiz = horiz_file if rot in (0,180) else not horiz_file
        if not horiz: valid[i]=False
    a=np.array(oimg(i)); m=a[...,3]>0; d=dark(a)*m
    H,W=m.shape; C=F[i]['C']
    for s in 'EWNS':
        if s in 'EW':
            c0,c1=('TR','BR') if s=='E' else ('TL','BL')
            y0=C[c0][1]
            P=np.full(L,np.nan); S1=np.full(L,np.nan); S6=np.full(L,np.nan)
            for k in range(L):
                y=y0+k
                if y>=H or y>C[c1][1]: break
                row=m[y]
                if not row.any(): continue
                x=(W-1-np.argmax(row[::-1])) if s=='E' else np.argmax(row)
                st=-1 if s=='E' else 1
                xs=[x+st*j for j in range(1,3)]
                S1[k]=np.mean([d[y,xx] for xx in xs if 0<=xx<W])
                xs6=[x+st*j for j in range(1,8) if 0<=x+st*j<W]
                S6[k]=np.max([d[y,xx] for xx in xs6])
            vec[s].append((C[c1][0]-C[c0][0], C[c1][1]-C[c0][1]))
        else:
            c0,c1=('BL','BR') if s=='S' else ('TL','TR')
            x0=C[c0][0]
            P=None; S1=np.full(L,np.nan); S6=np.full(L,np.nan)
            for k in range(L):
                x=x0+k
                if x>=W or x>C[c1][0]: break
                col=m[:,x]
                if not col.any(): continue
                y=(H-1-np.argmax(col[::-1])) if s=='S' else np.argmax(col)
                st=-1 if s=='S' else 1
                ys=[y+st*j for j in range(1,3)]
                S1[k]=np.mean([d[yy,x] for yy in ys if 0<=yy<H])
                ys6=[y+st*j for j in range(1,8) if 0<=y+st*j<H]
                S6[k]=np.max([d[yy,x] for yy in ys6])
            vec[s].append((C[c1][0]-C[c0][0], C[c1][1]-C[c0][1]))
        out[s].append((S1,S6))
res={'valid':valid}
for s in 'EWNS':
    res[s+'1']=np.array([q[0] for q in out[s]]); res[s+'6']=np.array([q[1] for q in out[s]]); res[s+'v']=np.array(vec[s])
pickle.dump(res,open('/tmp/shredlab/L6/out/f3.pkl','wb'))
print(valid.sum())
