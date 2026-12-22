from dec3 import *
class FontJ:
  """jitter + no-liga variants wrapper"""
  def __init__(s,F):
    s.F=F;n=len(F.ch);HF,WM=F.HF,F.WM+1
    base=[(k,0) for k in range(n)]+[(k,-1) for k in range(n)]+[(k,1) for k in range(n)]
    amp=F.GF.max();fe=['-liga']
    G=[];C=[];adv=[];ch=[];pen=[]
    for v in(0,-1,1):
      for k in range(n):
        a=np.zeros((HF,WM),np.float32);a[:,:F.WM]=F.GF[k].reshape(HF,F.WM);G.append(a);w=F.adv[k]+v;adv.append(w);c=np.zeros_like(a);c[:,:w]=1;a[:,w:]=0;C.append(c);ch.append(F.ch[k]);pen.append(.1*abs(v))
    # second no-liga
    base=[k for k in range(n) if F.ch[k] in('fi','fl','ff')]
    im_idx=[]
    for k in base:
      im=Image.new('L',(WM+20,HF),0);ImageDraw.Draw(im).text((0,F.BL),F.ch[k],font=F.f,fill=255,anchor='ls',features=fe)
      a=np.array(im)[:,:WM].astype(np.float32)/255*amp;G.append(a);w=int(round(F.f.getlength(F.ch[k],features=fe)));a[:,w:]=0;adv.append(w);c=np.zeros_like(a);c[:,:w]=1;C.append(c);ch.append(F.ch[k]);pen.append(.0);im_idx.append(k)
    s.ch=ch;s.adv=np.array(adv);s.HF=HF;s.BL=F.BL;s.WM=WM;m=len(ch)
    s.GF=np.array(G).reshape(m,-1);s.CF=np.array(C).reshape(m,-1);s.G2=s.GF**2
    ix=np.r_[np.arange(n),np.arange(n),np.arange(n),im_idx].astype(int)
    s.U=(F.U[ix]+np.array(pen)/LAM).astype(np.float32);s.B=(F.B[ix][:,ix]+np.array(pen)[None]/LAM).astype(np.float32)
def full(i,F,FJ,topk=12,orients=range(8)):
  E,out=scan(i,F,orients);r=best(E,out,None,topk);res=[]
  for t in r:
    o,b=t[1:3];I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
    v,s,x=one(I,A,FJ,b);res.append((round(min(t[0],E+v-band_ink(I,F,b)),3),o,b,s,x) if E+v-band_ink(I,F,b)<t[0]-.0 else t[:5])
  res.sort(key=lambda r:r[0]);return res
