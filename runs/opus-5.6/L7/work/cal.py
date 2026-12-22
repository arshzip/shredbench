from rule import *
import collections
s=load('w11.pkl')
C={h:collections.Counter() for h in 'HV'};mm=collections.Counter();gp=collections.Counter();tot=0
# also 4-corner: use only pairs where both have text ink (reliable)
for (r,c),(j,q,X,Y,_) in s.cell.items():
  for h,k,sa,sb in(('H',(r,c+1),1,0),('V',(r+1,c),3,2)):
    if k not in s.cell: continue
    J,Q,X2,Y2,_=s.cell[k]
    if not(HASINK[j] and HASINK[J] and EI[j]>8 and EI[J]>8): continue
    a0,p0=(Y,X) if h=='H' else (X,Y);a1,p1=(Y2,X2) if h=='H' else (X2,Y2)
    s1=SS[j,q,sa]+a0;n1=SN[j,q,sa];s2=SS[J,Q,sb]+a1;n2=SN[J,Q,sb];P1=SP[j,q,sa]+p0;P2=SP[J,Q,sb]+p1
    C[h][(int(s2-s1),int(s2+n2-s1-n1))]+=1
    lo=max(s1,s2)+1;hi=min(s1+n1,s2+n2)-1
    d=[int(P2[y-s2]-P1[y-s1]) for y in range(lo,hi)];gp.update(d);tot+=1
    mm[sum(1 for x in d if x!=7)]+=1
for h in C: 
  t=sum(C[h].values());print(h,t,'start',{k:round(v/t,3) for k,v in sorted(collections.Counter({x:sum(v for (a,b),v in C[h].items() if a==x) for x in range(-5,6)}).items())},'end',{x:round(sum(v for (a,b),v in C[h].items() if b==x)/t,3) for x in range(-5,6)})
print(gp.most_common(8),sorted(mm.items())[:12],tot)
