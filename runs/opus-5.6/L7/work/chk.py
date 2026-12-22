from w11 import *
def pairbad(s,k1,k2,h):
  j,q,X,Y,_=s.cell[k1];J,Q,X2,Y2,_=s.cell[k2];sa,sb=(1,0) if h else (3,2)
  a0,p0=(Y,X) if h else (X,Y);a1,p1=(Y2,X2) if h else (X2,Y2)
  s1=SS[j,q,sa]+a0;n1=SN[j,q,sa];s2=SS[J,Q,sb]+a1;n2=SN[J,Q,sb];P1=SP[j,q,sa]+p0;P2=SP[J,Q,sb]+p1
  lo=max(s1,s2)+1;hi=min(s1+n1,s2+n2)-1
  d=[int(P2[y-s2]-P1[y-s1]) for y in range(lo,hi)]
  return sum(x!=7 for x in d),abs(int(s2-s1)),abs(int(s2+n2-s1-n1)),d
def badpairs(s):
  o=[]
  for (r,c) in s.cell:
    for h,k in((1,(r,c+1)),(0,(r+1,c))):
      if k in s.cell:
        m,a,b,d=pairbad(s,(r,c),k,h)
        if m>1 or a>2 or b>2: o.append(((r,c),k,m,a,b))
  return o
if __name__=='__main__':
  s=load('w11.pkl');b=badpairs(s);print(len(b))
  for x in b:print(x,s.cell[x[0]][0],int(HASINK[s.cell[x[0]][0]]),s.cell[x[1]][0],int(HASINK[s.cell[x[1]][0]]))
