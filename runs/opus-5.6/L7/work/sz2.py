from dec2 import *
import cv2,pickle
R=pickle.load(open('r1.pkl','rb'))
g=[65,162,197,251,276,378,496,1011]
def montidx():
  mx=np.array([np.sort(I.ravel())[-6:].mean() for I in INK]);cnt=np.array([(I>.25).sum() for I in INK])
  return [i for i in range(N) if cnt[i]>=6 and mx[i]<.72]
gl=montidx();rows=[2,4,8,11,12,19,22,25,34,35,36,38,41,49,50,54,59,61,63,70,71,72,76,84,87]
G=[gl[k] for k in rows]
B=[i for i in [267,281,288,300,529,733,1000,1024,1025,1131,1194,1297,1304,1321,1443,1574,1903,1918,2005,2144,2180,2212,210]]
def test(name,sizes,L,txt,amps):
  for s in sizes:
    f=ImageFont.truetype(FD+name,s)
    im=Image.new('L',(int(max(f.getlength(t) for t in txt))+80,len(txt)*int(s*2.2)+40),0);d=ImageDraw.Draw(im)
    for k,t in enumerate(txt): d.text((40,20+k*int(s*2.2)),t,font=f,fill=255)
    T=np.array(im).astype(np.float32)/255
    for amp in amps:
      c=[]
      for i in L:
        b=9e9
        for o in range(8):
          I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
          b=min(b,cv2.matchTemplate(T*amp,I,cv2.TM_SQDIFF,mask=A).min()/(I**2).sum())
        c.append(b)
      print(name,s,amp,round(np.mean(c),3),round(np.median(c),3),flush=True)
txt=["the and ing her ere ent tha was for nth hat she ion his ver ter ith all oft est our out","over one two bound found good need reef vessel sea ship bold blue ropes crop green","Notes Source Compiled Reproduced Changed Second Class A B C D E F G H I J K L M N O P Q R S T U V W Y Z"]
a=[np.sort(INK[i].ravel())[-10:].mean() for i in G];print(np.round(a,2))
t2=["the and ing her ere ent tha was for nth hat she ion his","over one two bound found good need reef vessel sea ship","A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"]
if __name__=='__main__':
  bad=[i for i in R if R[i][0][0]>.9 and i not in G and (INK[i]>.8).sum()>15]
  print(len(bad))
  tab={}
  for n in ['DejaVuSerif-Bold.ttf','DejaVuSerif.ttf']:
   for s in ([26,28,30,32,34,36,38,40,41,42,44,46] if 'Bold' in n else [20,22,28,30,32,36,40]):
    f=ImageFont.truetype(FD+n,s);txt=t2
    im=Image.new('L',(int(max(f.getlength(t) for t in txt))+80,len(txt)*int(s*2.2)+40),0);d=ImageDraw.Draw(im)
    for k,t in enumerate(txt): d.text((40,20+k*int(s*2.2)),t,font=f,fill=255)
    T=np.array(im).astype(np.float32)/255*.88
    for i in bad:
      b=9e9
      for o in range(8):
        I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
        b=min(b,cv2.matchTemplate(T,I,cv2.TM_SQDIFF,mask=A).min())
      tab[i,n[11:16],s]=b
  ks=sorted({k[1:] for k in tab})
  for i in bad:
    r=sorted((round(float(tab[(i,)+k]),2),)+k for k in ks)[:3];print(i,round(R[i][0][0],2),R[i][0][3],(INK[i]>.8).sum(),r)
