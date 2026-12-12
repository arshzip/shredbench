from groups import info
import sys
def chk(row):
    ws=[info[i][0] for i in row]; hs=[info[i][1] for i in row]
    ok=all(ws[k]!=ws[k+1] for k in range(len(ws)-1))
    return ws,hs,ok
if __name__=='__main__':
    print(chk([int(x) for x in sys.argv[1:]]))
