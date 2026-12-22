from snap import *
s=load('w7.pkl')
U=[i for i in range(N) if RS[i] and not s.used[i] and 'g' in RS[i] and RS[i]['g'].min()<=Smin[i]+.02 and EI[i]>2]
print(len(U))
im=Image.new('L',(10*170,((len(U)+9)//10)*150),90);d=ImageDraw.Draw(im)
for n,i in enumerate(U):
  t=RS[i]['g'];q,b=np.unravel_index(t.argmin(),t.shape);b-=BO
  I=orient(INK[i],q).copy();A=orient(AL[i],q).astype(np.float32).copy();v,txt,x0,_=strip_decode(I,A,T22,b,True)
  im.paste(Image.fromarray(np.where(A>0,(1-I).clip(0,1)*255,120).astype(np.uint8)).resize((A.shape[1]*4,A.shape[0]*4),0),((n%10)*170,(n//10)*150+15))
  d.text(((n%10)*170,(n//10)*150),f"{i} {txt} {v:.2f} b{b}",fill=255)
im.save('g8.png')
