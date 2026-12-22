import re
s=open('pr1.py').read()
s=s.replace("def allpairs(T,lens,adv,","def allpairs(T,lens,adv,UK,").replace("v=T[a,i,k]+T[b,i-dx,k]","v=T[a,i,k]+T[b,i-dx,k]-UK[k]").replace("allpairs(T,L,adv,F.WM","allpairs(T,L,adv,UK,F.WM").replace("L=np.array(lens)","L=np.array(lens);UK=(LAM*F.U[K]).astype(np.float32)")
s=s.replace("n<-.02',(J<-.02).sum(),(J<0.03).sum(),(J<.1).sum()","n',[(J<-t).sum() for t in(.03,.04,.05,.06,.07,.08,.1)]")
open('pr1.py','w').write(s)
