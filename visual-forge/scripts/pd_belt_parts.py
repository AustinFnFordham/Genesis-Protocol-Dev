"""Cut the belt components out of the beltparts design masters (lossless RGBA art, sources kept separate)."""
from pathlib import Path
import numpy as np, cv2, json, hashlib
from PIL import Image
M = Path("E:/StarWars/visual-forge/paperdoll/equipment/masters")
OUT = Path("E:/StarWars/visual-forge/paperdoll/equipment/belt/art"); OUT.mkdir(parents=True, exist_ok=True)
# (source seed, box x0,y0,x1,y1) chosen by eye from the masters; faces in the masters are ignored
PARTS = {"strap_texture": ("81002", (60, 135, 920, 260)), "buckle": ("81002", (75, 410, 395, 630)),
         "clip": ("81001", (625, 525, 760, 770)), "holster": ("81001", (1060, 350, 1395, 895))}
def cut(seed, box):
    im = np.asarray(Image.open(M / f"pd_master_beltparts_s{seed}_00.png").convert("RGB"))
    x0, y0, x1, y1 = box; c = im[y0:y1, x0:x1].copy()
    g = c.astype(int); bgc = np.median(np.concatenate([g[0], g[-1], g[:, 0], g[:, -1]]), 0)
    d = np.abs(g - bgc).sum(-1); fg = (d > 30).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, 8)
    keep = np.zeros_like(fg)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] > 2000: keep[lab == k] = 1
    cnts, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    keep = np.zeros_like(keep); cv2.drawContours(keep, cnts, -1, 1, -1)
    keep = cv2.erode(keep, np.ones((3, 3), np.uint8))
    a = cv2.GaussianBlur(keep.astype(np.float32) * 255, (3, 3), 0).astype(np.uint8)
    ys, xs = np.where(keep); c = np.dstack([c, a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return c
meta = {}
for name, (seed, box) in PARTS.items():
    c = cut(seed, box)
    if name == "strap_texture":  # strap: keep the straight middle run only (ends are the master's strap tips)
        h, w = c.shape[:2]; c = c[:, int(w * 0.08):int(w * 0.92)]
        ys = np.where(c[..., 3].min(1) > 200)[0]; c = c[ys.min():ys.max() + 1]; c[..., 3] = 255
    p = OUT / f"belt_{name}.png"; Image.fromarray(c, "RGBA").save(p)
    meta[name] = {"file": p.name, "source": f"pd_master_beltparts_s{seed}_00.png", "box": box, "size_px": list(c.shape[1::-1]),
                  "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
json.dump(meta, open(OUT / "belt_parts.json", "w"), indent=1); print(json.dumps(meta, indent=1))
