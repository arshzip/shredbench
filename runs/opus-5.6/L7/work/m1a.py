from look import *
s=load('w2.pkl')
def pens(s,sel,Yb,f='b'):
  F=FN[f];L=[v[:4] for k,v in s.cell.items() if sel(*k) and v[3]<Yb+F.HF-F.BL and v[3]+K>Yb-F.BL]
  x0=min(c[2] for c in L);box=(x0,Yb-F.BL,max(c[2] for c in L)+34,Yb-F.BL+F.HF);I,A=s.compose(L,box)
  v,t,_,p=strip_decode(I,A,F,F.BL,True)
  # start pens
  out=[];prev=None
  for (e,ch) in p: out.append((ch,x0+(prev if prev is not None else -99)));prev=e
  return v,t,out
if __name__=='__main__':
  A=lambda r,c:-1<=r<=9 and c<=0 and c>=-23
  for y in (20,134,172,232): v,t,o=pens(s,A,y);print(y,round(v,1),t[:30],o[:6])
  B=lambda r,c:-9<=r<=-2 and c>=2
  for y in (-214,-176,-138,-100,-40): v,t,o=pens(s,B,y);print(y,round(v,1),t[:60],o[:6],o[-6:])
  L=lambda r,c:c<=-24
  for y in (96,134,172,210): v,t,o=pens(s,L,y);print(y,round(v,1),t[:60],o)
  for r,n in((0,'x'),):
    print([(c,s.cell[(0,c)][0],s.cell[(0,c)][2]) for c in range(-3,24) if (0,c) in s.cell])
  print('A rows',{r:[s.cell[(r,c)][3] for c in range(-22,-17) if (r,c) in s.cell] for r in range(-1,10)})
  print('B rows',{r:[s.cell[(r,c)][3] for c in range(2,8) if (r,c) in s.cell] for r in range(-9,-1)})
  print('L rows',{r:[s.cell[(r,c)][3] for c in range(-30,-23) if (r,c) in s.cell] for r in range(2,9)})
  print('A cols',{c:[s.cell[(r,c)][2] for r in range(3,10) if (r,c) in s.cell] for c in range(-23,-15)});print('B cols',{c:[s.cell[(r,c)][2] for r in range(-9,0) if (r,c) in s.cell] for c in range(2,30)})
  print('L cols',{c:[s.cell[(r,c)][2] for r in range(2,9) if (r,c) in s.cell] for c in range(-30,-23)})
