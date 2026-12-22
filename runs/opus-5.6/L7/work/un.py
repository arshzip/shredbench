from hyp2 import *
s=load('w9.pkl')
out=[]
for i in range(N):
  if s.used[i] or not HASINK[i]: continue
  f=min(RS[i],key=lambda k:RS[i][k].min());t=RS[i][f];q,b=np.unravel_index(t.argmin(),t.shape);b-=BO
  I=orient(INK[i],q).copy();A=orient(AL[i],q).astype(np.float32).copy()
  if EI[i]>8: out.append((f,strip_decode(I,A,FN[f],b,True)[1].strip(),i))
print(len(out),sum(HASINK),sum(HASINK&s.used));print(sorted(out))
print('lines used',[(k,v[0]) for k,v in s.cell.items() if v[0] in LINES])
