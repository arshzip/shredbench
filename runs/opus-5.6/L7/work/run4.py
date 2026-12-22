from core import *
import multiprocessing as mp,time
mx=np.array([np.sort(I.ravel())[-6:].mean() for I in INK]);E0=np.array([(I**2).sum() for I in INK]);ni=np.array([(I>.3).sum() for I in INK])
BO=30 # b index offset
def isline(i):
  I=np.where(INK[i]>.25,1,0)
  if ni[i]<8: return None
  for ax in(0,1):
    p=I.sum(1-ax);w=AL[i].sum(1-ax);t=np.nonzero(p>0.8*np.maximum(w,1))[0]
    if 1<=len(t)<=3 and p.sum()-p[t].sum()<=2 and mx[i]<.75: return ax,float(t.mean())
  return None
def f(i):
  r={}
  if ni[i]<3 or isline(i): return i,r
  for nm,F in (('b',T25),('g',T22),('h',B40)):
    if nm=='b' and mx[i]<.35: continue
    if nm=='g' and mx[i]>.76: continue
    if nm=='h' and (E0[i]<2 or r['b'].min()<.45 if 'b' in r else True): continue
    t=np.full((8,110),99.,np.float32)
    for o in range(8):
      I=orient(INK[i],o).copy();A=orient(AL[i],o).astype(np.float32).copy()
      for b in range(-F.HF+F.BL+1,I.shape[0]+F.BL):
        v,_=strip_decode(I,A,F,b);lo=max(0,b-F.BL);hi=max(0,b-F.BL+F.HF)
        t[o,b+BO]=v+E0[i]-(I[lo:hi]**2).sum()
    r[nm]=t
  return i,r
if __name__=='__main__':
  t=time.time()
  with mp.Pool(2) as p: R=dict(p.imap_unordered(f,range(N),8))
  LINES={i:isline(i) for i in range(N) if isline(i)}
  pickle.dump((R,LINES),open('r4.pkl','wb'));print(time.time()-t,len(LINES),len([1 for i in R if R[i]]))
  m=np.array([min(v.min() for v in r.values()) for r in R.values() if r]);print(np.percentile(m,[10,50,80,90,95,98,99,100]))
  for i in R:
    if R[i]:
      k=min(R[i],key=lambda k:R[i][k].min())
      if R[i][k].min()>.7:print(i,k,R[i][k].min(),E0[i],end=' | ')
