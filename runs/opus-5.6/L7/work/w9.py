from hyp2 import *
import w8
from w8 import kn
_c=Asm.content
def content2(s,rc,cands,verbose=False):
  t=_c(s,rc,cands)
  for n,(sc,j,q,X,Y) in enumerate(cands):
    j=int(j)
    if HASINK[j]:
      H=HW[j,int(q)][0]
      if -640<Y<200 and not any(l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3 for l in s.lines): t[n]-=20
  return t
Asm.content=content2
def known2():
  body();kn()
  for Yb,t in ((-350,"knots, which the captain called friendly and the cook called a"),(58,"2. A paperback atlas with page 88 folded")):setk(Yb,'b',t,48 if Yb<20 else 78,XO,1300)
  setk(-537,'g','Crossing log, vessel Marigold, 14 March',48,XO,1300)
  t="The oranges, finally, were given to the crew";setk(232,'b',t,48,XO,pend(t,48))
if __name__=='__main__':
  known2();s=load('w8.pkl');s.lim=None
  cleanall(s)
  for rc in ((8,12),): 
    if rc in s.cell:s.remove(rc)
  s.lines.append((270,'b'))
  force(s)
  run(s,tmax=250,minm=2.,minl=2.,verbose=0,lim=lambda k:6<=k[0]<=10 and k[1]>=0)
  texts(s);h=len(s.cell);print(h)
  run(s,tmax=230,minm=2.,minl=2.,verbose=0,lim=lambda k:-26<=k[0]<=6 and k[1]>=0)
  force(s);print(len(s.cell));save(s,'w9.pkl');render(s,'w9.png',1)
