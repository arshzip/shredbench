from hyp2 import *
import w8
s=load('w8.pkl');s.lim=None
from w8 import kn;body();kn()
print([(k,s.cell[k][0],s.cell[k][2:4]) for k in sorted(s.cell) if k[0] in(8,9) and 9<=k[1]<=17])
s.lines=[l for l in s.lines]
for k in[(8,12)]:
  if k in s.cell: s.remove(k)
B=beam(s,[(8,12),(9,12),(8,13),(9,13),(8,14),(9,14),(8,15),(9,15)],order='given',steps=8,width=200,keep=60,slack=25)
for b in B[:6]: print(round(b[0],1),b[2],rowtext(b[1],232,'b'))
render(B[0][1],'b1.png',2)
