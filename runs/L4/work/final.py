from audit import *
L=fullL()
assert len(L)==256 and len(set(L.values()))==256
xs=[0]; 
for c in range(16): xs.append(xs[-1]+colw(c))
ys=[0]
for r in range(16): ys.append(ys[-1]+rowh(r))
sol={"pieces":{},"discard":[]}
M=Image.new('RGB',(xs[-1],ys[-1]),(255,255,255))
for i,(c,r) in L.items():
    o=ori(i); im=orient(load(fs[i]),*o)
    assert im.size==(colw(c),rowh(r)),(i,im.size,c,r)
    sol["pieces"][fs[i]]={"rot":int(o[0]),"flip":bool(o[1]),"x":xs[c],"y":ys[r]}
    M.paste(im,(xs[c],ys[r]))
json.dump(sol,open(D+'out/solution.json','w'),indent=1)
M.save(D+'out/reconstruction.png'); print(M.size)
