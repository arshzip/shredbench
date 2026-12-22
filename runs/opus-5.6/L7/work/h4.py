from h3 import *
out=[]
for a in nodes:
  for b in nodes:
    if a[0]==b[0] or abs(a[8]-b[10])>4 or abs(a[9]-b[11])>4: continue
    for g in range(0,10):
      dx=int(round(a[6]+1+g-b[7]))
      v,bi,bk=join(a[4]-U[None],b[4],adv,B40.WM,0,dx,int(a[6]+1));out.append((round(float(v-a[5]-b[5]),3),g,a[0],a[3],b[0],b[3],B40.ch[KB[bk]],(int(a[8]-b[10]),int(a[9]-b[11])),int(a[8]),int(a[9])))
out.sort(key=lambda t:t[0])
S=set(x[2] for x in out)
for t in out:
  if t[0]<.05 and t[9]-t[8]>5 and (t[8]>-30 and t[9]<5):print('  ',t)
