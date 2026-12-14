"""VF-03 stage B3: transparent cut-outs of the independent design master views (s31004) for the
equipment-only inspection. Key = distance from the flat studio background; largest component; holes
filled (the hollow neck/sleeve openings are dark garment interior and stay opaque); the faint sketched
leg lines below the hem are dropped by the largest-component rule."""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

SEL = Path("E:/StarWars/visual-forge/vf03/garment-master/selected")
OUT = Path("E:/StarWars/visual-forge/vf03/equipment/master"); OUT.mkdir(parents=True, exist_ok=True)
rep = {}
for n in ("front", "left_profile_mirrored", "left_profile_neutralized", "rear"):
    im = np.asarray(Image.open(SEL / f"vf03_shirt_master_{n}.png").convert("RGB")).astype(float)
    bg = np.median(np.concatenate([im[:4].reshape(-1, 3), im[:, :4].reshape(-1, 3)]), axis=0)
    d = np.sqrt(((im - bg) ** 2).sum(-1))
    fg = d > 22
    lab, k = ndi.label(fg)
    sizes = ndi.sum(np.ones_like(lab), lab, range(1, k + 1))
    fg = lab == 1 + int(np.argmax(sizes))
    fg = ndi.binary_fill_holes(ndi.binary_closing(fg, iterations=2))
    a = np.asarray(Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)))
    # de-fringe: pull edge colours away from the background
    af = a[..., None] / 255.0
    rgb = np.where(af > 0.05, (im - bg * (1 - af)) / np.maximum(af, 0.05), im).clip(0, 255)
    rgba = np.dstack([rgb, a]).astype(np.uint8)
    p = OUT / f"vf03_shirt_master_{n}_rgba.png"
    Image.fromarray(rgba, "RGBA").save(p)
    rep[n] = {"path": str(p), "size": list(rgba.shape[1::-1]),
              "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
# inspection sheet on checker
tiles = [Image.open(r["path"]) for r in rep.values()]
h = max(t.height for t in tiles); w = sum(t.width + 12 for t in tiles)
sheet = Image.new("RGB", (w, h), "white")
x = 0
for t in tiles:
    yy, xx = np.mgrid[0:t.height, 0:t.width]
    ch = np.where(((yy // 12 + xx // 12) % 2)[..., None] == 0, 205, 160).repeat(3, -1).astype(np.uint8)
    bgc = Image.fromarray(ch); bgc.paste(t, (0, 0), t)
    sheet.paste(bgc, (x, 0)); x += t.width + 12
sheet.save(Path("E:/StarWars/visual-forge/vf03/inspection/alpha/vf03_shirt_master_cutouts_checker.png"))
(OUT / "vf03_shirt_master_cutouts.json").write_text(json.dumps(rep, indent=2))
print(json.dumps(rep, indent=1))
