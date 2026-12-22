import beam as bm
from beam import *
bm.POOL=1;bm.p_map=lambda U:[bm._bw(k) for k in U]
def seedrun(i):
  t=time.time();r=RS[i]['b'];o,b=np.unravel_index(r.argmin(),r.shape)
  s=Asm();s.lim=None;s.place((0,0),i,o,0,0);s.lines=[(int(b-BO),'b')]
  B=beam(s,[(0,1),(0,2),(0,3),(0,-1),(0,-2),(0,-3),(0,4)],order='given',steps=7,width=60,keep=30,verbose=0,slack=16)
  st=B[0][1];cells=sorted(st.cell);F=T25
  box=(min(c[2] for c in st.cell.values()),st.lines[0][0]-F.BL,max(c[2] for c in st.cell.values())+30,st.lines[0][0]-F.BL+F.HF)
  I,A=st.compose([c[:4] for c in st.cell.values()],box);txt=strip_decode(I,A,F,F.BL,True)[1]
  B2=consensus(s,B,thr=.9,verbose=0)
  return i,B[0][0],[st.cell[c][0] for c in cells],txt,len(B2.cell),B2.cell,B2.lines,time.time()-t
if __name__=='__main__':
  # seeds: unambiguous orientation, ink-heavy
  c=[]
  for i in range(N):
    if RS[i] and 'b' in RS[i] and Smin[i]<.45 and RS[i]['b'].min()==Smin[i]:
      m=np.sort(RS[i]['b'].min(1))
      if m[1]-m[0]>4: c.append((EI[i],i))
  c.sort(reverse=True);print(len(c));L=[i for _,i in c[:44]]
  out=[]
  with mp.get_context('fork').Pool(2) as p:
    for r in p.imap_unordered(seedrun,L): out.append(r);print(round(r[1],1),r[4],repr(r[3]),r[2],round(r[-1],1),flush=True)
  pickle.dump(out,open('seeds.pkl','wb'))
