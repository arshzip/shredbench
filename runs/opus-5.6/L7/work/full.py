from known import *
import cv2
Y00=-700
def page(xmax=1300,ymax=800):
  E=np.zeros((ymax-Y00,xmax-XO),np.float32);V=np.zeros_like(E)  # V valid known
  for (Yb,f),(R,xa,xb) in KN.items():
    F=FN[f];y=Yb-F.BL-Y00;w=min(E.shape[1],R.shape[1]);E[y:y+F.HF,:w]=np.maximum(E[y:y+F.HF,:w],R[:,:w])
  return E
def locate(j,E,thr=.9):
  out=[]
  for q in range(8):
    I=orient(INK[j],q).copy();A=orient(AL[j],q).astype(np.float32).copy()
    m=cv2.matchTemplate(E,I,cv2.TM_SQDIFF,mask=A)
    for _ in range(3):
      p=np.unravel_index(m.argmin(),m.shape);v=m[p]
      if v>thr:break
      out.append((round(float(v),2),q,int(p[1])+XO,int(p[0])+Y00));m[max(0,p[0]-1):p[0]+2,max(0,p[1]-1):p[1]+2]=99
  out.sort();return out
if __name__=='__main__':
  body();s=load('w6.pkl');setk(-582,'h','Notes from the Night Ferry',48,XO,1300);E=page()
  occ=np.zeros_like(E)
  for k,(j,q,X,Y,_) in s.cell.items():
    a=orient(AL[j],q);occ[Y-Y00:Y-Y00+a.shape[0],X-XO:X-XO+a.shape[1]]+=a
  U=[j for j in range(N) if HASINK[j] and not s.used[j]];print(len(U),'unused ink')
  hit=[]
  for j in U:
    r=locate(j,E)
    r2=[]
    for v,q,X,Y in r:
      a=orient(AL[j],q);o=(occ[Y-Y00:Y-Y00+a.shape[0],X-XO:X-XO+a.shape[1]]*a).sum()/a.sum();r2.append((v,q,X,Y,round(float(o),2)))
    if r2 and EI[j]>6: hit.append((j,round(float(EI[j]),1),r2[:4]))
  print(len(hit))
  for h in hit:
    if any(x[4]<.1 for x in h[2]): print(h[0],h[1],[x for x in h[2]])
  print([ (k,v[0]) for k,v in s.cell.items() if HASINK[v[0]] and kcost(s,*v[:4],[l for l in s.lines if l in KN]) >1])
