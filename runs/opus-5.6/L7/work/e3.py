s=open('core.py').read()
# f-overhang variants
s=s.replace('''    m=len(G);s.GF=np.array(G)''','''    s.vf=[0]*len(G);fi=AB.index('f');s.fi=fi
    im=Image.new('L',(WM+20,HF),0);ImageDraw.Draw(im).text((0,BL),'f',font=f,fill=255,anchor='ls');gf=np.array(im).astype(np.float32)/255*amp
    n0=len(G)
    for x in range(n0):
      k=s.vc[x];w=s.va[x]
      if s.vp[x]>3 or not (AB[k].islower() or AB[k] in ' .,-'):continue
      for fw,fp in ((9,.15),(10,.7)) if size==25 else ((int(f.getlength('f')),.2),(int(f.getlength('f'))+1,.7)):
        h=G[x].copy();o=gf[:,fw:fw+WM];h[:,:o.shape[1]]=np.maximum(h[:,:o.shape[1]],o);h[:,w:]=0
        G.append(h);C.append(C[x]);s.vc.append(k);s.va.append(w);s.vp.append(s.vp[x]+fp);s.vf.append(1)
    s.vf=np.array(s.vf)
    m=len(G);s.GF=np.array(G)''')
s=s.replace("def vitc(c,vc,va,vp,WM,W,U,B,lam):","def vitc(c,vc,va,vp,vf,fi,WM,W,U,B,lam):")
s=s.replace('''          for k in range(g):
            v=dq+lam*B[q,k]
''','''          if q==fi: continue
          for k in range(g):
            v=dq+lam*B[q,k]
''')
s=s.replace('''      k=vc[x];e=i+va[x]
      if e<=WM or m[k]>1e8: continue
      v=m[k]+c[i,x]+lam*vp[x]
      if v<D[e,k]:
        D[e,k]=v;bp[e,k]=pb[k]*100+va[x] if pb[k]>=0 else -1000-va[x]
''','''      k=vc[x];e=i+va[x]
      if e<=WM: continue
      if vf[x]:
        if i<=WM: continue
        v=D[i,fi]+lam*B[fi,k]+c[i,x]+lam*vp[x];pq=fi
      else:
        v=m[k]+c[i,x]+lam*vp[x];pq=pb[k]
      if v>1e8: continue
      if v<D[e,k]:
        D[e,k]=v;bp[e,k]=pq*100+va[x] if pq>=0 else -1000-va[x]
''')
s=s.replace("vitc(c,F.vc,F.va,F.vp,WM","vitc(c,F.vc,F.va,F.vp,F.vf,F.fi,WM")
open('core.py','w').write(s)
