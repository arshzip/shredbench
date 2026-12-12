from common import *
from PIL import ImageDraw
import sys
def montage(items,path,cols=8,scale=2):
    # items: list of (label, image)
    cw=64*scale+10; ch=64*scale+22
    rows=(len(items)+cols-1)//cols
    M=Image.new('RGB',(cols*cw,rows*ch),(255,0,0))
    d=ImageDraw.Draw(M)
    for i,(lab,im) in enumerate(items):
        x=(i%cols)*cw; y=(i//cols)*ch
        M.paste(im.resize((im.width*scale,im.height*scale)),(x+2,y+18))
        d.text((x+2,y+2),str(lab),fill=(255,255,255))
    M.save(path)
