from chk import *
s=load('w12.pkl')
E=np.zeros((90,300),np.float32);E[44:46,100:200]=.37
for j in range(N):
  if EI[j]<.8 or EI[j]>9: continue
  for q in range(4):
    I=orient(INK[j],q).copy();A=orient(AL[j],q).astype(np.float32).copy();m=cv2.matchTemplate(E,I,cv2.TM_SQDIFF,mask=A);p=np.unravel_index(m.argmin(),m.shape)
    if m[p]<.45:
      x=p[1];w=A.shape[1]
      if x+3<98 or x+w-4>202: print(j,q,'x0',x-100,'x1',x+w-200,round(float(m[p]),2),'used',[k for k,v in s.cell.items() if v[0]==j],round(float(EI[j]),1))
print('lines unused',[j for j in LINES if not s.used[j]])
print(sorted((k[1],v[0],round(v[4],1)) for k,v in s.cell.items() if v[0] in LINES))
