from hyp2 import *
s=load('w7.pkl');h=H(s)
E=np.zeros((97,1200),np.float32);F=T25;E[35:35+F.HF,:1100]=rline("knots, which the captain called friendly and the cook called a",F,.88,W=1100)
for j in (784,350,1253,92,1478):
  for v in (locate.__wrapped__(j,E) if hasattr(locate,'__wrapped__') else []): print(v)
  for q in range(8):
    I=orient(INK[j],q).copy();A=orient(AL[j],q).astype(np.float32).copy();m=cv2.matchTemplate(E,I,cv2.TM_SQDIFF,mask=A)
    for p in np.argwhere(m<.4)[:4]:print(j,q,'x',p[1]+48,'y',p[0]-35-350-F.BL,round(float(m[tuple(p)]),2),AL[j].shape)
print([(k,v[2],v[3],v[0]) for k,v in sorted(s.cell.items()) if k[1]>=28 and -18<=k[0]<=-12])
h.go(194,'b',48,"We arrived at the western terminal at 02:15, forty minutes ",["late.","late","late,","behind","after"])
h.go(232,'b',48,"The oranges, finally ",["were","all","was","ripe, were","peeled,","opened,","sold,","owned,","loved, were","freed, were","found,","unpacked, were","sorted, were","and","thawed,","wanted,"],' given to the crew')
h.go(232,'b',48,"The oranges, finally claimed, were given to the cr",["ew","ew,","ew.","ew, who","ew for"])
