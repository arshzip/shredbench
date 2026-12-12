from PIL import Image, ImageOps
import numpy as np, os, json
D='/tmp/shredlab/L4/'
fs=sorted(os.listdir(D+'pieces'))
def load(f): return Image.open(D+'pieces/'+f).convert('RGB')
def orient(im,rot,flip):
    im=im.rotate(rot,expand=True)
    if flip: im=ImageOps.mirror(im)
    return im
def ink(im):
    a=np.asarray(im.convert('L')).astype(float)
    return np.clip((245-a)/200,0,1)
