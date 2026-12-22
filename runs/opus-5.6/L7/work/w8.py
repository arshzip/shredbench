from hyp2 import *
body();s=load('w7.pkl');s.lim=None
def kn():
  setk(-582,'h','Notes from the Night Ferry',48,XO,1300);setk(-537,'g','Crossing log, vessel Marigold, 14 March',48,XO,pend('Crossing log, vessel Marigold, 14 March',48,'g'))
  setk(-388,'b',"claim. The wind came from the north-west at roughly twelve",48,XO,1300)
  setk(194,'b',"We arrived at the western terminal at 02:15, forty minutes",48,XO,pend("We arrived at the western terminal at 02:15, forty minutes",48))
  setk(232,'b',"The oranges, finally",48,XO,pend("The oranges, finally",48))
kn()
if __name__=='__main__':
  cleanall(s);force(s);print(len(s.cell))
  cleanall(s)
  run(s,tmax=430,minm=2.3,minl=2.3,verbose=0,lim=lambda k:-25<=k[0]<=9 and k[1]>=0)
  force(s)
  print(len(s.cell));texts(s);save(s,'w8.pkl');render(s,'w8.png',1)
