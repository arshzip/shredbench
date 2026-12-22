from pair import *
NBn,MB,NG,MG=pickle.load(open('m3.pkl','rb'))
F=F25;K=np.array(KEEP);adv=F.adv[K]
lens=[M.shape[0] for M in MB];mL=max(lens)
n=len(NBn)
T=np.full((n,mL+40,len(K)),1e9,np.float32)
for a,M in enumerate(MB): T[a,:M.shape[0]]=M
S0=np.array([M.min() for M in MB],np.float32)
Rm=[];Lm=[];tr=[];br=[];tl=[];bl=[];pid=np.array([x[0] for x in NBn])
for (i,o,b,_,_) in NBn:
  r,l=edges(i,o);Rm.append(med(r));Lm.append(med(l));tr.append(r[0]-b);br.append(r[0]+r[1]-b);tl.append(l[0]-b);bl.append(l[0]+l[1]-b)
Rm,Lm,tr,br,tl,bl=[np.array(v) for v in(Rm,Lm,tr,br,tl,bl)]
@nb.njit(parallel=True,fastmath=True,cache=True)
def allpairs(T,lens,adv,UK,WM,Rm,Lm,tr,br,tl,bl,pid,g,mt):
  n=len(lens);J=np.full((n,n),1e9,np.float32)
  for a in nb.prange(n):
    for b in range(n):
      if pid[a]==pid[b] or abs(tr[a]-tl[b])>mt or abs(br[a]-bl[b])>mt: continue
      cut=int(Rm[a]+1);dx=int(round(Rm[a]+1+g-Lm[b]))
      best=1e9
      for i in range(max(1,dx+1),min(lens[a],lens[b]+dx)):
        x=i-WM
        if x>cut:break
        for k in range(len(adv)):
          if x+adv[k]>cut:
            v=T[a,i,k]+T[b,i-dx,k]-UK[k]
            if v<best:best=v
      J[a,b]=best
  return J
if __name__=='__main__':
  L=np.array(lens);UK=(LAM*F.U[K]).astype(np.float32)
  for g in (5,6,7):
    J=allpairs(T,L,adv,UK,F.WM,Rm,Lm,tr,br,tl,bl,pid,g,6)-S0[:,None]-S0[None]
    if g==6: np.save('J6.npy',J)
    dt=tr[:,None]-tl[None];db=br[:,None]-bl[None]
    ok=(np.abs(dt)<=6)&(np.abs(db)<=6)&(pid[:,None]!=pid[None]);bins=[np.arange(-6.5,7)]*2
    base=np.histogram2d(dt[ok],db[ok],bins=bins)[0]
    m=J<-.05;h=np.histogram2d(dt[m],db[m],bins=bins)[0]
    print(g,m.sum());print(h[2:11,2:11].astype(int));print((base/base.sum()*m.sum())[2:11,2:11].round(1))
