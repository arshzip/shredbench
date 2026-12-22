from sides import *
import pickle
res=pickle.load(open('pair.pkl','rb'));C=np.load('C.npy')
s=[r for r in res if r[6]>5 and r[0]<r[1][0]]
s.sort(key=lambda r:(r[2][0]-r[2][1]))
W=Image.new('RGB',(8*190,6*170),(255,0,255))
for k,r in enumerate(s[:48]):
    a,oa=divmod(r[0],8);b,ob=divmod(r[1][0],8);dy=int(r[3][0][2]);m=r[3][0][3]
    qa=orient(P[a],oa);qb=orient(P[b],ob)
    x=-m+2; y=C[a,oa,1,1]+dy-C[b,ob,0,1]
    T=Image.new('RGBA',(95,75),(255,0,255,255))
    ia=Image.fromarray(qa.copy());ib=Image.fromarray(qb.copy());T.paste(ia,(0,10),ia);T.paste(ib,(int(round(x)),int(round(10+y))),ib)
    W.paste(T.resize((180,142),0).convert('RGB'),(k%8*190,k//8*170))
W.save('v1.png')
