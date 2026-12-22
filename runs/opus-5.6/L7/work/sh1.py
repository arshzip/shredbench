from shape import *
@nb.njit(parallel=True,cache=True)
def qry(pr,ln,RP,RL,LPs):
  """query right edge profile pr (len ln) vs all left edges = mirrored right edges (j,q): left boundary = -RP.
  returns best score & shift for every (j,q)"""
  n=RP.shape[0];S=np.full((n,8),-1e3,np.float32);H=np.zeros((n,8),np.int16)
  for j in nb.prange(n):
    for q in range(8):
      l2=RL[j,q]
      for s in range(-2,3): # row k of a <-> row k+s of b
        e2=abs((ln)-(l2-s)) # bottom misalign
        if e2>2: continue
        k0=max(1,1-s);k1=min(ln-1,l2-s-1)
        if k1-k0<4: continue
        # d(k)= -RP[j,q,k+s]-pr[k]; want const
        # mode by median-ish: use most common of values
        best=-1e3
        c0=-RP[j,q,(k0+k1)//2+s]-pr[(k0+k1)//2]
        for c in (c0-1,c0,c0+1):
          sc=0.0;pd=0
          for k in range(k0,k1):
            v=-RP[j,q,k+s]-pr[k]-c
            if v!=0: sc-= 4.0 if pd==0 else 1.0; pd=1
            else:
              pd=0
              if k>k0:
                st=pr[k]-pr[k-1]
                if st!=0: sc+=LPs if abs(st)==1 else LPs+1.5
                else: sc+=0.05
          if sc>best:best=sc
        best-= (0.0 if s==0 else (0.9 if abs(s)==1 else 3.5))+(0.0 if e2==0 else (0.9 if e2==1 else 3.5))
        if best>S[j,q]:S[j,q]=best;H[j,q]=s
  return S,H
if __name__=='__main__':
  R=pickle.load(open('r2.pkl','rb'))
  prs=[(1788,1600),(1762,1315),(267,2017),(1194,1483),(281,1903),(1902,1259),(1259,1446),(1903,1297),(1347,1922),(2212,801)]
  for a,c in prs:
    ha=R[a]['h'][0];hc=R[c]['h'][0]
    if a==267:hc=[h for h in R[c]['h'] if h[3]=='C'][0]
    oa=ha[1];q=hc[1]^4
    S,H=qry(RP[a,oa],RL[a,oa],RP,RL,3.0);t=S[c,q];print(a,c,round(float(t),2),'rank',(S>t).sum(),'ties',(S==t).sum(),'top',np.sort(S.ravel())[-3:])
