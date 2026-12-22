from sides import *
import pickle,json
res=pickle.load(open('pair.pkl','rb'));C=np.load('C.npy')
S,best,mar=pickle.load(open('ori.pkl','rb'));conf=json.load(open('cand.json'))[:260];cs=set(conf)
rows=[]
for r in res:
    a,oa=divmod(r[0],8)
    if a not in cs: continue
    if oa==best[a]: tr=0
    elif oa==[ # rotate upright by 90 ccw: vertical neighbours
        0]: pass
    else: continue
    # candidates with right orientation
    k=[j for j,b in enumerate(r[1]) if (b//8 in cs and b%8==best[b//8])]
    if len(k)<1: continue
    t=[r[2][j]-(r[5][j]/.3)**2*.5 for j in k];q=np.argsort(t);k=[k[j] for j in q];t=np.sort(t)
    rows.append((t[0]-(t[1] if len(t)>1 else 20),r[0],r[1][k[0]],t[0],r[3][k[0]],r[4][k[0]],r[5][k[0]],r[6]))
rows=[r for r in rows if r[-1]>3];rows.sort(key=lambda r:r[3]-r[-1]*1.0)
W=Image.new('RGB',(8*190,7*160),(255,0,255))
for k,r in enumerate(rows[:56]):
    a,oa=divmod(r[1],8);b,ob=divmod(r[2],8);dy=int(r[4][2]);m=r[4][3]
    qa=orient(P[a],oa);qb=orient(P[b],ob)
    x=-m+2; y=C[a,oa,1,1]+dy-C[b,ob,0,1]
    T=Image.new('RGBA',(95,75),(255,0,255,255))
    ia=Image.fromarray(qa.copy());ib=Image.fromarray(qb.copy());T.paste(ia,(0,10),ia);T.paste(ib,(int(round(x)),int(round(10+y))),ib)
    W.paste(T.resize((180,142),0).convert('RGB'),(k%8*190,k//8*160))
    print(k,r[1],r[2],[round(float(v),2) for v in (r[0],r[3],*r[4][:3],r[5],r[6],r[7])])
W.save('v2.png')
