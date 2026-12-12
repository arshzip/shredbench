from PIL import Image;import os,numpy as np
fs=sorted(os.listdir('/tmp/shredlab/L3/pieces'))
A={f:np.array(Image.open('/tmp/shredlab/L3/pieces/'+f).convert('L')).astype(float) for f in fs}
