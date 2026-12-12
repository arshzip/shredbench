import sys; from PIL import Image, ImageOps
order=sys.argv[2].split(',')
ims=[]
for t in order:
    f=t.rstrip('F'); im=Image.open('pieces/'+[x for x in __import__('os').listdir('pieces') if x.startswith(f)][0])
    if t.endswith('F'): im=ImageOps.mirror(im)
    ims.append(im)
gap=int(sys.argv[3]) if len(sys.argv)>3 else 0
W=sum(i.size[0]+gap for i in ims)
m=Image.new('RGB',(W,1010),'red'); x=0
for i in ims: m.paste(i,(x,0)); x+=i.size[0]+gap
m.save(sys.argv[1])
