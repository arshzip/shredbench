from sa import *
import out
s=load('w1_.pkl');s.lim=None;lines3(s)
s.used[:]=False
for v in s.cell.values(): s.used[v[0]]=True
n0=len(s.cell)
block=np.array([HASINK[j] or j in LINES for j in range(N)])
real=s.used.copy()
while True:
  H=[k for k in holes(s,1)]
  if not H: break
  done=0
  for k in H[:60]:
    if k in s.cell or not s.nbrs(k): continue
    s.used=real|block;o=s.shape(k,top=5);s.used=real
    if len(o): sc,j,q,X,Y=o[0];j=int(j);q=int(q);X=int(X);Y=int(Y)
    else:
      j=int(np.nonzero(~real&~block)[0][0]);q=0;X=int(17.4+25.03*(k[1]-1));Y=int(22.4+25.25*(k[0]-1))
    s.cell[k]=(j,q,X,Y,0.);real[j]=True;s.used=real;done+=1
print(n0,len(s.cell),'psc',obj2(s));save(s,'final.pkl')
b=[k for k,v in s.cell.items() if (HASINK[v[0]] and EI[v[0]]>2.5) and cont(s,*v[:4])<0];print('bad ink',b)
print('range',min(v[2] for v in s.cell.values()),max(v[2] for v in s.cell.values()),min(v[3] for v in s.cell.values()),max(v[3] for v in s.cell.values()))
out.write(s,(-36,-713,1006,1222))
