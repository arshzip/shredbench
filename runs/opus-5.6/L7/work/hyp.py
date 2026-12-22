from snap import *
def hyp(s,Yb,f,x0,t,xa,xb=None,verbose=0,ex=()):
  """coverage of ink for text region [xa,xb] by unused/placed pieces"""
  F=FN[f];R=rline(t,F,AMP[f],W=1100);xb=xb or x0+int(F.f.getlength(t))+3
  E=np.zeros((F.HF+70,1100),np.float32);E[35:35+F.HF]=R
  cov=np.zeros_like(E);hits=[]
  for j in np.argsort(-EI):
    if EI[j]<7: break
    if not HASINK[j] or j in ex: continue
    if s.used[j]: continue
    if RS[j].get(f) is None: continue
    if RS[j][f].min()>Smin[j]+.3: continue
    best=(9,)
    for q in range(8):
      if RS[j][f][q].min()>Smin[j]+.5: continue
      I=orient(INK[j],q).copy();A=orient(AL[j],q).astype(np.float32).copy();a=max(0,xa-x0-10);b=min(1100,xb-x0+14)
      if b-a<A.shape[1]+1: continue
      m=cv2.matchTemplate(E[:,a:b],I,cv2.TM_SQDIFF,mask=A)
      for _ in range(3):
        p=np.unravel_index(m.argmin(),m.shape);v=m[p]
        if v>.7: break
        sl=cov[p[0]:p[0]+A.shape[0],a+p[1]:a+p[1]+A.shape[1]]
        if (sl*A).sum()<6 and v<best[0]: best=(float(v),q,p[0],a+p[1],A)
        m[max(0,p[0]-1):p[0]+2,max(0,p[1]-1):p[1]+2]=99
    if best[0]<.7:
      v,q,y,x,A=best;cov[y:y+A.shape[0],x:x+A.shape[1]]=np.maximum(cov[y:y+A.shape[0],x:x+A.shape[1]],A);hits.append((int(j),int(x+x0),round(v,2),round(float(EI[j]))))
  # include placed
  for k,(j,q,X,Y,_) in s.cell.items():
    y=Y-(Yb-F.BL)+35;x=X-x0
    if 0<=y<E.shape[0]-36 and 0<=x<1060: a=orient(AL[j],q);cov[y:y+a.shape[0],x:x+a.shape[1]]=np.maximum(cov[y:y+a.shape[0],x:x+a.shape[1]],a)
  a,b=xa-x0,xb-x0;e=E[:,a:b]**2;return round(float((e*cov[:,a:b]).sum()/max(e.sum(),1)),3),sorted(hits,key=lambda h:h[1])
if __name__=='__main__':
  s=load('w7.pkl')
  def go(Yb,f,x0,pre,opts,post='',back=0):
    xa=x0+int(FN[f].f.getlength(pre))-back;r=[]
    for o in opts: c,h=hyp(s,Yb,f,x0,pre+o+post,xa,x0+int(FN[f].f.getlength(pre+o))+3);r.append((c,o,h))
    r.sort(reverse=True)
    for x in r[:5]:print(Yb,x)
  go(-388,'b',48,"claim. The wind came from the north-west at roughly t",["welve","hree","hirteen","en","wenty","hirty","hree or four","wo","he"])
  go(-350,'b',48,"knots, which the captain called friendly and the cook c",["alled a","onsidered a","alled","laimed was a","onsidered","ursed as a","alled it a"])
  go(-537,'g',48,"Crossing lo",["g of the MV","g, motor vessel","g of the ferry","g of the","g for the MV","g, night ferry","g of the MF"]," Marigold, 14 March")
  go(-537,'g',48,"",["Crossing log of the MV Marigold, 14 March 2026"])
  go(194,'b',48,"We arrived at the western terminal at 02:15, forty minutes",[" late. The"," late."," late, and the", " behind", " after"," late. All the"," late. The oranges"])
