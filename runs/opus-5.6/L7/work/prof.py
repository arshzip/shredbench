from grow import *
import cProfile,pstats
s=Asm();s.cell,s.lines=pickle.load(open('g1.pkl','rb'))
for c in s.cell.values(): s.used[c[0]]=True
F=list(s.frontier());s.evalcell(F[0]);s.cache.clear()
t=time.time();n=0
pr=cProfile.Profile();pr.enable()
for rc in F: s.evalcell(rc)
pr.disable();print(len(F),time.time()-t);pstats.Stats(pr).sort_stats('tottime').print_stats(14)
