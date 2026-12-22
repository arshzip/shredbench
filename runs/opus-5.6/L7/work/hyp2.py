from snap import *
class H:
  def __init__(h,s):
    h.s=s;h.cx,h.ry=grid(s);h.cols=np.array([np.median([x for a,x in v]) for c,v in h.cx.items()])
  def rowy(h,X):
    """row top ys near X"""
    out=[]
    for r,v in h.ry.items():
      v=sorted(v,key=lambda t:abs(t[0]-(X-16)/25-1))[:4];out.append(np.median([y for c,y in v]))
    return np.array(out)
  def score(h,Yb,f,x0,t,pre,tail=0):
    s=h.s;F=FN[f];xa=x0+int(F.f.getlength(pre));xb=x0+int(F.f.getlength(t))+3-tail;R=rline(t,F,AMP[f],W=1100);E=np.zeros((F.HF+70,1200),np.float32);E[35:35+F.HF,:1100]=R
    cov=np.zeros_like(E);hits=[]
    for k,(j,q,X,Y,_) in s.cell.items():
      y=Y-(Yb-F.BL)+35;x=X-x0
      if 0<=y<E.shape[0]-36 and 0<=x<1160: a=orient(AL[j],q);cov[y:y+a.shape[0],x:x+a.shape[1]]=np.maximum(cov[y:y+a.shape[0],x:x+a.shape[1]],a)
    c=[]
    a,b=max(0,xa-x0-10),min(1200,xb-x0+14)
    for j in range(N):
      if s.used[j] or not HASINK[j] or EI[j]<5 or f not in RS[j] or RS[j][f].min()>Smin[j]+.4: continue
      for q in range(8):
        if RS[j][f][q].min()>Smin[j]+.6: continue
        I=orient(INK[j],q).copy();A=orient(AL[j],q).astype(np.float32).copy()
        if b-a<A.shape[1]+1: continue
        m=cv2.matchTemplate(E[:,a:b],I,cv2.TM_SQDIFF,mask=A)
        for p in np.argwhere(m<.6):
          X=int(p[1])+a+x0;Y=int(p[0])-35+Yb-F.BL
          if np.abs(h.cols-X).min()>7 and X<h.cols.max()+10: continue
          if np.abs(h.rowy(X)-Y).min()>7 and Y<230: continue
          c.append((float(m[tuple(p)])-.02*EI[j],j,q,X,Y,A))
    c.sort(key=lambda t:t[0]);us=set()
    for v,j,q,X,Y,A in c:
      if j in us: continue
      y=Y-(Yb-F.BL)+35;x=X-x0;sl=cov[y:y+A.shape[0],x:x+A.shape[1]]
      if (sl*A).sum()>3: continue
      us.add(j);sl[:]=np.maximum(sl,A);hits.append((X,Y,j,q,round(float(EI[j]))))
    e=E[:,xa-x0:xb-x0]**2;cc=cov[:,xa-x0:xb-x0];hits.sort()
    return round(float((e*cc).sum()/max(e.sum(),1)),3),hits
  def go(h,Yb,f,x0,pre,opts,post='',n=5):
    r=[]
    for o in opts:
      c,hh=h.score(Yb,f,x0,pre+o+post,pre,int(FN[f].f.getlength(post)));r.append((c,o,hh))
    r.sort(key=lambda t:-t[0])
    for x in r[:n]:print(Yb,x[0],repr(x[1]),[(a[0],a[1],a[2],a[4]) for a in x[2]])
if __name__=='__main__':
  s=load('w7.pkl');h=H(s)
  h.go(-537,'g',48,"Crossing lo",["g, vessel","g, the vessel","g of vessel"]," Marigold, 14 March")
  h.go(-388,'b',48,"claim. The wind came from the north-west at roughly t",["welve","hree","hirteen","en","wenty","hirty"])
  h.go(-350,'b',48,"knots, which the captain called friendly and the cook c",["alled a","onsidered a","alled","alled it a"])
  h.go(194,'b',48,"We arrived at the western terminal at 02:15, forty minutes",[" late. The"," late."," late, and the", " behind", " after"," late. All the"," late. The oranges"," late, the"])
