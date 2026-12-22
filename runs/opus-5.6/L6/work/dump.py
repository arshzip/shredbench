import numpy as np
d=np.load('prof.npz');C=np.load('C.npy')
lenR=np.rint((C[:,:,2,1]-C[:,:,1,1]).ravel()).astype(np.int32);lenL=np.rint((C[:,:,3,1]-C[:,:,0,1]).ravel()).astype(np.int32)
for k in ['gR','gL','aR','aL']: np.nan_to_num(d[k],nan=-999).astype(np.float32).tofile(k+'.bin')
lenR.tofile('lenR.bin');lenL.tofile('lenL.bin')
