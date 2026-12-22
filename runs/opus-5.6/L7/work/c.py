from load import *
W=14;H=8;S=8
im=Image.new('RGB',(W*36*S//2,H*36*S//2),(90,0,90))
for i in range(W*H):
  p=P[i+300].copy(); q=Image.fromarray(p).resize((p.shape[1]*4,p.shape[0]*4),0)
  im.paste(q,((i%W)*144,(i//W)*144),q)
im.save('c.png')
# within-piece gradient test on blanks
g=[];n=[]
for p in P:
  a=p[...,3]>0;v=p[...,:3].astype(float).mean(2)
  if v[a].std()>9 or v[a].min()<200: continue
  ys,xs=np.nonzero(a);X=np.c_[ys-ys.mean(),xs-xs.mean(),np.ones(len(ys))]
  c,res,_,_=np.linalg.lstsq(X,v[a],rcond=None);r=v[a]-X@c
  cov=np.linalg.inv(X.T@X)*r.var()
  g.append(c[:2]);n.append(np.sqrt(np.diag(cov))[:2])
g=np.array(g);n=np.array(n);print(len(g),'grad rms',np.sqrt((g**2).mean(0)),'expected noise',np.sqrt((n**2).mean(0)))
