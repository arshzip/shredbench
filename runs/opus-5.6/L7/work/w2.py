from beam import *
from w1f import start
s=start(1789)
for rnd in range(3):
  cs=[c for r,c in s.cell if r==0];a,b=min(cs),max(cs)
  B=beam(s,[(0,b+1+k) for k in range(5)],order='given',steps=5,width=80,keep=40,verbose=0);s=trim(s,B,.95)
  B=beam(s,[(0,a-1-k) for k in range(5)],order='given',steps=5,width=80,keep=40,verbose=0);s=trim(s,B,.95)
  print(len(s.cell),repr(rowtext(s,*s.lines[0])),flush=True)
run(s,tmax=330,minm=2.,minl=2.)
texts(s);save(s,'w2.pkl');render(s,'w2.png',2)
