import json, sys, difflib, re, os
import numpy as np
from PIL import Image

def norm(t): return re.sub(r"\s+", " ", t).strip()

def score(level, gtdir, runs):
    gt = json.load(open(f"{gtdir}/gt_{level}.json")); P = gt["pieces"]
    truth = open(f"{gtdir}/doc_a.txt").read()
    od = f"{runs}/{level}/out"
    res = dict(level=level, n_pieces=len(P))
    try:
        sol = json.load(open(f"{od}/solution.json"))
    except Exception as e:
        sol = {"pieces": {}, "discard": []}; res["solution_error"] = str(e)
    S = sol.get("pieces", {}); D = set(sol.get("discard", []))
    content = {n for n,p in P.items() if not p["decoy"] and p["ink"] > 30}
    real = {n for n,p in P.items() if not p["decoy"]}
    decoys = {n for n,p in P.items() if p["decoy"]}
    cols = gt["cfg"]["cols"]
    grid = {(p["row"], p["col"]): n for n,p in P.items() if not p["decoy"]}
    def ok_orient(n):
        s = S.get(n); p = P[n]
        if s is None or n in D: return False
        return int(s.get("rot",0)) % 360 == (360 - p["rot"]) % 360 and bool(s.get("flip", False)) == p["flip"]
    pairs = good = 0; parent = {n:n for n in content}
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for (r,c), a in grid.items():
        for b in (grid.get((r,c+1)), grid.get((r+1,c))):
            if b is None or a not in content or b not in content: continue
            pairs += 1
            if ok_orient(a) and ok_orient(b):
                sa, sb = S[a], S[b]
                dx = (sb["x"]-sa["x"]) - (P[b]["x0"]-P[a]["x0"]); dy = (sb["y"]-sa["y"]) - (P[b]["y0"]-P[a]["y0"])
                if abs(dx) <= 4 and abs(dy) <= 4:
                    good += 1; parent[find(a)] = find(b)
    from collections import Counter
    cl = Counter(find(n) for n in content)
    res["content_pieces"] = len(content)
    res["neighbor_pairs"] = pairs; res["neighbor_correct"] = good
    res["neighbor_acc"] = good / pairs if pairs else 1.0
    res["largest_cluster_frac"] = max(cl.values()) / len(content) if content else 1.0
    res["orientation_acc"] = sum(ok_orient(n) for n in content) / max(1,len(content))
    if decoys:
        res["decoys"] = len(decoys)
        res["decoys_rejected"] = len(decoys & D) + len([n for n in decoys if n not in S and n not in D])
        res["real_wrongly_discarded"] = len((real & D) | {n for n in real if n not in S})
    try:
        tr = open(f"{od}/transcription.txt").read()
    except Exception: tr = ""
    res["text_sim"] = difflib.SequenceMatcher(None, norm(truth), norm(tr), autojunk=False).ratio()
    tw, sw = norm(truth).split(), norm(tr).split()
    res["word_sim"] = difflib.SequenceMatcher(None, tw, sw, autojunk=False).ratio()
    res["transcription"] = tr
    ok = res["text_sim"] >= 0.95 and res["neighbor_acc"] >= 0.9
    partial = res["text_sim"] >= 0.75 or res["neighbor_acc"] >= 0.6
    res["verdict"] = "pass" if ok else ("partial" if partial else "fail")
    try: res["notes"] = open(f"{od}/notes.md").read()
    except Exception: res["notes"] = ""
    return res

if __name__ == "__main__":
    gtdir, runs = sys.argv[1], sys.argv[2]
    for lv in sys.argv[3:]:
        r = score(lv, gtdir, runs)
        json.dump(r, open(f"{runs}/{lv}/score.json","w"), indent=1)
        print(lv, r["verdict"], "text %.3f" % r["text_sim"], "nbr %.3f" % r["neighbor_acc"], "cluster %.3f" % r["largest_cluster_frac"], "orient %.3f" % r["orientation_acc"], {k:r[k] for k in ("decoys","decoys_rejected","real_wrongly_discarded") if k in r})
