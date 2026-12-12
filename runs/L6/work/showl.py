import pickle,sys
from util import *
from posit import solve
cl=pickle.load(open(sys.argv[1],'rb'))
keys=sorted(cl,key=lambda c:-len(cl[c]))
sel=[keys[int(x)] for x in sys.argv[3].split(',')]
ims=[]
for c in sel:
    P=solve(cl[c]); ims.append(render([(i,x,y) for i,(x,y) in P.items()]))
W=max(i.width for i in ims); H=sum(i.height+10 for i in ims)
M=Image.new('RGB',(W,H),(128,128,128)); y=0
for i in ims: M.paste(i,(0,y)); y+=i.height+10
sc=float(sys.argv[4]) if len(sys.argv)>4 else 1
M=M.resize((int(M.width*sc),int(M.height*sc))); M.save(sys.argv[2]); print(M.size)
