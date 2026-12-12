import json, base64, io, random, re, collections
import numpy as np
from PIL import Image
GT = "secret/gt"; RUNS = "/tmp/shredlab"
from score import score, norm

def b64(im, fmt="PNG"):
    buf = io.BytesIO(); im.save(buf, fmt, **({"quality":72,"method":6} if fmt=="WEBP" else {"optimize":True})); return "data:image/%s;base64,%s" % (fmt.lower(), base64.b64encode(buf.getvalue()).decode())

def words_recovered(truth, tr):
    a = collections.Counter(re.findall(r"[A-Za-z0-9:'-]+", truth)); b = collections.Counter(re.findall(r"[A-Za-z0-9:'-]+", tr))
    return sum((a & b).values()) / sum(a.values())

meta = {
 "L1": dict(secs=43, tools=7, code=50, conf="99%"),
 "L2": dict(secs=88, tools=12, code=70, conf="99%"),
 "L3": dict(secs=260, tools=29, code=50, conf="97%"),
 "L4": dict(secs=1768, tools=159, code=45, conf="90%"),
 "L5": dict(secs=540, tools=51, code=90, conf="95%"),
 "L6": dict(secs=3615, tools=230, code=60, conf="80% text, 40% placement"),
 "L7": dict(secs=4140, tools=86, code=85, conf="1%"),
}
summ = {
 "L1": "Looked at a montage of the strips, read the title fragments to guess the order, then confirmed it with edge-difference scores.",
 "L2": "Scored every strip edge against every other, found one clean 21-strip chain, then placed the blank margin strips by reading the text and following the grey rule under the subtitle.",
 "L3": "Grouped chips into rows by where text lines sit inside each chip, then ordered each row by reading word fragments across the cuts (raw edge matching was too unreliable).",
 "L4": "Fixed each chip's orientation with ink projections and letter templates, noticed that chip sizes (62/63 px) encode the grid, then ordered rows by reading. It swapped the closing paragraph above the list.",
 "L5": "Traced each piece's outline and found that neighbouring jagged edges match exactly in shape. Assembled 251 pieces purely from shape, filled 5 holes, rotated the page upright by eye and threw out every decoy.",
 "L6": "Matched edge shapes and ink across all 8 orientations, grew clusters from 2x2 loops, oriented clusters by eye and merged them by reading. Placed 511 of 937 pieces; the rest went to the discard pile, real pieces included.",
 "L7": "Compared every edge of every piece in all 8 orientations with three different matchers. The best match was rarely better than the runner-up, per-piece brightness hid any shading clues, and the merges mixed text running in different directions.",
}
out = {"levels": []}
src = __import__("importlib").import_module("secret.gen") if False else None
exec(open("secret/gen.py").read().split('if __name__ == "__main__":')[0].split("def wrap")[0] + "\nLEVELS=None", g := {})
LV = {}
exec(open("secret/gen.py").read().split("LEVELS = ")[1].split('if __name__')[0].join(["LV = ", ""]) if False else "LV = " + open("secret/gen.py").read().split("LEVELS = ")[1].split('if __name__')[0], {}, ns := {})
LV = ns["LV"]
truth = open(f"{GT}/doc_a.txt").read()
for lv in ["L1","L2","L3","L4","L5","L6","L7"]:
    gt = json.load(open(f"{GT}/gt_{lv}.json")); P = gt["pieces"]
    sol = json.load(open(f"{RUNS}/{lv}/out/solution.json")); S = sol.get("pieces", {}); D = set(sol.get("discard", []))
    sc = score(lv, GT, RUNS)
    # recompute clusters for per-piece status
    content = {n for n,p in P.items() if not p["decoy"] and p["ink"] > 30}
    grid = {(p["row"],p["col"]): n for n,p in P.items() if not p["decoy"]}
    def ok(n):
        s = S.get(n); p = P[n]
        return s is not None and n not in D and int(s.get("rot",0))%360 == (360-p["rot"])%360 and bool(s.get("flip",False)) == p["flip"]
    par = {n:n for n in content}
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for (r,c),a in grid.items():
        for b in (grid.get((r,c+1)), grid.get((r+1,c))):
            if b and a in content and b in content and ok(a) and ok(b):
                if abs((S[b]["x"]-S[a]["x"])-(P[b]["x0"]-P[a]["x0"]))<=4 and abs((S[b]["y"]-S[a]["y"])-(P[b]["y0"]-P[a]["y0"]))<=4: par[f(a)]=f(b)
    big = collections.Counter(f(n) for n in content).most_common(1)[0][0]
    names = list(P); random.Random(lv).shuffle(names)
    ims = [Image.open(f"{RUNS}/{lv}/pieces/{n}").convert("RGBA") for n in names]
    # shelf pack
    maxw = 1400 if lv not in ("L1","L2") else 99999
    x=y=rowh=0; pos=[]
    for im in ims:
        w,h = im.size
        if x + w > maxw: x=0; y+=rowh+1; rowh=0
        pos.append((x,y)); x+=w+1; rowh=max(rowh,h)
    AW = max(p[0]+im.size[0] for p,im in zip(pos,ims)); AH = max(p[1]+im.size[1] for p,im in zip(pos,ims))
    atlas = Image.new("RGBA",(AW,AH),(0,0,0,0))
    for (px,py),im in zip(pos,ims): atlas.paste(im,(px,py))
    rows=[]
    for n,(px,py),im in zip(names,pos,ims):
        p=P[n]; s=S.get(n)
        placed = s is not None and n not in D
        if p["decoy"]: st = 3 if not placed else 4
        elif not placed: st = 5
        elif n not in content: st = 0
        else: st = 1 if f(n)==big else 2
        rows.append([px,py,im.size[0],im.size[1], int(s["rot"])%360 if placed else -1, 1 if placed and s.get("flip") else 0,
                     int(s["x"]) if placed else 0, int(s["y"]) if placed else 0, st])
    cfg = LV[lv]
    tr = sc["transcription"]
    out["levels"].append(dict(id=lv, label=cfg["label"], desc=cfg["desc"], n=len(P), atlas=b64(atlas, "WEBP") if lv in ("L6","L7") else b64(atlas),
        pieces=rows, text_sim=round(sc["text_sim"],3), word_rec=round(words_recovered(truth,tr),3),
        nbr=round(sc["neighbor_acc"],3), cluster=round(sc["largest_cluster_frac"],3), orient=round(sc["orientation_acc"],3),
        decoys=sc.get("decoys",0), decoys_rej=sc.get("decoys_rejected",0), real_disc=sc.get("real_wrongly_discarded",0),
        verdict=sc["verdict"], transcription=tr, method=summ[lv], **meta[lv]))
    print(lv, AW, AH, len(out["levels"][-1]["atlas"])//1024, "KB", sc["verdict"], round(words_recovered(truth,tr),3))
docA = Image.open(f"{GT}/doc_a.png"); docB = Image.open(f"{GT}/doc_b.png")
out["docA"] = b64(docA.convert("RGB").resize((500,505)).convert("P", palette=Image.ADAPTIVE, colors=32))
out["docB"] = b64(docB.convert("RGB").resize((500,505)).convert("P", palette=Image.ADAPTIVE, colors=32))
out["truth"] = truth
json.dump(out, open("report_data.json","w"), separators=(",",":"))
import os; print("total", os.path.getsize("report_data.json")//1024, "KB")
