from PIL import Image, ImageOps
import json
order=['4d3291af72.png','f43ca86c61.png','63cecd9e07.png','a7a056e864.png','cac2358b48.png','2fe782d52e.png']
sol={"pieces":{},"discard":[]};x=0
for f in order:
    w=Image.open('../pieces/'+f).size[0]
    sol["pieces"][f]={"rot":0,"flip":False,"x":x,"y":0};x+=w
json.dump(sol,open('solution.json','w'),indent=1)
W=max(p["x"]+Image.open('../pieces/'+f).size[0] for f,p in sol["pieces"].items())
page=Image.new('RGB',(W,1010),'white')
for f,p in sol["pieces"].items():
    im=Image.open('../pieces/'+f).rotate(p["rot"],expand=True)
    if p["flip"]: im=ImageOps.mirror(im)
    page.paste(im,(p["x"],p["y"]))
page.save('reconstruction.png');print(W)
