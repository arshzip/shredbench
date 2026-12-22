from known import *
g=load('g3.pkl');s5=load('w5.pkl')
gx={c:np.median([v[2] for (r,cc),v in g.cell.items() if cc==c and 1<=r<=3]) for c in range(-6,6)}
for rr in (range(-20,-18),range(-19,-15)):
  sx={}
  for (r,c),v in s5.cell.items():
    if r in rr: sx.setdefault(c,[]).append(v[2])
  sx={c:np.median(v) for c,v in sx.items()}
  o=[]
  for dc in range(4,26):
    d=[sx[c+dc]-gx[c] for c in gx if c+dc in sx]
    if len(d)>=6: m=np.median(d);o.append((round(float(np.abs(np.array(d)-m).mean()),2),dc,m,len(d)))
  o.sort();print(o[:5])
f=FN['h'].f;h=FN['g'].f
for t in ['Log of ','Notes from ','Notes of ','Log of the Night Ferry','A Log of ','Notes from the Night Ferry','Report of ','From ','Aboard ']:print(t,f.getlength(t))
for t in ['MV ','Ferry ','Marigold, 14 March','Aboard the ','M.V. ','Written aboard the ','The ','the ','Ship ']:print(t,h.getlength(t))
