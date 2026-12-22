from pair import *
R=pickle.load(open('r2.pkl','rb'))
prs=[(1788,1600),(1762,1315),(267,2017),(1194,1483),(281,1903),(1902,1259),(1259,1446),(1903,1297),(1347,1922),(288,1902),(2212,801),(1315,2144)]
for a,c in prs:
  ha=R[a]['h'][0];hc=R[c]['h'][0]
  if a==267:hc=[h for h in R[c]['h'] if h[3]=='C'][0]
  ra,_=edges(a,ha[1]);_,lc=edges(c,hc[1])
  ya=ra[0]-ha[2];yc=lc[0]-hc[2]
  y0=max(ya,yc);y1=min(ya+ra[1],yc+lc[1])
  g=lc[2][y0-yc:y1-yc]-ra[2][y0-ya:y1-ya]
  print(a,c,ya-yc,ya+ra[1]-yc-lc[1],(g-np.median(g)).astype(int).tolist(),(ra[2][:ra[1]]-np.median(ra[2][:ra[1]])).astype(int).tolist())
