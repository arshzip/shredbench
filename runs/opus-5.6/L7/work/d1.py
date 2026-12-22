from known import *
body();s=load('w6.pkl');s.lim=None;setk(-582,'h','Notes from the Night Ferry',48,XO,1300)
np.set_printoptions(suppress=True,linewidth=160)
for rc in [(-19,30),(-18,30),(-17,30),(-16,30),(-15,30),(7,6),(8,14),(8,15),(8,23),(-24,10),(-22,8),(-22,14)]:
  r=s.evalcell(rc);print(rc,len(s.nbrs(rc)));
  if r is not None: print(r[:4].round(1))
i=1475 if False else 1963
A=orient(INK[LINES and list(LINES)[0]],0);print(list(LINES)[0],LINES[list(LINES)[0]]);print((A*100).astype(int)[:, 10:14].T, (A*100).astype(int)[10:14])
I=[(-21,c) for c in range(1,8)]
print([a for a in linefit(s,-537,'g','Crossing log',48)][:8])
