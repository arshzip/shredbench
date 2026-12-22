import os;os.environ["OPENBLAS_NUM_THREADS"]="1"
from grow import *
R=pickle.load(open('r2.pkl','rb'))
s=Asm();s.lines=[(0,'h')]
h=R[1788]['h'][0];s.place((0,0),1788,h[1],0,-h[2])
t=time.time()
for k in range(150):
  r=s.step(minm=-.5)
  if r is None or r[1] is None: print('stop',r);break
  print(k,r[1],round(r[0],1),s.cell[r[1]][0],end=' | ')
print(time.time()-t,len(s.cell));render(s,'g1.png',2);pickle.dump((s.cell,s.lines),open('g1.pkl','wb'))
