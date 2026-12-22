from PIL import Image;import glob,os,numpy as np
fs=sorted(glob.glob('/tmp/shredlab/L7/pieces/*.png'));names=[os.path.basename(f) for f in fs]
P=[np.array(Image.open(f).convert('RGBA')) for f in fs]
