from known import *
body();s=load('w4.pkl');s.lim=None;c=load('w2.pkl')
s.lines=[l for l in s.lines if l[0]<190]+[(194,'b'),(232,'b')]
for k in list(s.cell):
  if k[0]>5 : s.remove(k)
for (r,cc),(j,q,X,Y,m) in c.cell.items():
  if r in(0,1,2) and 0<=cc<=11 and (r,cc) not in((2,0),(1,11)) and not s.used[j] and (r+7,cc+13) not in s.cell: s.place((r+7,cc+13),j,q,X+314,Y+174,m)
clean(s)
print(len(s.cell));lim=lambda k: k[0]>=-21
run(s,tmax=500,minm=2.5,minl=2.5,verbose=0,lim=lim)
print(len(s.cell));texts(s);save(s,'w5.pkl');render(s,'w5.png',1)
