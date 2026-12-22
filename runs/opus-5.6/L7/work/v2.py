from feat import *
# gray ink: max ink between .2 and .7
mx=np.array([np.sort(I.ravel())[-6:].mean() for I in INK]);cnt=np.array([(I>.25).sum() for I in INK])
g=[i for i in range(N) if cnt[i]>=6 and mx[i]<.72]
big=[i for i in range(N) if (INK[i]>.8).sum()>=70]
print(len(g),len(big))
def mont(L,fn,W=20):
  im=Image.new('RGB',(W*100,((len(L)-1)//W+1)*100),(90,0,90))
  for n,i in enumerate(L):
    q=Image.fromarray(P[i]);q=q.resize((q.width*3,q.height*3),Image.LANCZOS);im.paste(q,((n%W)*100,(n//W)*100),q)
  im.save(fn)
mont(g,'g.png');mont(big,'big.png')
print(g);print(big)
