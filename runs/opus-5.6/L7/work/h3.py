from pair import *
R=pickle.load(open('r2.pkl','rb'))
B40=Font2('DejaVuSerif-Bold.ttf',40,.88,42,31)
KB=np.array([k for k,c in enumerate(B40.ch) if len(c)==1 and (c.isalnum() or c in " ,.&-'")])
H=[(i,h) for i,r in R.items() if 'h' in r and r['h'][0][0]<r['b'][0][0]-.3 and r['h'][0][0]<3 for h in r['h'] if h[0]<r['h'][0][0]+.3]
nodes=[];
for i,h in H:
  o,b=h[1:3];I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
  c,rest=costs(I,A,B40,b);c=c.astype(np.float32)[:,KB]
  M=minmarg(c,B40.adv[KB],B40.WM,I.shape[1],B40.U[KB],B40.B[KB][:,KB],.02)
  r,l=edges(i,o);nodes.append((i,o,b,h[3],M,M.min(),med(r),med(l),r[0]-b,r[0]+r[1]-b,l[0]-b,l[0]+l[1]-b,h[0]))
adv=B40.adv[KB];U=.02*B40.U[KB]
