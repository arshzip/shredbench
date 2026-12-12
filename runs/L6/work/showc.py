import pickle,sys
from util import *
F=pickle.load(open('/tmp/shredlab/L6/out/feats.pkl','rb'))
cl=pickle.load(open(sys.argv[1],'rb'))
ids=[int(x) for x in sys.argv[3].split(',')]
ims=[]
for k in ids:
    cell,pos=cl[k][:2]
    pl=[(i,pos[i][0]-F[i]['C']['TL'][0],pos[i][1]-F[i]['C']['TL'][1]) for i in cell.values()]
    ims.append(render(pl,bg=(255,0,255)))
W=max(i.width for i in ims); H=sum(i.height+10 for i in ims)
M=Image.new('RGB',(W,H),(128,128,128)); y=0
for i in ims: M.paste(i,(0,y)); y+=i.height+10
sc=float(sys.argv[4]) if len(sys.argv)>4 else 1
M=M.resize((int(M.width*sc),int(M.height*sc))); M.save(sys.argv[2]); print(M.size)
