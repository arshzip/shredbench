from beam import *
Asm.autoline=lambda s,rc:None
s=load('t1.pkl');s.lim=None
for k,v in list(s.cell.items()):
  if v[0]==1392: s.remove(k)
s.lines+= [(194,'b'),(232,'b')]
run(s,tmax=540,minm=2.5,minl=2.5,verbose=0)
print(len(s.cell));texts(s);save(s,'w3.pkl');render(s,'w3.png',2 if 0 else 1)
