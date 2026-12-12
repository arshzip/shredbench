import os,sys,pickle
os.environ['INIT']='b4.pkl'; os.environ['OUT']='/dev/null'
sys.argv=['x','1','25']
src=open('merge3.py').read()
src=src[:src.index("for A in list(clusters): compute(A)")]
exec(src)
ks=sorted(clusters,key=lambda c:-len(clusters[c]))
sizes={k:len(clusters[k]) for k in ks}
A=ks[0]
for B in ks[1:8]:
    hs=[h for h in hyps_for(A) if h[0]==B]+[(A,)+h[1:] for h in hyps_for(B) if h[0]==A]
    print('pair',sizes[A],sizes[B],locked[A],locked[B],'nhyp',len(hs))
    for h in hs[:200]:
        if h[0]==B: r=eval_hyp(A,B,h[1],h[2])
        else: r=eval_hyp(B,A,h[1],h[2])
        if r: print('   ',h[1],h[2],'tot',round(r[0],1),'n',r[1],'miss',r[2])
