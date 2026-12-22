from feat import *
from PIL import ImageFont,ImageDraw
FD='/tmp/shredlab/L7/out/lib/matplotlib/mpl-data/fonts/ttf/'
import cv2
for le in (0,1):
  f=ImageFont.truetype(FD+'DejaVuSerif.ttf',25,layout_engine=le)
  print(le,[f.getlength(c) for c in 'aeowtf'],f.getlength('we'),f.getlength('fi'),f.getlength('wo'),f.getlength('rl'),f.getlength('ed'))
  for i,o,t in [(1572,4,'owell wear we were over'),(525,0,'a fine find of fire five'),(511,0,'needed red used led'),(1614,2,'early world pearl girl'),(571,7,'late flat Maria May Mast'),(1969,7,'would two worn work woke wood'),(1617,7,'and ind ond end incl knock no nc once'),(2228,5,'ever er pers'),(322,3,'lane ne new fine'),(815,0,'most stay st t')]:
    im=Image.new('L',(600,60),0);ImageDraw.Draw(im).text((20,30),t,font=f,fill=255,anchor='ls');T=np.array(im).astype(np.float32)/255*.88
    I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
    m=cv2.matchTemplate(T,I,cv2.TM_SQDIFF,mask=A);print('  ',i,t,round(float(m.min()),3),np.unravel_index(m.argmin(),m.shape))
f=ImageFont.truetype(FD+'DejaVuSerif.ttf',25)
for i,o,ts in [(525,0,['a fine find of fire five filed first fi','fjord','fij','offi']),(1572,4,['ve we Ve We yes ye yo vo have wave weve twelve move','walk was way want wa','over Every tower lower']),(1614,2,['early pearl carl curl arl url irl orl erl','and had rd nd','all rail mil nl ul','pull null rul']),(322,3,['he me ne lane fine hero ke khe','then when','ic nc lc','ho no lo','ig ng hg']),(815,0,['st est ist ust ost rst nst at et ct','first most'])]:
  for t in ts:
   for fe in (None,['-liga']):
    im=Image.new('L',(900,60),0);ImageDraw.Draw(im).text((20,30),t,font=f,fill=255,anchor='ls',features=fe);T=np.array(im).astype(np.float32)/255*.88
    I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
    m=cv2.matchTemplate(T,I,cv2.TM_SQDIFF,mask=A);print('  ',i,t,fe,round(float(m.min()),3),np.unravel_index(m.argmin(),m.shape))
