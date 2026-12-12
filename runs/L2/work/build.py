import json, os
from PIL import Image, ImageOps
order="0209eda3ad af9452740f 0ac615acb8 711d15def7 dcfce3fdd8 737a4def18 d04f110cea e72527e4fe ac26c01be1 5663ecfabb 8fb97ab12c b27159d85a 05f14438b8 9c80d4a415 70dfd44da3 4b35640593 4055dc458c fb6e76de58 8ba47cc2ca af5843bcea 159a34ba08 f2f0dad443 b33d26d55b f2caadf912 4ceae0bc4e 0d589f3e24 7388a39eac c7e300385f e4dadd4a42 fb88203ef5".split()
assert len(set(order))==30 and set(o+'.png' for o in order)==set(os.listdir('pieces'))
sol={"pieces":{},"discard":[]}; x=0
for o in order:
    f=o+'.png'; w=Image.open('pieces/'+f).size[0]
    sol["pieces"][f]={"rot":0,"flip":False,"x":x,"y":0}; x+=w
json.dump(sol,open('out/solution.json','w'),indent=1)
W=max(v['x']+Image.open('pieces/'+k).size[0] for k,v in sol['pieces'].items())
can=Image.new('RGB',(W,1010),(255,255,255))
for k,v in sol['pieces'].items():
    im=Image.open('pieces/'+k).rotate(v['rot'],expand=True)
    if v['flip']: im=ImageOps.mirror(im)
    can.paste(im,(v['x'],v['y']))
can.save('out/reconstruction.png'); print(W)
