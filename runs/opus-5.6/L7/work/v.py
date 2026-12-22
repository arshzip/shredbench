from load import *
I=[i for i in range(len(P)) if (P[i][...,:3].mean(2)<120)[P[i][...,3]>0].sum()>=25]
print(len(I))
W=20
im=Image.new('RGB',(W*100,10*100),(90,0,90))
for n,i in enumerate(I[:200]):
  q=Image.fromarray(P[i]);q=q.resize((q.width*3,q.height*3),Image.LANCZOS);im.paste(q,((n%W)*100,(n//W)*100),q)
im.save('v.png')
