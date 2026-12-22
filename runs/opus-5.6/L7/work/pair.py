from marg import *
f_=np.load('feat.npz')
Y0,LN,BB,MM=[f_[k] for k in('Y0','LN','BB','MM')]
def edges(i,o):
  """right edge & left edge: (y0,len,array pos)"""
  W=orient(AL[i],o).shape[1]
  r=(Y0[i,o],LN[i,o],BB[i,o]);q=o^4
  # caution: mirror of orient(o) is orient(o^4)
  l=(Y0[i,q],LN[i,q],W-1-BB[i,q]);return r,l
@nb.njit(cache=True,fastmath=True)
def join(MA,MB,adv,WM,WA,dx,cut):
  # x in A coords; index i=x+WM ; B index = i-dx
  best=1e9;bi=0;bk=0
  for i in range(max(1,dx+1),min(MA.shape[0],MB.shape[0]+dx)):
    x=i-WM
    if x>cut: break
    for k in range(MA.shape[1]):
      if x+adv[k]>cut:
        v=MA[i,k]+MB[i-dx,k]
        if v<best:best=v;bi=i;bk=k
  return best,bi,bk
def med(e):
  y,l,p=e;return float(np.median(p[2:l-2])) if l>6 else float(np.median(p[:l]))
