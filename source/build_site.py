import json, base64, os, glob, shutil, sys
from PIL import Image
out = sys.argv[1]; os.makedirs(f"{out}/img", exist_ok=True)
D = json.load(open("report_data.json"))
def save_uri(uri, path):
    head, b = uri.split(",", 1); ext = "webp" if "webp" in head else "png"
    open(f"{path}.{ext}", "wb").write(base64.b64decode(b)); return os.path.basename(path) + "." + ext
D["docA"] = "img/" + save_uri(D["docA"], f"{out}/img/page"); D["docB"] = "img/" + save_uri(D["docB"], f"{out}/img/decoy")
for L in D["levels"]:
    L["atlas"] = "img/" + save_uri(L["atlas"], f"{out}/img/{L['id']}-pieces")
    fs = glob.glob(f"/tmp/shredlab/{L['id']}/pieces/*.png"); ims = [Image.open(f) for f in fs]
    ws = [i.size[0] for i in ims]; hs = [i.size[1] for i in ims]
    L["files"] = dict(mode=ims[0].mode, wmin=min(ws), wmax=max(ws), hmin=min(hs), hmax=max(hs),
                      kb=round(sum(os.path.getsize(f) for f in fs)/1024), example=os.path.basename(sorted(fs)[0]))
D["prompt"] = open("prompt_template.txt").read()
D.pop("truth", None)
open(f"{out}/data.js", "w").write("window.SHRED=" + json.dumps(D, separators=(",", ":")).replace("</", "<\\/") + ";\n")
for f in ("index.html", "app.js"): shutil.copy(f"site_src/{f}", f"{out}/{f}")
print({f: os.path.getsize(os.path.join(out, f))//1024 for f in os.listdir(out) if f != "img"}, sum(os.path.getsize(p) for p in glob.glob(f"{out}/img/*"))//1024)
