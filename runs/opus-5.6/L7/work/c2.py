from known import *
g=load('g3.pkl');s5=load('w5.pkl')
for f,Yb,ts in (('h',0,['Log of the Night Ferry','Notes of the Night Ferry','the Night Ferry','the Night']),('g',45,['Marigold, 14 March 2026','arigold, 14 March','Marigold, 14 March'])):
  for t in ts:
    b=[]
    for x0 in range(-420,60):
      L=[a for a in linefit(g,Yb,f,t,x0) if a[1][0]==(0 if f=='h' else 2)];b.append((round(sum(min(a[3],8) for a in L),1)+(12-len(L))*3,x0,len(L),[(a[1],a[2],a[3]) for a in L if a[3]>1.2]))
    b.sort();print(t,b[0])
print({r:[(c,v[0],v[2],v[3]) for (a,c),v in sorted(s5.cell.items()) if a==r and v[0] in LINES] for r in range(-24,-18)})
print({r:[(c,v[2],v[3]) for (a,c),v in sorted(g.cell.items()) if a==r] for r in range(0,4)})
def ly(j,q,Y):
  ax,p=LINES[j];z=np.zeros(AL[j].shape,bool);z[(int(p),slice(None)) if ax==0 else (slice(None),int(p))]=1;return Y+orient(z,q).any(1).argmax()
print([ly(v[0],v[1],v[3]) for k,v in g.cell.items() if v[0] in LINES],[(k,ly(v[0],v[1],v[3])) for k,v in s5.cell.items() if v[0] in LINES])
cols={}
for (r,c),v in s5.cell.items():
  if r<-14: cols.setdefault(c,[]).append(v[2])
print({c:int(np.median(v)) for c,v in sorted(cols.items())})
