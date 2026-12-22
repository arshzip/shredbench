from feat import *
from PIL import ImageFont,ImageDraw
import string,sys
FD='/tmp/shredlab/L7/out/lib/matplotlib/mpl-data/fonts/ttf/'
CH=string.ascii_letters+string.digits+" .,;:'\"-()!?&/%$—–’‘“”·•+=#"
class Font:
  def __init__(s,name,size,amp,HF=34,BL=25,chars=CH):
    f=ImageFont.truetype(FD+name,size);s.f=f;s.ch=chars;s.HF=HF;s.BL=BL
    s.adv=np.array([int(round(f.getlength(c))) for c in chars]);s.WM=s.adv.max()+1
    s.fadv=[f.getlength(c) for c in chars]
    G=np.zeros((len(chars),HF,s.WM),np.float32);C=np.zeros((len(chars),HF,s.WM),np.float32)
    for k,c in enumerate(chars):
      im=Image.new('L',(s.WM+20,HF),0);ImageDraw.Draw(im).text((0,BL),c,font=f,fill=255,anchor='ls')
      a=np.array(im)[:,:s.WM].astype(np.float32)/255*amp
      a[:,s.adv[k]:]=0;G[k]=a;C[k][:,:s.adv[k]]=1
    s.G=G;s.C=C;s.GF=G.reshape(len(chars),-1);s.CF=C.reshape(len(chars),-1);s.G2=(G**2).reshape(len(chars),-1)
def costs(I,A,F,b):
  """b: baseline row; returns cost[x,g] pen x from -WM+1..W-1"""
  H,W=I.shape;HF,WM=F.HF,F.WM
  S=np.zeros((HF,W+2*WM),np.float32);M=np.zeros_like(S)
  t=b-F.BL
  r0,r1=max(0,t),min(H,t+HF)
  if r1<=r0: return None
  S[r0-t:r1-t,WM:WM+W]=I[r0:r1];M[r0-t:r1-t,WM:WM+W]=A[r0:r1]
  S*=M
  sw=np.lib.stride_tricks.sliding_window_view
  X=sw(S,(HF,WM))[0].reshape(-1,HF*WM);Y=sw(M,(HF,WM))[0].reshape(-1,HF*WM)
  # columns starting x = -WM .. W
  out=(X*X)@F.CF.T-2*X@F.GF.T+Y@F.G2.T
  # out-of-band ink cost
  rest=(I[:r0]**2).sum()+(I[r1:]**2).sum()
  return out,rest
def viterbi(I,A,F,b,pen=0.02,LM=None):
  r=costs(I,A,F,b)
  if r is None:return 1e9,'',0
  c,rest=r;H,W=I.shape;WM=F.WM
  n=c.shape[0] # x index i => pen x=i-WM
  D=np.full(n+WM+1,1e9);bk=np.zeros(n+WM+1,int)
  D[:WM+1]=0;bk[:]=-1  # start anywhere at or before x=0 (skip free)
  for i in range(1,WM+W): 
    v=D[i]+c[i]+pen
    if D[i]>=1e8: continue
    e=i+F.adv
    for g in range(len(e)):
      if e[g]<=WM: continue
      j=min(e[g],n+WM)
      if v[g]<D[j]: D[j]=v[g];bk[j]=i*1000+g
  ends=np.arange(WM+W,n+WM+1);j=ends[D[ends].argmin()];tot=D[j]+rest
  s=[];
  while j>WM and bk[j]>=0:
    g=bk[j]%1000;j=bk[j]//1000;s.append(F.ch[g]);
  return tot,''.join(s[::-1]),j-WM
def decode(i,F,topk=4,orients=range(8)):
  res=[]
  for o in orients:
    I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
    for b in range(-8,I.shape[0]+25):
      # quick
      t,s,x=viterbi(I,A,F,b);res.append((t,o,b,s,x))
  res.sort();return res[:topk]
