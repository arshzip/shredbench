from common import *
from PIL import ImageDraw
import sys
def sheet(C,path,maxw=1500,gap=2):
    ims=[]
    for k,c in enumerate(C):
        xs=[p[2] for p in c]; ys=[p[3] for p in c]; x0,y0=min(xs),min(ys)
        W=(max(xs)-x0+1)*(63+gap); H=(max(ys)-y0+1)*(63+gap)
        M=Image.new('RGB',(W,H+12),(255,190,190)); d=ImageDraw.Draw(M)
        for f,o,x,y in c:
            M.paste(orient(load(f),*o),((x-x0)*(63+gap),12+(y-y0)*(63+gap)))
            d.text(((x-x0)*(63+gap)+40,12+(y-y0)*(63+gap)+52),str(fs.index(f)),fill=(255,0,0))
        d.text((1,0),'C%d'%k,fill=(0,0,255))
        ims.append(M)
    # shelf pack
    rows=[];cur=[];w=0
    for im in ims:
        if w+im.width>maxw and cur: rows.append(cur);cur=[];w=0
        cur.append(im); w+=im.width+8
    rows.append(cur)
    H=sum(max(i.height for i in r)+8 for r in rows)
    S=Image.new('RGB',(maxw,H),'white'); y=0
    for r in rows:
        x=0
        for im in r: S.paste(im,(x,y)); x+=im.width+8
        y+=max(i.height for i in r)+8
    S.save(path); return S.size
if __name__=='__main__':
    C=json.load(open(sys.argv[1])); print(sheet(C,sys.argv[2]))
