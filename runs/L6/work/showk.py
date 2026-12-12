import pickle,sys
from util import *
from posit import solve
cl=pickle.load(open(sys.argv[1],'rb'))
ims=[]
for k in [int(x) for x in sys.argv[3].split(',')]:
    P=solve(cl[k]); ims.append(render([(i,x,y) for i,(x,y) in P.items()],bg=(255,255,255)))
sc=float(sys.argv[4])
x=0;H=max(i.height for i in ims);W=sum(i.width+10 for i in ims)
M=Image.new('RGB',(W,H),(90,90,90))
for im in ims: M.paste(im,(x,0)); x+=im.width+10
M=M.resize((int(W*sc),int(H*sc))); M.save(sys.argv[2]); print(M.size)
