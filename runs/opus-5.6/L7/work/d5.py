from hyp2 import *
s=load('w8.pkl');h=H(s);f=T25.f
for t in ("The oranges, finally, were given to the crew","The oranges, finally were given to the crew","The oranges, finally. were given to the crew","The oranges, initially were given to the crew"):
  L=linefit(s,232,'b',t,48);print(t,round(sum(min(a[3],8) for a in L),1),[(a[1],a[2],a[3]) for a in L if a[3]>1])
T="The oranges, finally, were given to the crew"
h.go(232,'b',48,T,[", who",". The",", who ate",", and the",". No",", but",""," in the"," as"," on"," for",". They"])
h.go(232,'b',48,"The oranges, finally, were given to the c",["rew","rew,","rew."])
h.go(194,'b',48,"We arrived at the western terminal at 02:15, forty minutes",[" late."," late"," late,"," early."," early,"," behind"])
