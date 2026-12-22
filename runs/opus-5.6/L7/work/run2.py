from dec4 import *
import pickle,multiprocessing as mp,time
J25=FontJ(F25)
F22=Font2('DejaVuSerif.ttf',22,.64,25,18);J22=FontJ(F22)
B40=Font2('DejaVuSerif-Bold.ttf',40,.88,42,31);
idx=[i for i in range(N) if (INK[i]>.3).sum()>=4]
mx=np.array([np.sort(I.ravel())[-6:].mean() for I in INK])
def f(i):
  r={}
  if mx[i]>.4: r['b']=full(i,F25,J25)
  if mx[i]<.76: r['g']=full(i,F22,J22)
  if (INK[i]**2).sum()>8 and r['b'][0][0]>.9:
    E,o=scan(i,B40);r['h']=best(E,o,None,12)
  return i,r
if __name__=='__main__':
  t=time.time()
  with mp.Pool(2) as p: R=dict(p.imap_unordered(f,idx,4))
  pickle.dump(R,open('r2.pkl','wb'));print(len(R),time.time()-t)
