from fit import *
import json
L=layout()
U=[74,188,55,104,56,75,72,1,15,73,107,246,155,203,196,187,229,244,37]
EX.update({74:(270,False),188:(180,False),104:(90,True),75:(270,False),56:(180,True)})
for it in range(3):
    ch=0
    for i in U:
        K={p:ink(orient(load(fs[j]),*ori(j))) for j,p in L.items() if j!=i}
        r=best_orient(i,L[i],L,K)
        if r and r[0][2]!=ori(i):
            print(i,ori(i),'->',r[0][2],[round(float(x[0]),3) for x in r[:3]]); EX[i]=r[0][2]; ch+=1
    if not ch: break
json.dump({str(k):v for k,v in EX.items()},open('EX.json','w'))
