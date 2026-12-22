from rule import *
import rule
rule.RX[1]=888
def known4():
  known3();R=KN[(-524,'r')][0];KN[(-524,'r')]=(R,XO,1300)
known4()
CL=lambda k:-1<=k[1]<=38 and -28<=k[0]<=30
if __name__=='__main__':
  s=load('w10.pkl');s.lim=None;lines3(s)
  for k in list(s.cell):
    if not CL(k) or k[0]>=10: s.remove(k)
  spur(s);force(s,minE=2.5);comps(s,(-10,10));print(len(s.cell))
  run(s,tmax=460,minm=1.8,minl=1.6,verbose=0,lim=lambda k:CL(k) and -25<=k[0]<=9)
  spur(s);force(s,minE=2.5);print(len(s.cell));save(s,'w11.pkl');render(s,'w11.png',1)
  print('unused ink',sum(1 for j in range(N) if HASINK[j] and not s.used[j]),'EI>8',sum(1 for j in range(N) if HASINK[j] and not s.used[j] and EI[j]>8),'unused lines',sum(1 for j in LINES if not s.used[j]))
