from sa import *
s=load('y1.pkl')
for c,sd in((-1,0),(0,0),(38,1),(37,1)):
  print(c,[(r,round(cell_local(s,(r,c))),sorted(set((SP[s.cell[(r,c)][0],s.cell[(r,c)][1],sd,:SN[s.cell[(r,c)][0],s.cell[(r,c)][1],sd]]+s.cell[(r,c)][2]).tolist()))) for r in range(-28,11) if (r,c) in s.cell and cell_local(s,(r,c))>8])
for r,sd in((-28,2),(-27,2)):
  print(r,[(c,round(cell_local(s,(r,c))),sorted(set((SP[s.cell[(r,c)][0],s.cell[(r,c)][1],sd,:SN[s.cell[(r,c)][0],s.cell[(r,c)][1],sd]]+s.cell[(r,c)][3]).tolist()))) for c in range(-1,39) if (r,c) in s.cell and cell_local(s,(r,c))>6])
