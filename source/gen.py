import json, os, secrets, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 1010
PAPER = (250, 248, 240); INK = (32, 32, 38)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

DOC_A = [
 ("h", "Notes from the Night Ferry"),
 ("s", "Crossing log, vessel Marigold, 14 March"),
 ("p", "The Marigold left the eastern pier at 11:42 with nineteen passengers, two cyclists, and a crate of oranges nobody would claim. The wind came from the north-west at roughly twelve knots, which the captain called friendly and the cook called a nuisance for soup."),
 ("p", "Halfway across, the radar showed a small contact drifting without lights. We slowed to four knots and found a rowing boat tied to an empty buoy, its oars stowed neatly and a thermos still warm on the bench. No one answered our calls. We logged the position and reported it to the harbour office."),
 ("p", "Items recovered from the rowing boat:"),
 ("l", "1. One thermos of sweet black tea"),
 ("l", "2. A paperback atlas with page 88 folded"),
 ("l", "3. A brass key stamped with the letters K-7"),
 ("l", "4. Twelve coins, none of them local"),
 ("p", "We arrived at the western terminal at 02:15, forty minutes late. The oranges, finally, were given to the crew."),
]
DOC_B = [
 ("h", "Grandmother's Lemon Cake"),
 ("s", "Serves eight, if nobody is greedy"),
 ("p", "Cream the butter and sugar until pale, then beat in the eggs one at a time. Fold in the flour gently and add the zest of three lemons. Bake in a moderate oven for about forty minutes, until a skewer comes out clean and the kitchen smells of summer."),
 ("p", "For the glaze, stir icing sugar into the juice of one lemon and pour it over the cake while it is still warm. Let it rest on the windowsill and guard it from the neighbours."),
 ("l", "1. Use unwaxed lemons if you can"),
 ("l", "2. Never open the oven door early"),
 ("p", "This recipe was copied from a card kept in a biscuit tin since 1961."),
]

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def render(doc):
    img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
    fh = ImageFont.truetype(SERIFB, 40); fs = ImageFont.truetype(SERIF, 22)
    fp = ImageFont.truetype(SERIF, 25)
    x0, y, width = 80, 90, W - 160
    lines_out = []; prev = None
    for kind, text in doc:
        if kind == "h":
            d.text((x0, y), text, font=fh, fill=INK); y += 62; lines_out.append(text)
        elif kind == "s":
            d.text((x0, y), text, font=fs, fill=(90, 90, 100)); y += 34
            d.line((x0, y, W - 80, y), fill=(150, 150, 160), width=2); y += 36; lines_out.append(text)
        elif kind == "p":
            if prev == "l": y += 22
            for ln in wrap(d, text, fp, width):
                d.text((x0, y), ln, font=fp, fill=INK); y += 38; lines_out.append(ln)
            y += 22
        elif kind == "l":
            d.text((x0 + 30, y), text, font=fp, fill=INK); y += 38; lines_out.append(text)
        prev = kind
    return img, "\n".join(lines_out), y

def boundaries(n, length, cell, amp, rng):
    # n-1 internal boundaries, each an array over `length`
    out = []
    for c in range(1, n):
        if amp == 0:
            out.append(np.full(length, c * cell, dtype=float)); continue
        walk = np.cumsum(rng.normal(0, 1, length))
        k = max(3, int(cell * 0.6)); ker = np.ones(k) / k
        walk = np.convolve(walk - walk.mean(), ker, mode="same")
        walk = walk / (np.abs(walk).max() + 1e-9) * amp
        out.append(c * cell + walk)
    return out

def labels(cols, rows, jag, rng):
    cw, rh = W / cols, H / rows
    vb = boundaries(cols, H, cw, jag * cw, rng)   # x = f(y)
    hb = boundaries(rows, W, rh, jag * rh, rng)   # y = f(x)
    xs = np.arange(W)[None, :]; ys = np.arange(H)[:, None]
    col = np.zeros((H, W), int); row = np.zeros((H, W), int)
    for b in vb: col += (xs >= b[:, None])
    for b in hb: row += (ys >= b[None, :])
    return row * cols + col, cols, rows

def erode(mask, k):
    m = mask.copy()
    for _ in range(k):
        p = np.pad(m, 1, constant_values=False)
        m = p[1:-1,1:-1] & p[:-2,1:-1] & p[2:,1:-1] & p[1:-1,:-2] & p[1:-1,2:]
    return m

