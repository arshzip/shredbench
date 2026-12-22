from sa import *
from snap import snapcell
s=load('y1.pkl');s.lim=None;lines3(s);E=np.maximum(page(),0)
R,xa,xb=KN[(-524,'r')]
print('n',len(s.cell),obj2(s));n=0
used=set(v[0] for v in s.cell.values())
for j in np.argsort(-EI):
  j=int(j)
  if j in used or EI[j]<2.5: continue
  if not (HASINK[j] or j in LINES): continue
  best=None
  for v,q,X,Y in locate(j,E,.6):
    if cont(s,j,q,X,Y)<0: continue
    k,dy=snapcell(s,X,Y);old=s.cell.get(k)
    if old and (HASINK[old[0]] and EI[old[0]]>EI[j]): continue
    g=b=0;ev=[]
    if old:s.cell.pop(k)
    s.cell[k]=(j,q,X,Y,0)
    for a,c,h in nbk(k):
      o=a if c==k else c
      if o in s.cell:
        p=psc(s,a,c,h)
        if HASINK[s.cell[o][0]] and EI[s.cell[o][0]]>4:
          if p>0:g+=p
          else:b+=1
        elif p<-5: ev.append(o)
    s.cell.pop(k)
    if old:s.cell[k]=old
    if b==0 and g>3 and (best is None or g>best[0]):best=(g,k,q,X,Y,ev,v)
  if best:
    g,k,q,X,Y,ev,v=best
    for o in ev+[k]: s.cell.pop(o,None)
    s.cell[k]=(j,q,X,Y,0.);n+=1;print(j,k,round(g,1),v,'evict',ev,end=' | ')
print(n);s.used[:]=False
for v in s.cell.values(): s.used[v[0]]=True
print(len(s.cell),obj2(s))
texts(s);save(s,'z0.pkl')
# uncovered ink
occ=occ_of(s,E);H,W=E.shape
miss=(E**2)*(cv2.dilate(occ,np.ones((9,9)))==0);ys,xs=np.nonzero(miss>.1);print('uncovered ink frac',miss.sum()/(E**2).sum(),sorted(collections.Counter(zip(((ys+Y00)//25).tolist(),((xs+XO-18)//25+1).tolist())).items()) if 0 else '')
import collections
print(collections.Counter([(int(y+Y00)//25,int(x+XO-18)//25+1) for y,x in zip(ys,xs)]).most_common(30))
