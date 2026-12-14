"""VF-03 stage B: select the garment design master (s31004) and cut its three views.
The candidate file is copied byte-for-byte; view crops are derivatives. The side view as generated
faces screen-right (shows the garment's right side); a horizontally mirrored copy is made as the
anatomical-left reference (the design is bilaterally symmetric, so the mirror is a faithful left view;
recorded as a derivation, not as an original generation)."""
import hashlib, json, shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps

VF = Path("E:/StarWars/visual-forge")
CAND = VF / "vf03/garment-master/candidates/vf03_master3v_qwen_s31004_00.png"
SEL = VF / "vf03/garment-master/selected"
SEL.mkdir(parents=True, exist_ok=True)

master = SEL / "vf03_shirt_master_s31004_3view.png"
if not master.exists():
    shutil.copy2(CAND, master)
img = Image.open(master).convert("RGB")
a = np.asarray(img).astype(int)
bg = np.median(a[:20, :, :].reshape(-1, 3), axis=0)
fg = (np.abs(a - bg).sum(axis=2) > 40)
cols = fg.sum(axis=0) > 3
# split into 3 runs of foreground columns
runs, inrun = [], False
for x, c in enumerate(cols):
    if c and not inrun:
        start, inrun = x, True
    elif not c and inrun:
        if x - start > 80:
            runs.append((start, x))
        inrun = False
if inrun:
    runs.append((start, len(cols)))
assert len(runs) == 3, runs
names = ["front", "side_right_as_generated", "rear"]
info = {"source": str(CAND), "copied_to": str(master), "views": {}}
for (x0, x1), n in zip(runs, names):
    rows = np.where(fg[:, x0:x1].sum(axis=1) > 3)[0]
    y0, y1 = rows.min(), rows.max() + 1
    pad = 12
    box = tuple(int(v) for v in (max(0, x0 - pad), max(0, y0 - pad), min(img.width, x1 + pad), min(img.height, y1 + pad)))
    crop = img.crop(box)
    p = SEL / f"vf03_shirt_master_{n}.png"
    crop.save(p)
    info["views"][n] = {"box": box, "path": str(p)}
side = Image.open(SEL / "vf03_shirt_master_side_right_as_generated.png")
ImageOps.mirror(side).save(SEL / "vf03_shirt_master_left_profile_mirrored.png")
info["views"]["left_profile_mirrored"] = {"derived_from": "side_right_as_generated", "op": "horizontal mirror",
                                          "path": str(SEL / "vf03_shirt_master_left_profile_mirrored.png")}
for p in sorted(SEL.glob("*.png")):
    info.setdefault("sha256", {})[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
(SEL / "vf03_shirt_master_selection.json").write_text(json.dumps(info, indent=2))
print(json.dumps(info["views"], indent=1))

