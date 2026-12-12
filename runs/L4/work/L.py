from lay import *
EX[83]=(270,False); EX[130]=(270,False)
L={}
def row(y,x0,ids):
    for k,i in enumerate(ids):
        if i is not None: L[i]=(x0+k,y)
row(0,1,[198,140,83,168,50,235,135,133,252,130])
row(1,1,[180,53,249,90,217,5,177,54])
if __name__=='__main__': render(L,'L.png',scale=float(sys.argv[1]) if len(sys.argv)>1 else 1)
