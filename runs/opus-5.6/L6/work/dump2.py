import numpy as np,pickle
S,best,mar=pickle.load(open('ori.pkl','rb'))
C=np.rint(np.load('C.npy')).astype(np.int32)
fix=np.array([best[i] if i in best and mar[i]>.075 else -1 for i in range(937)],np.int32);print((fix>=0).sum())
fix.tofile('fix.bin');C.tofile('Ci.bin')
