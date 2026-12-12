from common import *
def baselines(k):
    r=k.sum(1)
    if r.max()<3: return []
    core=r>0.35*r.max()
    out=[];y=0;H=len(r)
    while y<H:
        if core[y]:
            z=y
            while z<H and core[z]: z+=1
            if 9<=z-y<=16 and y>0 and z<H: out.append(z)
            y=z
        else: y+=1
    return out
