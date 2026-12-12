import pickle,numpy as np,sys
from PIL import Image
P=pickle.load(open('/tmp/shredlab/L7/out/P.pkl','rb'))
def ink(a):
  m=a[:,:,3]>127; return (a[:,:,:3].mean(2)[m]<128).mean()
fs=sorted(P,key=lambda f:-ink(P[f]))
start=int(sys.argv[1]); n=int(sys.argv[2]); out=sys.argv[3]
sel=fs[start:start+n]; C=20; S=30
R=(len(sel)+C-1)//C
M=Image.new('RGB',(C*S,R*S),(255,0,255))
for i,f in enumerate(sel):
  a=P[f]; im=Image.fromarray(a.astype(np.uint8),'RGBA')
  M.paste(im,( (i%C)*S,(i//C)*S),im)
M=M.resize((C*S*2,R*S*2),Image.NEAREST); M.save(out)
