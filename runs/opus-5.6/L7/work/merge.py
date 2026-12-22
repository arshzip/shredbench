from look import *
from m1a import pens
s=load('w2.pkl');t=Asm();t.lim=None
def put(sel,dr,dc,dx,dy):
  n=0
  for (r,c),(j,q,X,Y,m) in s.cell.items():
    if sel(r,c):
      k=(r+dr,c+dc)
      if k in t.cell or t.used[j]: print('clash',k,j,t.cell.get(k));continue
      t.place(k,j,q,X+dx,Y+dy,m);n+=1
  print(n)
bad=lambda r,c:(c>=-12 and r==5 and c>-12 and s.cell[(r,c)][0] in()) 
put(lambda r,c:-9<=r<=-2 and c>=2,0,0,0,0)
put(lambda r,c:-1<=r<=5 and c>=(14 if r<=1 else 13 if r==2 else 10 if r==3 else 9) and c<=24 and not(r==0 and c>21),0,0,0,0)
put(lambda r,c:-1<=r<=9 and -23<=c<=(-1 if r==0 else 0) and not (r==6 and c>-13) and not (r==0 and c>-2 and 0) and not(r==7 and c>-13),-19,25,618,-484)
put(lambda r,c:c<=-24,-14,58,1447,-348)
t.lines=[(y-484,'b') for y in(20,58,96,134,172,232)]+[(y,'b') for y in(-214,-176,-138,-100,-40,20,58,96,134)]
save(t,'t1.pkl');render(t,'t1.png',1);print(len(t.cell))
