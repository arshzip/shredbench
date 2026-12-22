from ruin import *
s=load('w16.pkl');s.lim=None;lines3(s);np.set_printoptions(suppress=True,linewidth=150)
sv=s.used.copy();inv={v[0]:k for k,v in s.cell.items()}
for k in [h for h in holes(s,4)][:14]:
  s.used[:]=False;o=s.shape(k);s.used=sv.copy()
  print(k,[(s.cell[n[0]][0],int(HASINK[s.cell[n[0]][0]])) for n in s.nbrs(k)],[(round(x[0],1),int(x[1]),int(x[2]),inv.get(int(x[1])),bool(HASINK[int(x[1])])) for x in o[:4]])
