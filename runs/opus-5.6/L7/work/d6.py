from hyp2 import *
from w9 import known2
known2();s=load('w9.pkl');print({k:v for k,v in s.cell.items() if k[0]>=10})
for t in ["The oranges, finally, were given to the crew."]:
  R=np.zeros((T25.HF+60,900),np.float32);R[30:30+T25.HF,:]=rline(t,T25,.88,W=900)
  for j in range(N):
    if s.used[j] or not HASINK[j] or EI[j]<1.5:continue
    for q in range(8):
      I=orient(INK[j],q).copy();A=orient(AL[j],q).astype(np.float32).copy();m=cv2.matchTemplate(R[:,540:640],I,cv2.TM_SQDIFF,mask=A)
      p=np.unravel_index(m.argmin(),m.shape)
      if m[p]<.5: print(j,q,'x',p[1]+588,'y',p[0]-30+232-T25.BL,round(float(m[p]),2),round(float(EI[j]),1))