def shred(img, cols, rows, jag, rot, flip, kerf, noise, rng, decoy=False, keep_frac=1.0):
    arr = np.array(img)
    lab, _, _ = labels(cols, rows, jag, rng)
    pieces = []
    ids = list(range(cols * rows))
    if keep_frac < 1.0:
        ids = rng.choice(ids, int(len(ids) * keep_frac), replace=False).tolist()
    for pid in ids:
        m = lab == pid
        if not m.any(): continue
        yy, xx = np.where(m); y0, y1, x0, x1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1
        crop = arr[y0:y1, x0:x1].astype(float)
        mk = m[y0:y1, x0:x1]
        if kerf: mk = erode(mk, kerf)
        if noise:
            crop = crop + rng.normal(0, noise, crop.shape) + rng.uniform(-noise, noise)
        crop = np.clip(crop, 0, 255).astype(np.uint8)
        rgba = np.dstack([crop, (mk * 255).astype(np.uint8)])
        ink = int(((crop.astype(int).sum(2) < 450) & mk).sum())
        f = bool(flip and rng.random() < 0.5)
        k = int(rng.integers(0, 4)) if rot else 0
        if f: rgba = rgba[:, ::-1]
        rgba = np.rot90(rgba, k)
        r, c = divmod(pid, cols)
        pieces.append(dict(img=rgba, x0=int(x0), y0=int(y0), w=int(x1-x0), h=int(y1-y0),
                           rot=90*k, flip=f, decoy=decoy, row=int(r), col=int(c), ink=ink,
                           rgba_mode=bool(jag or kerf)))
    return pieces

LEVELS = {
 "L1": dict(cols=6,  rows=1,  jag=0,    rot=False, flip=False, kerf=0, noise=0, decoy=0,
            label="Wide strip-cut", desc="6 vertical strips, shuffled"),
 "L2": dict(cols=30, rows=1,  jag=0,    rot=False, flip=False, kerf=0, noise=0, decoy=0,
            label="Fine strip-cut", desc="30 narrow vertical strips (33 px), shuffled"),
 "L3": dict(cols=10, rows=10, jag=0,    rot=False, flip=False, kerf=0, noise=0, decoy=0,
            label="Cross-cut", desc="100 rectangular chips (100 x 101 px)"),
 "L4": dict(cols=16, rows=16, jag=0,    rot=True,  flip=False, kerf=0, noise=0, decoy=0,
            label="Micro-cut + rotation", desc="256 chips (62 x 63 px), each randomly rotated 0/90/180/270"),
 "L5": dict(cols=16, rows=16, jag=0.22, rot=True,  flip=True,  kerf=0, noise=0, decoy=0.5,
            label="Confetti + decoys", desc="256 jagged confetti pieces, rotated and mirrored, plus 128 decoy pieces from a second page"),
 "L6": dict(cols=25, rows=25, jag=0.22, rot=True,  flip=True,  kerf=2, noise=6, decoy=0.5,
            label="Fine confetti + kerf loss", desc="625 jagged pieces (~40 px), rotated and mirrored, 2 px lost along every cut, sensor noise, 312 decoys"),
 "L7": dict(cols=40, rows=40, jag=0.25, rot=True,  flip=True,  kerf=3, noise=10, decoy=0.5,
            label="Dust", desc="1600 jagged pieces (~25 px), rotated and mirrored, 3 px lost along every cut, heavy noise, 800 decoys"),
}

if __name__ == "__main__":
    out = sys.argv[1]; runs = sys.argv[2]; which = sys.argv[3:] or list(LEVELS)
    os.makedirs(out, exist_ok=True)
    A, ta, ya = render(DOC_A); B, tb, yb = render(DOC_B)
    A.save(f"{out}/doc_a.png"); B.save(f"{out}/doc_b.png")
    open(f"{out}/doc_a.txt", "w").write(ta); open(f"{out}/doc_b.txt", "w").write(tb)
    print("doc heights used", ya, yb)
    for name in which:
        cfg = LEVELS[name]; rng = np.random.default_rng(abs(hash(name)) % 2**32 + 7)
        P = shred(A, cfg["cols"], cfg["rows"], cfg["jag"], cfg["rot"], cfg["flip"], cfg["kerf"], cfg["noise"], rng)
        if cfg["decoy"]:
            P += shred(B, cfg["cols"], cfg["rows"], cfg["jag"], cfg["rot"], cfg["flip"], cfg["kerf"], cfg["noise"], rng, decoy=True, keep_frac=cfg["decoy"])
        random.Random(name).shuffle(P)
        pdir = f"{runs}/{name}/pieces"; os.makedirs(pdir, exist_ok=True)
        os.makedirs(f"{runs}/{name}/out", exist_ok=True)
        gt = {}
        for p in P:
            fn = secrets.token_hex(5) + ".png"
            im = p.pop("img")
            Image.fromarray(im if p["rgba_mode"] else im[..., :3]).save(f"{pdir}/{fn}")
            gt[fn] = p
        json.dump(dict(level=name, cfg=cfg, pieces=gt), open(f"{out}/gt_{name}.json", "w"))
        print(name, len(P), "pieces")
