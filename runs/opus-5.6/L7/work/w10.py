from rule import *
known3();s=load('w9.pkl');s.lim=None;lines3(s);spur(s)
for k in list(s.cell):
  if k[0]>=10 or (k[0]<=-20 and k[1]<=1): s.remove(k)
g=load('g3.pkl')
for (r,c),(j,q,X,Y,m) in sorted(g.cell.items()):
  if j in LINES and -6<=c<=3:
    k=(r-24,c+16)
    if s.used[j]: continue
    if k in s.cell: s.remove(k)
    s.place(k,j,q,X+398,Y-582,m)
spur(s);force(s);comps(s,(-10,10));print(len(s.cell))
run(s,tmax=480,minm=2.,minl=2.,verbose=0)
spur(s);print(len(s.cell));texts(s);save(s,'w10.pkl');render(s,'w10.png',1)
