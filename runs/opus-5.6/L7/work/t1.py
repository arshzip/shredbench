from dec import *
F=Font('DejaVuSerif.ttf',25,.88);print(list(zip(F.ch,F.fadv))[:30])
import time;t=time.time()
c=[i for i in range(N) if (INK[i]>.5).sum()>=30][:12]
for i in c:
  print(i,(INK[i]**2).sum().round(2),max(INK[i].ravel()),[(round(float(r[0]),2),)+r[1:] for r in decode(i,F)])
print(time.time()-t)
