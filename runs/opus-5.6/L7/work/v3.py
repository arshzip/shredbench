from feat import *
L=[(0,7),(285,0),(309,2),(322,3),(511,0),(525,0),(571,7),(815,0),(1572,4),(1614,2),(1617,7),(1832,2),(1969,7),(2128,4),(2228,5),(1085,4)]
im=Image.new('L',(8*220,440),90)
for n,(i,o) in enumerate(L):
  I=orient(INK[i],o);A=orient(AL[i],o);v=np.where(A,(1-I).clip(0,1)*255,120).astype(np.uint8)
  im.paste(Image.fromarray(v).resize((v.shape[1]*6,v.shape[0]*6),0),((n%8)*220,(n//8)*220))
im.save('v3.png')
