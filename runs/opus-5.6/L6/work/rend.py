import sys
from sides import *
def load(fn):
    L=open(fn).read().split('\n');k=0;out=[]
    while k<len(L) and L[k].strip():
        n=int(L[k]);out.append([tuple(map(int,l.split())) for l in L[k+1:k+1+n]]);k+=n+1
    return out
def render(cl,g=3):
    xs=[(x+g*c,y+g*r,p,o) for r,c,p,o,x,y in cl]
    mx=min(a[0] for a in xs);my=min(a[1] for a in xs);W=max(a[0] for a in xs)-mx+62;H=max(a[1] for a in xs)-my+62
    im=Image.new('RGB',(W,H),(255,0,255))
    for x,y,p,o in xs:
        q=Image.fromarray(orient(P[p],o).copy());im.paste(q,(x-mx,y-my),q)
    return im
if __name__=='__main__':
    cs=load(sys.argv[1]);cs.sort(key=lambda c:-len(c));cs=cs[:int(sys.argv[3])];g=int(sys.argv[4]) if len(sys.argv)>4 else 3
    ims=[render(c,g) for c in cs];ims=[i.resize((i.width*2,i.height*2),0) for i in ims]
    X=Y=h=0;W=Image.new('RGB',(1500,2400),(60,60,60))
    for i in ims:
        if X+i.width>1500: X=0;Y+=h+8;h=0
        W.paste(i,(X,Y));X+=i.width+8;h=max(h,i.height)
    W.crop((0,0,1500,min(2400,Y+h))).save(sys.argv[2])
