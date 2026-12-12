import numpy as np,sys,pickle
from PIL import Image
sys.path.insert(0,'/tmp/shredlab/L7/out')
from render import orient,P,fs
def chain_img(m):
    items=sorted(m.items(),key=lambda kv:kv[1][0][0])
    ims=[orient(P[fs[q]],g).astype(np.uint8) for q,(c,g) in items]
    W=sum(a.shape[1] for a in ims)+len(ims); H=max(a.shape[0] for a in ims)
    im=Image.new('RGB',(W,H),(255,0,255));x=0
    for a in ims:
        t=Image.fromarray(a,'RGBA');im.paste(t,(x,0),t);x+=a.shape[1]+1
    return im
if __name__=='__main__':
    ch=pickle.load(open('chains.pkl','rb'))
    L=sorted(ch.values(),key=len,reverse=True)[:30]
    ims=[chain_img(m) for m in L]
    W=max(i.width for i in ims);H=sum(i.height+4 for i in ims)
    M=Image.new('RGB',(W,H),(40,40,40));y=0
    for i in ims: M.paste(i,(0,y));y+=i.height+4
    M.resize((W*2,H*2),Image.NEAREST).save(sys.argv[1])
