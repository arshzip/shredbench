from tx import *
import itertools
F=T25.f;al='abcdefghijklmnopqrstuvwxyz ';w={c:F.getlength(c) for c in al}
ix={c:k for k,c in enumerate(CH)};U,B=lm(CH);o=[]
kt=F.getlength('k. T')
for n in(2,3,4,5):
  for t in itertools.product(al,repeat=n):
    l=sum(w[c] for c in t)
    if 52.6<l<54.4:
      if t[0]==' ' or t[-1]==' ':continue
      sc=sum(B[ix[a],ix[b]] for a,b in zip(' '+''.join(t),''.join(t)+'k'))
      if sc<18:o.append((sc,''.join(t)))
o.sort();out=[]
for sc,t in o:
  l=F.getlength(t+'k. T')-kt
  if 53.41<=l<=53.47: out.append(t+'k')
print(len(o),len(out));print(' '.join(out[:400]))
