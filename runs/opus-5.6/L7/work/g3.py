from look import *
R=pickle.load(open('r2.pkl','rb'))
s=Asm();s.lines=[(0,'h')]
h=R[1788]['h'][0];s.place((0,0),1788,h[1],0,-h[2])
run(s,tmax=400);print(len(s.cell),s.lines);save(s,'g3.pkl');render(s,'g3.png',2)
