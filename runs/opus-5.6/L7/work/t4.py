from tx import *
import itertools
s=load('w3.pkl');F=T25.f
w={c:F.getlength(c) for c in 'abcdefghijklmnopqrstuvwxyz '}
seen={}
for n in(2,3,4):
  for t in itertools.product('aeocnrsltubhm ',repeat=n):
    t=''.join(t);l=F.getlength(t+'k')
    if t[0]==' ' or not 67<l<71: continue
    seen.setdefault(round(l,1),[]).append(t)
r=[]
for l,ts in seen.items():
  L=[a for a in linefit(s,-388,'b',ts[0]+"k. The wind came from the north-west at roughly th",48) if a[0]>=96]
  r.append((round(sum(min(a[3],8) for a in L),1),l,[t for t in ts][:40]))
r.sort()
for x in r[:6]:print(x)
print('---')
for p in ('aem',):
  print([(a[1],a[2],a[3]) for a in linefit(s,-388,'b',p+"k. The wind came from the north-west at roughly th",48) if a[0]>=96 and a[3]>.4])
for tail in ["k. The wind came from the north-west at roughly th"]:
  for x0 in range(94,106):
   for pre in ('','.',"'",' ','i','f','aem'):
    L=[a for a in linefit(s,-388,'b',pre+tail,x0-int(round(F.getlength(pre)))) if 96<=a[0]<560];sc=sum(min(a[3],8) for a in L)
    if sc<30: print(x0,repr(pre),round(sc,1),[(a[1],a[2],a[3]) for a in L if a[3]>.6][:6])
print(rowtext(s,-388,'b'))
