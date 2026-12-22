from known import *
s=load('w2.pkl');s4=load('w4.pkl')
for k in list(s.cell):
  if not(k[0] in(0,1,2) and 0<=k[1]<=12) : s.remove(k)
print({k:v[0] for k,v in s.cell.items()}, [ (k,v[0]) for k,v in s.cell.items() if s4.used[v[0]]])
b=[]
for x0 in range(-400,60):
  L=linefit(s,20,'b','We arrived at the western terminal at 02:15, f',x0);b.append((round(sum(min(a[3],8) for a in L),1),x0,[(a[1],a[2],a[3]) for a in L if a[3]>1.2]))
b.sort();x0=b[0][1];print(b[0]);dx=48-x0
# column check
cols={}
for (r,c),v in s4.cell.items(): 
  if r>=0: cols.setdefault(c,[]).append(v[2])
print({c:int(np.median(v)) for c,v in sorted(cols.items())})
print(dx,sorted((c,v[2]+dx) for (r,c),v in s.cell.items() if r==0))
print({r:[v[3]+174 for (a,c),v in s.cell.items() if a==r] for r in (0,1,2)}, {r:[v[3] for (a,c),v in s4.cell.items() if a==r] for r in range(4,8)})
