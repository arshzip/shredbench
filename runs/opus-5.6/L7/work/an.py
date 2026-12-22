from pr1 import *
J=np.load('Js.npy')
dt=tr[:,None]-tl[None];db=br[:,None]-bl[None]
ok=(np.abs(dt)<=6)&(np.abs(db)<=6)&(pid[:,None]!=pid[None])
base=np.histogram2d(dt[ok],db[ok],bins=[np.arange(-6.5,7)]*2)[0]
for g in range(6):
  m=(J[g]<-.062)
  h=np.histogram2d(dt[m],db[m],bins=[np.arange(-6.5,7)]*2)[0]
  print(g,m.sum());print((h/base*base.sum()/m.sum())[2:11,2:11].round(1))
