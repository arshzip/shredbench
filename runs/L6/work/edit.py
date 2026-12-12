import pickle,sys
st,out=sys.argv[1],sys.argv[2]
cl,lk=pickle.load(open(st,'rb'))
ks=sorted(cl,key=lambda c:-len(cl[c])); A=ks[0]
nid=max(cl)+1
def drop(cond):
    global nid
    for rc in [rc for rc in cl[A] if cond(*rc)]:
        i=cl[A].pop(rc); cl[nid]={(0,0):i}; lk[nid]=False; nid+=1
def add(B,dr,dc):
    for (r,c),i in cl[B].items():
        if (r+dr,c+dc) not in cl[A]: cl[A][(r+dr,c+dc)]=i
        else: cl[max(cl)+1]={(0,0):i}; lk[max(cl)]=False
    del cl[B]
exec(sys.argv[3])
print(len(cl[A]))
pickle.dump((cl,lk),open(out,'wb'))
