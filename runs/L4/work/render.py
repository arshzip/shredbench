from common import *
import sys
def render(cluster,path,gap=2,label=True):
    from PIL import ImageDraw
    xs=[c[2] for c in cluster]; ys=[c[3] for c in cluster]
    x0,y0=min(xs),min(ys)
    W=(max(xs)-x0+1)*(64+gap); H=(max(ys)-y0+1)*(64+gap)
    M=Image.new('RGB',(W,H),(255,200,200)); d=ImageDraw.Draw(M)
    for f,o,x,y in cluster:
        im=orient(load(f),*o); M.paste(im,((x-x0)*(64+gap),(y-y0)*(64+gap)))
        if label: d.text(((x-x0)*(64+gap)+1,(y-y0)*(64+gap)+52),str(fs.index(f)),fill=(255,0,0))
    M.save(path)
if __name__=='__main__':
    C=json.load(open('clusters.json'))
    for k,c in enumerate(C[:int(sys.argv[1])]): render(c,'cl%d.png'%k)
