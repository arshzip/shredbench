from tx import *
s=load('w3.pkl')
b=[]
for x0 in range(60,130):
  L=linefit(s,-388,'b',"k. The wind came from the north-west at roughly th",x0);L=[a for a in L if a[0]>=130];b.append((round(sum(min(a[3],8) for a in L),1),x0,len(L)))
b.sort();print(b[:3])
F=T25.f
for w in "stuc bloc boo loo ha see wee too as ta tas dec":print(w,F.getlength(w),end=' ')
for c in 'etaoinshrdlucmfwypvbgkjqxz':print(c,F.getlength(c),end=' ')
from lab import labr
labr(s,'c.png',[-20,-11,0,9],4)
