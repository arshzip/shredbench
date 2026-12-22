s=open('grow.py').read()
s=s.replace("    if rc in s.cache: return s.cache[rc]\n","""    if rc in s.cache:
      r=s.cache[rc]
      if r is None or not s.used[r[:4,2].astype(int)].any(): return r
""")
s=s.replace("        elif a or b: t-=5.\n","        elif a or b: t-=5.\n      if j in LINES and lineaxis(j,q)==0: t-=4.\n")
s=s.replace("OUT=np.zeros(","def lineaxis(j,q):\n  ax=LINES[j][0];return 1 if (ax==0)==(q%2==0) else 0 # 1=horizontal\nOUT=np.zeros(")
s=s.replace("s.autoline(rc);return m,rc","\n    if m>1.5: s.autoline(rc)\n    return m,rc")
open('grow.py','w').write(s)
g=open('g1.py').read().replace("range(120)","range(150)").replace("minm=0.2","minm=-.5");open('g1.py','w').write(g)
