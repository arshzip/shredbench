from PIL import Image, ImageDraw
import os, sys
d='/tmp/shredlab/L5/pieces'
fs=sorted(os.listdir(d))
start=int(sys.argv[1]); n=int(sys.argv[2]); cols=int(sys.argv[3]); sc=float(sys.argv[4])
sub=fs[start:start+n]
cell=int(100*sc)
rows=(len(sub)+cols-1)//cols
M=Image.new('RGB',(cols*cell,rows*(cell+12)),(120,160,120))
dr=ImageDraw.Draw(M)
for i,f in enumerate(sub):
    im=Image.open(os.path.join(d,f))
    im=im.resize((int(im.width*sc),int(im.height*sc)))
    x=(i%cols)*cell; y=(i//cols)*(cell+12)
    M.paste(im,(x,y),im)
    dr.text((x,y+cell),f"{start+i}",fill=(0,0,0))
M.save(sys.argv[5])
