import json
from PIL import Image, ImageOps
S=json.load(open('/tmp/shredlab/L5/out/solution.json'))
ims={}
W=H=0
for f,v in S['pieces'].items():
    im=Image.open('/tmp/shredlab/L5/pieces/'+f).rotate(v['rot'],expand=True)
    if v['flip']: im=ImageOps.mirror(im)
    ims[f]=im; W=max(W,v['x']+im.width); H=max(H,v['y']+im.height)
can=Image.new('RGBA',(W,H),(255,255,255,255))
for f,v in S['pieces'].items(): can.alpha_composite(ims[f],(v['x'],v['y']))
can.convert('RGB').save('/tmp/shredlab/L5/out/reconstruction.png'); print(W,H)
