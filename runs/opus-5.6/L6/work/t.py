from sides import *
C=np.load('C.npy');d=np.load('prof.npz')
def show(a,oa,b,ob):
    print(a,oa,b,ob,'cornersA',C[a,oa].tolist(),'B',C[b,ob].tolist())
    r=d['gR'][a*8+oa];l=d['gL'][b*8+ob]
    print('R',r[~np.isnan(r)].astype(int).tolist());print('L',l[~np.isnan(l)].astype(int).tolist())
    print('r',(d['aR'][a*8+oa][~np.isnan(r)]*9).astype(int).tolist());print('l',(d['aL'][b*8+ob][~np.isnan(l)]*9).astype(int).tolist())
show(23,4,490,4)
im=Image.new('RGB',(400,200),(255,0,255))
for k,(a,o) in enumerate([(23,4),(490,4),(609,0),(805,7)]):
    q=Image.fromarray(orient(P[a],o).copy()).resize([4*s for s in Image.fromarray(orient(P[a],o).copy()).size],0) if 0 else Image.fromarray(orient(P[a],o).copy());im.paste(q,(k*60+4,10),q)
im.resize((1600,800),0).save('t.png')
