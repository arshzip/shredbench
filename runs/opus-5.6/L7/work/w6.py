from known import *
body();s=load('w5.pkl');s.lim=None;g=load('g3.pkl')
b=[]
for x0 in range(-400,-300):
  L=[a for a in linefit(g,0,'h','Notes from the Night Ferry',x0) if a[1][0]<=1 and a[1][0]>=0];b.append((round(sum(min(a[3],8) for a in L),1),x0,[(a[1],a[2],a[3]) for a in L if a[3]>1.2]))
b.sort();print(b[:2]);dx=48-b[0][1];print('dx',dx)
for k in list(s.cell):
  if k[0]<-21 or k[0]>9: s.remove(k)
clash=[]
for (r,c),(j,q,X,Y,m) in g.cell.items():
  if 0<=r<=3 and not(r==3 and c>4):
    k=(r-24,c+16)
    if k in s.cell or s.used[j]: clash.append((k,j,s.cell.get(k),s.used[j]));continue
    s.place(k,j,q,X+dx,Y-582,m)
print(clash)
s.lines+=[(-582,'h'),(-537,'g')]
setk(-582,'h','Notes from the Night Ferry',48,XO,1300)
clean(s)
s.lines=[l for l in s.lines]+[(270,'b')]
print(len(s.cell))
run(s,tmax=500,minm=2.5,minl=2.4,verbose=0,lim=lambda k:-26<=k[0]<=10)
print(len(s.cell));texts(s);save(s,'w6.pkl');render(s,'w6.png',1)
