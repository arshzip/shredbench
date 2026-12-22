from hyp2 import *
s=load('w8.pkl');h=H(s);f=T25.f
b=[]
for x0 in range(370,395):
  L=[a for a in linefit(s,232,'b','given to the crew',x0) if a[1][1]<=22];b.append((round(sum(min(a[3],8) for a in L),1),x0))
b.sort();print(b[:3]);g=b[0][1]
p=48+f.getlength('The oranges, finally ');need=g-p;print('need',need)
W="were was are all claimed sorted counted sold owned ripe freed free peeled opened loose lost found loved wanted safe dry warm ours theirs washed boxed packed unpacked signed logged moved landed ashore home off up out down again and been being be had has have old new then also quite much each both now once more most some two one ten six five four nine twelve just the that this they we it he she being by in to at on of for from with without weighed ruled declared deemed judged voted named shared split divided handed duly gladly simply quietly later soon too tea thawed cooled adopted ordered priced taxed cleared released rescued saved spared touched tasted tested eaten ate were, was, unclaimed unwanted noticed bought paid emptied placed tallied retired abandoned mine legal".split()
import itertools
L=[' '.join(t) for n in(1,2,3) for t in itertools.product(W if n<3 else ["were","was","all","been","and","had","have","are","off,","sold,","ripe,","both","they","just","then"],repeat=n)]
L+= [a+', '+b for a in W for b in("were","was","all")]
c=[t for t in L if abs(f.getlength(t+' ')-need)<=1.2]
print(len(c));r=[]
for t in c:
  v,hh=h.score(232,'b',48,"The oranges, finally "+t+" given","The oranges, finally ",70);r.append((v,t,[(a[0],a[1],a[2],a[4]) for a in hh]))
r.sort(key=lambda t:-t[0])
for x in r[:12]:print(x)
