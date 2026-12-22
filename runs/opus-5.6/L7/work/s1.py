from dec2 import *
import pickle,collections
R=pickle.load(open('r1.pkl','rb'))
e=np.array([R[i][0][0] for i in R]);print(np.percentile(e,range(0,101,10)))
print('gap',np.percentile([next((r[0] for r in R[i] if r[1]!=R[i][0][1]),9)-R[i][0][0] for i in R],range(0,101,10)))
print(collections.Counter(R[i][0][1] for i in R if R[i][0][0]<1))
for i in list(R)[:40]:print(i,R[i][:2])
