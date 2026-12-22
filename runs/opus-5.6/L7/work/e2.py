s=open('pr1.py').read()
s=s[:s.index("  L=np.array(lens)")]+'''  L=np.array(lens);UK=(LAM*F.U[K]).astype(np.float32)
  for g in (5,6,7):
    J=allpairs(T,L,adv,UK,F.WM,Rm,Lm,tr,br,tl,bl,pid,g,6)-S0[:,None]-S0[None]
    if g==6: np.save('J6.npy',J)
    dt=tr[:,None]-tl[None];db=br[:,None]-bl[None]
    ok=(np.abs(dt)<=6)&(np.abs(db)<=6)&(pid[:,None]!=pid[None]);bins=[np.arange(-6.5,7)]*2
    base=np.histogram2d(dt[ok],db[ok],bins=bins)[0]
    m=J<-.05;h=np.histogram2d(dt[m],db[m],bins=bins)[0]
    print(g,m.sum());print(h[2:11,2:11].astype(int));print((base/base.sum()*m.sum())[2:11,2:11].round(1))
'''
open('pr2.py','w').write(s)
