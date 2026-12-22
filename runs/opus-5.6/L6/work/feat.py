import glob
from PIL import Image
import numpy as np
fs=sorted(f.split('/')[-1] for f in glob.glob('../pieces/*'))
P=[np.array(Image.open('../pieces/'+f).convert('RGBA')) for f in fs]
