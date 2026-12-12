from lay import *
import sys
def strips(rows,path,scale=1.3):
    L={}
    for y,ids in enumerate(rows):
        for x,i in enumerate(ids):
            if i is not None: L[i]=(x,y)
    render(L,path,scale=scale)
