from tx import *
import itertools
s=load('w3.pkl');F=T25.f
seen={}
for n in(1,2,3):
  for t in itertools.product('aeocnrsltubhmifgk',repeat=n):
    t=''.join(t);l=F.getlength(t+'k. T')-F.getlength('k. T');seen.setdefault(round(l%1,3),t)
print(len(seen))
r=[]
for ph,t in seen.items():
  base=int(F.getlength(t+'k. T')-F.getlength('k. T'))
  for x in (100,101,102):
    L=[a for a in linefit(s,-388,'b',t+"k. The wind came from the north-west at roughly th",x-base) if a[0]>=96]
    r.append((round(sum(min(a[3],8) for a in L),1),ph,x,[(a[1],a[2],a[3]) for a in L if a[3]>1]))
r.sort()
for x in r[:5]:print(x)
for t in ['block','stuck','truck','clock','shook','spook','brook','asked','stock']:print(t,48+F.getlength(t+'. T')-F.getlength('k. T'))
