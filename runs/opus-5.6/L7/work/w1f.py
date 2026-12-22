from beam import *
i=436
def start(i):
  r=RS[i]['b'];o,b=np.unravel_index(r.argmin(),r.shape);s=Asm();s.lim=None;s.place((0,0),i,o,0,0);s.lines=[(int(b-BO),'b')];return s
