from dec3 import *
L=[0,198,285,309,322,326,427,449,511,517,525,544,571,734,758,776,815,1049,1085,1161,1572,1614,1617,1832,1969,2065,2128,2138,2228,2321,2362]
S={i:scan(i,F25) for i in L}
tot=[]
for p in range(27,60):
  tot.append((sum(min(best(*S[i],p)[0][0],3) for i in L),p))
tot.sort();print(tot[:6]);p=tot[0][1]
for i in L:print(i,best(*S[i],p,2))
