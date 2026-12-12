from PIL import Image; import os, numpy as np
fs=sorted(os.listdir('pieces'))
for f in fs:
    a=np.asarray(Image.open('pieces/'+f)).astype(float)
    bg=np.median(a.reshape(-1,3),axis=0)
    dark=(a.mean(2)<150)
    rows=np.where(dark.any(1))[0]
    print(f, bg, rows.min() if len(rows) else None, rows.max() if len(rows) else None, dark.sum())
