from dec2 import *
import pickle,multiprocessing as mp,time
F=Font('DejaVuSerif.ttf',25,.88);D=Dec(F)
idx=[i for i in range(N) if (INK[i]>.3).sum()>=4]
def f(i): return i,D.piece(i)
if __name__=='__main__':
  t=time.time()
  with mp.Pool(2) as p: R=dict(p.imap_unordered(f,idx,4))
  pickle.dump(R,open('r1.pkl','wb'));print(len(R),time.time()-t)
