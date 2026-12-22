from beam import *
Asm.autoline=lambda s,rc:None
def rline(t,F,amp,x0frac=0,W=900):
  im=Image.new('L',(W,F.HF),0);ImageDraw.Draw(im).text((0,F.BL),t,font=F.f,fill=255,anchor='ls');return np.array(im).astype(np.float32)/255*amp
AMP={'b':.88,'g':.64,'h':.88}
def linefit(s,Yb,f,t,x0,verbose=1,x1=None):
  """per-piece residual vs rendering text t at x0"""
  F=FN[f];R=rline(t,F,AMP[f],W=1000);res=[]
  for k,(j,q,X,Y,_) in s.cell.items():
    if X<x0-12 or not(Y<Yb+F.HF-F.BL and Y+HW[j,q][0]>Yb-F.BL): continue
    if x1 and X>x1: continue
    y0=Yb-F.BL;I,A=s.compose([(j,q,X,Y)],(x0,y0,x0+1000,y0+F.HF));e=((I-R)**2*A).sum();res.append((X,k,j,round(float(e),2),round(float((R**2*A).sum()),1)))
  res.sort();return res
if __name__=='__main__':
  s=load('w3.pkl')
  T=[(-464,"The Marigold left the eastern pier at 11:42 with nineteen"),(-426,"passengers, two cyclists, and a crate of oranges nobody"),(-388,"took. The wind came from the north-west at roughly twelve"),(-388,"book. The wind came from the north-west at roughly twelve"),(-350,"knots, which the captain called friendly and the cook called a"),(-312,"nuisance for soup."),(-252,"Halfway across, the radar showed a small contact drifting"),(-214,"without lights. We slowed to four knots and found a rowing boat"),(-176,"tied to an empty buoy, its oars stowed neatly and a thermos still"),(-138,"warm on the bench. No one answered our calls. We logged the"),(-100,"position and reported it to the harbour office."),(-40,"Items recovered from the rowing boat:"),(20,"1. One thermos of sweet black tea"),(58,"2. A paperback atlas with page 88 folded"),(96,"3. A brass key stamped with the letters K-7"),(134,"4. Three coins, none of them local")]
  for Yb,t in T:
    best=None
    for x0 in (range(46,51) if Yb<20 else range(70,84)):
      r=linefit(s,Yb,'b',t,x0);sc=sum(min(a[3],8) for a in r)
      if best is None or sc<best[0]:best=(sc,x0,r)
    print(Yb,t[:30],'x0',best[1],round(best[0],1),len(best[2]),'bad:',[(a[1],a[2],a[3],a[4]) for a in best[2] if a[3]>1.2])
