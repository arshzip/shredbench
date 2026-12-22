from snap import *
body();s=load('w6.pkl');s.lim=None;setk(-582,'h','Notes from the Night Ferry',48,XO,1300)
s.lines=[l for l in s.lines if l[0]<260]
setk(194,'b',"We arrived at the western terminal at 02:15, forty minutes",48,XO,1300)
cleanall(s);force(s);print(len(s.cell));cx,ry=grid(s);print({c:int(np.median([x for a,x in cx[c]])) for c in sorted(cx)})
texts(s);save(s,'w7.pkl');render(s,'w7.png',1)
