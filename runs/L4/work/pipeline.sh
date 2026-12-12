cd /tmp/shredlab/L4/out
python3 c3.py && python3 solve.py 1.0 >/dev/null && cp clusters.json cl10.json && python3 - <<'PY'
import json
OJ=json.load(open('/tmp/shredlab/L4/out/orient.json'))
C=json.load(open('/tmp/shredlab/L4/out/cl10.json'))
have={p[0] for c in C for p in c}
for f,o in OJ['orient'].items():
    if f in have or f in OJ['eight']: continue
    C.append([[f,o,0,0]])
json.dump(C,open('/tmp/shredlab/L4/out/cl10s.json','w'))
PY
python3 merge.py cl10s.json 0.95 m2.json && python3 merge.py m2.json 1.0 m3.json
