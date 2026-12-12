import os,json,numpy as np
from PIL import Image
P='/tmp/shredlab/L3/pieces/'
allf=sorted(os.listdir(P))
def F(n): return next(f for f in allf if f.startswith(n))
rows=[
 None, # margin, solved below
 ['3bcf8c','234264','fb1851','3552ef','a9f976','e4243c','936c6e','2db362','b4f617','345856'],
 ['e3d9dc','4615f1','b55f5b','389f3e','d3ff6e','2336e2','b1bb90','bb7bf2','ec7047'],
 ['3ad7fe','323e0d','707c37','e14e3e','0b6781','c86cfb','437581','8d35d1','78963c'],
 ['5aab5d','fef0f2','b9aa92','c0b38f','1a4d2e','153ce7','acaddd','47752f','ab1fc9'],
 ['abe74a','63c93c','3698b9','a9ff0b','7dcb63','d7e2be','ea04c3','6467e8','d36b5e'],
 ['dd23c1','53f814','74675b','cbea59','eb1996','7cf80a','b2ad93'],
 ['_','5ec7b2','280b45','c505af','c3e22d','3a3f62','c83017'],
 ['6384e5','6b6b81','a4328c','5915c7','3f9200','d3b091','8ce431','796726','db26ab'],
 ['a27620','22bdb3','446655','52bab9','754bfd','e89438','bd93dc'],
]
def g(f): return np.array(Image.open(P+f).convert('L')).astype(float)
margin=['0625a6','088203','245f2a','350563','a08b74','a9217c','d3f74b']
import itertools
# assign margin pieces to title columns 0..6 by bottom vs top match
from itertools import permutations
T=[g(F(n))[0] for n in rows[1]]
Bm=[g(F(n))[-1] for n in margin]
C=np.array([[np.abs(b-t).mean() for t in T] for b in Bm])
best=min(permutations(range(7)),key=lambda p:sum(C[i,p[i]] for i in range(7)))
mrow=['_']*7
for i in range(7): mrow[best[i]]=margin[i]
print('margin',mrow, sum(C[i,best[i]] for i in range(7)))
rows[0]=mrow
used=set(n for r in rows for n in r if n!='_')
blanks=[f for f in allf if f[:6] not in used]
print(len(used),len(blanks))
sol={'pieces':{},'discard':[]}
bi=iter(blanks)
for r in range(10):
  row=rows[r]+['_']*(10-len(rows[r]))
  for c,n in enumerate(row):
    f=F(n) if n!='_' else next(bi)
    sol['pieces'][f]={'rot':0,'flip':False,'x':100*c,'y':101*r}
assert len(sol['pieces'])==100
json.dump(sol,open('/tmp/shredlab/L3/out/solution.json','w'),indent=1)
canvas=Image.new('RGB',(1000,1010),'white')
for f,p in sol['pieces'].items():
  canvas.paste(Image.open(P+f).convert('RGB'),(p['x'],p['y']))
canvas.save('/tmp/shredlab/L3/out/reconstruction.png')
