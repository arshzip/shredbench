import pickle,sys
from util import *
from posit import solve
st=sys.argv[1]; out=sys.argv[2]
cl,lk=pickle.load(open(st,'rb'))
ks=sorted(cl,key=lambda c:-len(cl[c]))
A=ks[int(sys.argv[3])]; B=ks[int(sys.argv[4])]; dr=int(sys.argv[5]); dc=int(sys.argv[6])
m=dict(cl[A]); 
for (r,c),i in cl[B].items():
    if (r+dr,c+dc) not in m: m[(r+dr,c+dc)]=i
if len(sys.argv)>7 and sys.argv[7]=='save':
    cl[A]=m; lk[A]=lk[A] or lk[B]; del cl[B]; pickle.dump((cl,lk),open(out,'wb')); print('saved',len(m))
else:
    P=solve(m); im=render([(i,x,y) for i,(x,y) in P.items()])
    sc=float(sys.argv[7]) if len(sys.argv)>7 else 0.6
    im=im.resize((int(im.width*sc),int(im.height*sc))); im.save(out); print(im.size)
