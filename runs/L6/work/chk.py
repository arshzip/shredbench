import pickle,numpy as np
from util import *
R=pickle.load(open('f3.pkl','rb'))
EW,NS=pickle.load(open('pairs3.pkl','rb'))
F=pickle.load(open('feats.pkl','rb'))
rows=[]
for a,l in EW.items():
    ia=np.nansum(R['E6'][a])
    if ia<4 or not l: continue
    b,t,g,c,s=l[0]
    ib=np.nansum(R['W6'][b])
    if ib<4: continue
    sec=l[1][1] if len(l)>1 else 99
    rows.append((c,a,b,g,s,t,sec))
rows.sort()
print(len(rows))
ims=[]
sel=rows[:40:2]
for c,a,b,g,s,t,sec in sel:
    print(round(c,2),g,s,round(sec-t,2))
    ox=F[a]['C']['TR'][0]-F[b]['C']['TL'][0]+3; oy=F[a]['C']['TR'][1]+s-F[b]['C']['TL'][1]
    ims.append(render([(a,0,0),(b,ox,oy)],scale=2,bg=(255,255,255)))
W=max(i.width for i in ims)
M=Image.new('RGB',(2*W+20,max(sum(i.height+8 for i in ims[:10]),sum(i.height+8 for i in ims[10:]))),(200,200,255))
y=0
for k,i in enumerate(ims):
  M.paste(i,((k//10)*(W+20),y)); y+=i.height+8
  if k==9:y=0
M.save('pairs2.png')
