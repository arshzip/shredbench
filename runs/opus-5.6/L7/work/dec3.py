from dec2 import *
class Font2(Font):
  def __init__(s,name,size,amp,HF,BL):
    comp=[a+b for a in 'f' for b in 'abcdefghijklmnopqrstuvwxyz .,-;:']
    chars=list(CH)
    f=ImageFont.truetype(FD+name,size);s.f=f;s.HF=HF;s.BL=BL
    s.ch=chars+comp;s.adv=np.array([int(round(f.getlength(c))) for c in s.ch]);s.WM=s.adv.max()+1
    n=len(s.ch);G=np.zeros((n,HF,s.WM),np.float32);C=np.zeros_like(G)
    for k,c in enumerate(s.ch):
      im=Image.new('L',(s.WM+20,HF),0);ImageDraw.Draw(im).text((0,BL),c,font=f,fill=255,anchor='ls')
      a=np.array(im)[:,:s.WM].astype(np.float32)/255*amp
      a[:,s.adv[k]:]=0;G[k]=a;C[k][:,:s.adv[k]]=1
    s.GF=G.reshape(n,-1);s.CF=C.reshape(n,-1);s.G2=(G**2).reshape(n,-1)
    U,B=lm(CH);m=len(CH);ix={c:i for i,c in enumerate(CH)}
    first=np.array([ix[c[0]] for c in s.ch]);last=np.array([ix[c[-1]] for c in s.ch])
    inn=np.array([B[ix[c[0]],ix[c[1]]] if len(c)>1 else 0 for c in s.ch])
    s.U=(U[first]+inn).astype(np.float32);s.B=(B[last][:,first]+inn[None]).astype(np.float32)
LAM=.012
def one(I,A,F,b,lam=LAM):
  """returns score excluding out of band ink, string, x0"""
  r=costs(I,A,F,b)
  if r is None:return 0.,'',0
  c,rest=r;v,p=vit(c.astype(np.float32),F.adv,F.WM,I.shape[1],F.U,F.B,lam);p=p[::-1]
  return float(v),''.join(F.ch[g] for _,g in p),int(p[0][0]-F.adv[p[0][1]]-F.WM)
def band_ink(I,F,b):
  t=max(0,b-F.BL);u=max(0,b-F.BL+F.HF);return float((I[t:u]**2).sum())
def scan(i,F,orients=range(8)):
  """per orient dict b->(gain,str,x); gain = v - ink explained band"""
  out={};E=float((INK[i]**2).sum())
  for o in orients:
    I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
    for b in range(-F.HF+F.BL+1,I.shape[0]+F.BL):
      v,s,x=one(I,A,F,b);out[o,b]=(v-band_ink(I,F,b),s,x)
  return E,out
def best(E,out,pitch=None,topk=6):
  res=[]
  for (o,b),(g,s,x) in out.items():
    if s.strip()=='' : g=min(g,0)
    res.append((round(E+g,3),o,b,s,x,None))
    if pitch:
      q=out.get((o,b+pitch))
      if q: res.append((round(E+g+q[0],3),o,b,s,x,(q[1],q[2])))
  res.sort(key=lambda r:r[0]);return res[:topk]
F25=Font2('DejaVuSerif.ttf',25,.88,27,20)
