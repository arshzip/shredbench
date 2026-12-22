from sa import *
import out
s=load('final.pkl');s.lim=None;lines3(s);n=0
for rnd in range(2):
  for c in range(20,36):
    k=(-21,c);cur=s.cell.get(k)
    if cur and cur[0] in LINES: continue
    s.used[:]=True
    for j in LINES: s.used[j]=False
    for v in s.cell.values(): s.used[v[0]]=True
    o=s.shape(k,top=60);best=None
    for sc,j,q,X,Y in o:
      j,q,X,Y=int(j),int(q),int(X),int(Y)
      if cont(s,j,q,X,Y)>0 and sc>-22: best=(j,q,X,Y,sc);break
    print(k,cur and cur[0],[tuple(round(float(z)) for z in x[:2]) for x in o[:3]],best)
    if best: s.cell[k]=best;n+=1
s.used[:]=False
for v in s.cell.values(): s.used[v[0]]=True
assert len({v[0] for v in s.cell.values()})==len(s.cell)
save(s,'final2.pkl');out.write(s,(-40,-720,1010,1230))
import json
d=json.load(open('solution.json'));assert set(d['pieces'])|set(d['discard'])==set(names) and not set(d['pieces'])&set(d['discard'])
print(n,min(v['x'] for v in d['pieces'].values()),min(v['y'] for v in d['pieces'].values()))
strong=sum(1 for k in s.cell if cell_local(s,k)>14);print('strongly supported',strong,'ink placed',sum(1 for v in s.cell.values() if HASINK[v[0]]))
