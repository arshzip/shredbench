from assign import *
def fullL():
    L=layout()
    A=json.load(open(D+'out/assign.json'))
    for i,(p,o) in A.items():
        i=int(i)
        if i in L: continue
        L[i]=tuple(p); EX[i]=tuple(o)
    return L
if __name__=='__main__':
    L=fullL(); occ={p:i for i,p in L.items()}
    K={p:ink(orient(load(fs[i]),*ori(i))) for i,p in L.items()}
    res=[]
    for (x,y),k in K.items():
        if (x+1,y) in K:
            d=np.abs(k[:,-1]-K[(x+1,y)][:,0]).sum(); res.append((round(float(d),2),'LR',occ[(x,y)],occ[(x+1,y)],(x,y)))
        if (x,y+1) in K:
            d=np.abs(k[-1,:]-K[(x,y+1)][0,:]).sum(); res.append((round(float(d),2),'TB',occ[(x,y)],occ[(x,y+1)],(x,y)))
        # page boundary ink
        if x==0 and k[:,0].sum()>0.5: res.append((round(float(k[:,0].sum()),2),'Ledge',occ[(x,y)],None,(x,y)))
        if x==15 and k[:,-1].sum()>0.5: res.append((round(float(k[:,-1].sum()),2),'Redge',occ[(x,y)],None,(x,y)))
        if y==0 and k[0].sum()>0.5: res.append((round(float(k[0].sum()),2),'Tedge',occ[(x,y)],None,(x,y)))
        if y==15 and k[-1].sum()>0.5: res.append((round(float(k[-1].sum()),2),'Bedge',occ[(x,y)],None,(x,y)))
    res.sort(reverse=True)
    for r in res[:25]: print(r)
    print(len(L))
