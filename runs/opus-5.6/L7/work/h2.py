from pair import *
R=pickle.load(open('r2.pkl','rb'))
H=[(i,r['h'][0]) for i,r in R.items() if 'h' in r and r['h'][0][0]<r['b'][0][0]-.3 and r['h'][0][0]<3]
for i,h in sorted(H,key=lambda t:t[1][2]):
  o,b=h[1:3];r,l=edges(i,o);A=orient(AL[i],o);w=A.any(0).sum()
  print(i,h[3],'w',w,'L top/bot',l[0]-b,l[0]+l[1]-b,' R',r[0]-b,r[0]+r[1]-b, 'sc',h[0], 'alt',[(x[0],x[1]) for x in R[i]['h'][1:3]])
