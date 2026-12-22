from chk import *
def nbk(k): return [((k[0],k[1]-1),k,1),(k,(k[0],k[1]+1),1),((k[0]-1,k[1]),k,0),(k,(k[0]+1,k[1]),0)]
def badness(s,k):
  b=g=0
  for a,c,h in nbk(k):
    if a in s.cell and c in s.cell:
      m,x,y,_=pairbad(s,a,c,h)
      if m>0 or x>3 or y>3: b+=1
      else: g+=1
  return b,g
def prune(s,verbose=1):
  out=[]
  while 1:
    w=[]
    for k in s.cell:
      b,g=badness(s,k)
      if b: w.append((b-g+ (0 if HASINK[s.cell[k][0]] and EI[s.cell[k][0]]>15 else .5),b,k))
    if not w: break
    w.sort(reverse=True);k=w[0][2];out.append((k,s.cell[k][0]));s.remove(k)
  if verbose:print('pruned',len(out),out)
  return out
def geook(s,k): return badness(s,k)[0]==0
if __name__=='__main__':
  s=load('w11.pkl');s.lim=None;lines3(s);prune(s);comps(s,(-10,10));print(len(s.cell))
  run(s,tmax=480,minm=2.,minl=1.8,verbose=0,lim=lambda k:CL(k) and k[0]<=10)
  spur(s);prune(s);print(len(s.cell));save(s,'w12.pkl');render(s,'w12.png',1);texts(s)
  print('unused ink',sum(1 for j in range(N) if HASINK[j] and not s.used[j]))
