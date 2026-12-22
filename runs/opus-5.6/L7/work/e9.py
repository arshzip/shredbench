s=open('core.py').read()
s=s.replace('''def stripcost(''','''def colcost(I,A,F):
  """I,A are [HF,w] band images -> CT columns"""
  S=I*A;return (S*S).sum(0)[None]-2*(F.bcT@S)+F.bc2T@A
def decode_ct(CT,W,F):
  Z=np.zeros((CT.shape[0],W+2*F.WM),np.float32);Z[:,F.WM:F.WM+W]=CT
  c=accum(Z,F.nb,F.WM,W+F.WM+1,F.vb,F.va)
  return vitc(c,F.vc,F.va,F.vp,F.vf,F.fi,F.WM,W,F.U,F.B,LAMB)[0]
def stripcost(''')
open('core.py','w').write(s)
g=open('grow.py').read()
a=g.index("      for Yb,fn in ln:\n        F=FN[fn];xl=X-36");b=g.index("      if HASINK[j]:t+=Smin[j]/LAMB")
g=g[:a]+'''      for Yb,fn in ln:
        F=FN[fn];key=(Yb,fn)
        if key not in base:
          I,A=s.compose(L,(bx0,Yb-F.BL,bx1,Yb-F.BL+F.HF));CT=colcost(I,A,F);base[key]=(CT,decode_ct(CT,bx1-bx0,F))
        CT0,v0=base[key]
        I,A=s.compose([(j,q,X,Y)],(X,Yb-F.BL,X+W,Yb-F.BL+F.HF))
        CT=CT0.copy();CT[:,X-bx0:X-bx0+W]+=colcost(I,A,F)
        t-=(decode_ct(CT,bx1-bx0,F)-v0)/LAMB
'''+g[b:]
g=g.replace("    base={}\n","    base={};xs=cands[:,3].astype(int);bx0=xs.min()-34;bx1=(xs+HW[cands[:,1].astype(int),cands[:,2].astype(int),1]).max()+34\n")
open('grow.py','w').write(g)
