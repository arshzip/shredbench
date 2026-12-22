from known import *
body();s=load('w3.pkl');s.lim=None
s.lines=[l for l in s.lines if l[0]<190]
for k,v in list(s.cell.items()):
  if v[2]<36 or k in((-18,2),(-17,13),(-15,3)) or k[0]<-21: s.remove(k)
clean(s);comps(s,(-10,10))
print(len(s.cell));lim=lambda k: k[0]<=5
run(s,tmax=480,minm=2.5,minl=2.5,verbose=0,lim=lim)
print(len(s.cell));texts(s);save(s,'w4.pkl');render(s,'w4.png',1)
