import pickle,numpy as np
R=pickle.load(open('f3.pkl','rb')); F=pickle.load(open('feats.pkl','rb'))
EW,NS=pickle.load(open('pairs4.pkl','rb'))
cl=pickle.load(open('clusters.pkl','rb'))
valid=R['valid']; L=72; n=len(valid); fid=np.arange(n)//8
PE=np.array([f['E'][0] for f in F]); PW=np.array([f['W'][0] for f in F])
VA=R['Ev'].astype(float); VB=R['Wv'].astype(float)
def geo(a,cand):
    out=np.full(len(cand),1e9)
    for s in range(-2,3):
        sl_a=slice(s,L) if s>=0 else slice(0,L+s); sl_b=slice(0,L-s) if s>=0 else slice(-s,L)
        D=PE[a][sl_a][None,:]-PW[cand][:,sl_b]; V=~np.isnan(D); cnt=V.sum(1)
        Dz=np.where(V,D,-999); Ds=np.sort(np.where(V,D,np.inf),1)
        mid=Ds[np.arange(len(cand)),np.maximum(cnt//2,0)]
        best=np.zeros(len(cand))
        for dd in (-1,0,1): best=np.maximum(best,(Dz==(mid+dd)[:,None]).sum(1))
        g=0.5*((VB[cand]-VA[a])**2).sum(1)+3*(cnt-best)+2*s*s
        g=np.where(cnt<10,1e9,g); out=np.minimum(out,g)
    return out
cand=np.nonzero(valid)[0]
ranks=[]
for cell,pos in cl[:60]:
  for (r,c),a in cell.items():
    if (r,c+1) in cell:
      b=cell[(r,c+1)]
      g=geo(a,cand); gt=g[cand==b][0]
      ranks.append((gt,int((g<gt).sum()),int((g<=gt).sum())))
print(ranks)
