from beam import *
i=436
def start(i):
  r=RS[i]['b'];o,b=np.unravel_index(r.argmin(),r.shape);s=Asm();s.lim=None;s.place((0,0),i,o,0,0);s.lines=[(int(b-BO),'b')];return s
s=start(1789)
for rnd in range(5):
  cs=[c for r,c in s.cell if r==0];a,b=min(cs),max(cs)
  B=beam(s,[(0,b+1+k) for k in range(6)],order='given',steps=6,width=80,keep=40,verbose=0);s=trim(s,B)
  B=beam(s,[(0,a-1-k) for k in range(6)],order='given',steps=6,width=80,keep=40,verbose=0);s=trim(s,B)
  print(len(s.cell),repr(rowtext(s,*s.lines[0])),flush=True)
save(s,'w1.pkl');render(s,'w1.png',2)
