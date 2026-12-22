from hyp2 import *
import known,w9
from w9 import known2 as _k2
class RF: HF=12;BL=6
FN['r']=RF()
TB['r']=np.full((N,8,110),99.,np.float32)
for i in range(N):
  if not RS[i]: TB['r'][i]=0
RX=[48,860]
for i in range(N):
  if RS[i]: RS[i]['r']=np.full((8,110),99.,np.float32)
def kcost(s,j,q,X,Y,ln):
  H,W=HW[j,q];A=orient(AL[j],q);hasr=any(l[1]=='r' for l in ln)
  I=orient(INK[j],q) if (j not in LINES or hasr) else np.zeros(A.shape,np.float32);exp=np.zeros((H,W),np.float32)
  for Yb,f in ln:
    k=KN.get((Yb,f))
    if k is None: return None
    R,xa,xb=k
    if X+3<xa or X+W-3>xb: return None
    F=FN[f];y0=Yb-F.BL
    for y in range(max(Y,y0),min(Y+H,y0+F.HF)): exp[y-Y]=np.maximum(exp[y-Y],R[y-y0,X-XO:X-XO+W])
  return float((((I-exp)**2)*A).sum())
known.kcost=kcost
import snap,full
snap.kcost=kcost;full.kcost=kcost
_cc=Asm.content
def content3(s,rc,cands,verbose=False):
  t=np.array(_cc(s,rc,cands),float)
  for n,(sc,j,q,X,Y) in enumerate(cands):
    j,q,X,Y=int(j),int(q),int(X),int(Y);H,W=HW[j,q]
    if j in LINES:
      ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
      if any(l[1]=='r' for l in ln):
        v=kcost(s,j,q,X,Y,ln)
        if v is not None: t[n]=6-(v/LAMB if v>.5 else 0)
      else: t[n]=-30
  return t
Asm.content=content3
# old decode must ignore rule lines
_o=known._old
def old2(s,rc,c):
  sv=s.lines;s.lines=[l for l in sv if l[1]!='r'];r=_o(s,rc,c);s.lines=sv;return r
known._old=old2
_rt=rowtext
def texts(s):
  for l in sorted(s.lines):
    if l[1]!='r':print('  ',l,repr(rowtext(s,*l)))
def known3():
  _k2()
  R=np.zeros((12,1500),np.float32);R[6:8,48-XO:RX[1]-XO]=.37;KN[(-524,'r')]=(R,XO,RX[1])
  setk(232,'b',"The oranges, finally, were given to the crew.",48,XO,1300)
def lines3(s): s.lines=[(y,f) for (y,f) in KN]
def spur(s):
  """remove ink pieces outside lines and rule pieces outside rule"""
  b=[]
  for k,(j,q,X,Y,_) in list(s.cell.items()):
    H=HW[j,q][0];ln=[l for l in s.lines if l[0]-FN[l[1]].BL<Y+H-3 and l[0]-FN[l[1]].BL+FN[l[1]].HF>Y+3]
    v=kcost(s,j,q,X,Y,ln) if ln else None
    if (HASINK[j] and not ln) or (j in LINES and not any(l[1]=='r' for l in ln)) or (v is not None and v>1.3): b.append((k,j,v));s.remove(k)
  print('spur',b)
