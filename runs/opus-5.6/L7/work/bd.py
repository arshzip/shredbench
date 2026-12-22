from chk import *
import json
s=load('w12.pkl')
for r in range(-28,11):
  v=s.cell.get((r,-1))
  if v:
    j,q,X,Y,m=v;n=SN[j,q,0];P=SP[j,q,0,:n]+X;print((r,-1),j,'nb',len(s.nbrs((r,-1))),'left',sorted(set(P.tolist())),'m',round(m,1),end=' | ')
print()
for r in range(-28,11):
  v=s.cell.get((r,38))
  if v:
    j,q,X,Y,m=v;n=SN[j,q,1];P=SP[j,q,1,:n]+X;print((r,38),j,'right',sorted(set(P.tolist())),round(m,1),end=' | ')
# global: sides perfectly flat over full length incl corners, count
fl=0
for i in range(N):
  for sd in range(4):
    n=SN[i,0,sd];P=SP[i,0,sd,:n]
    fl+=len(set(P.tolist()))==1
print('flat sides',fl,'of',4*N, 'unused blanks',sum(1 for j in range(N) if not HASINK[j] and j not in LINES and not s.used[j]))
