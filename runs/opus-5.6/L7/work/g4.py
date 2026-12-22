from beam import *
s=load('g3.pkl')
for rc in list(s.cell):
  if rc[0]>=4 or rc[0]<=-1: s.remove(rc)
s.lines=s.lines[:2]
B=beam(s,[(r,c) for c in range(-5,6) for r in(4,5,6)],order='given',steps=33,width=250,keep=45,slack=16,tmax=500)
for b in B[:4]:print(round(b[0],1),b[2],b[1].lines)
s=consensus(s,B);save(s,'g4.pkl');render(B[0][1],'g4.png',2)
