import numpy as np,pickle,sys
from render import render
R=pickle.load(open('pair.pkl','rb'))
S=pickle.load(open('sides.pkl','rb')); fs=sorted(S)
amp=R['amp'];M=len(amp);pid=np.arange(M)//4
def dirof(k,m,s): return ((k-s)%4) if m==0 else ((s-k)%4)
ink=np.array([S[f][k]['strip'][0].mean() for f in fs for k in range(4)])
cnt=0
from PIL import Image
ims=[]
for par in (0,1):
    r=R[par]; z=(r['dL']<1e-6)&(r['dP']<1e-6)&(pid[:,None]!=pid[None,:])&(amp[:,None]>=0.3)
    ii,jj=np.nonzero(z)
    for i,j in zip(ii,jj):
        if ink[i]>0.1 and i<j:
            p=i//4;k=i%4;q=j//4;kq=j%4
            # A state m=0, s=k-1 so side k faces right (dirof=1)
            sA=[s for s in range(4) if dirof(k,0,s)==1][0]
            mq=par; sq=[s for s in range(4) if dirof(kq,mq,s)==3][0]
            g={(0,0):(p,0,sA),(0,1):(q,mq,sq)}
            render(g,f'pt{cnt}.png'); ims.append(Image.open(f'pt{cnt}.png').convert('RGB')); cnt+=1
            if cnt>=12: break
    if cnt>=12: break
W=max(i.width for i in ims);H=sum(i.height for i in ims)
Mg=Image.new('RGB',(W*3,(H//3)+200),(0,0,0))
y=[0,0,0]
for n,im in enumerate(ims):
    c=n%3; Mg.paste(im,(c*W,y[c])); y[c]+=im.height
Mg.save('pairs.png')
