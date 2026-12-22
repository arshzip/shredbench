from hyp2 import *
s=load('w7.pkl');h=H(s);print(h.rowy(743),h.rowy(816))
h.go(-350,'b',48,"knots, which the captain called friendly and the cook c",["alled a","onsidered a","alled","alled it a","ursed as a","onsidered it a"])
from lab import labr
labr(s,'d.png',[5,11,1,25],3)
from m1a import pens
v,t,o=pens(s,lambda r,c:r>=7 and c<11,232);print(t,[x for x in o if x[0]!=' '])
v,t,o=pens(s,lambda r,c:r>=7 and c>=11,232);print(t,[x for x in o if x[0]!=' '])
