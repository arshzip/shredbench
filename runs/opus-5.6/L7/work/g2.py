from grow import *
s=Asm();s.cell,s.lines=pickle.load(open('g1.pkl','rb'));s.lines=[(0,'h')]
for rc in list(s.cell):
  if rc[0]!=0: s.remove(rc)
  else: s.used[s.cell[rc][0]]=True
for rc in s.frontier():
  r=s.evalcell(rc);print(rc);print(r[:5].round(1), 'rank1250', [k for k,x in enumerate(r) if x[2]==1250])
