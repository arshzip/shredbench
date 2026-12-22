import glob,sys
from PIL import Image
fs=sorted(glob.glob('../pieces/*'))
S=62
for k in range(1):
    W=Image.new('RGB',(24*S,16*S),(255,0,255))
    for i,f in enumerate(fs[k*384:(k+1)*384]):
        im=Image.open(f);W.paste(im,(i%24*S+2,i//24*S+2),im)
    W.save(f'm{k}.png')
im=[Image.open(f) for f in fs[:12]]
W=Image.new('RGB',(4*250,3*250),(255,0,255))
for i,x in enumerate(im):
    x=x.resize((x.width*4,x.height*4),0);W.paste(x,(i%4*250,i//4*250),x)
W.save('z.png')
