"""VF-03 stage D: inspect Aero's approved Jedi starter trousers (+ boots, + tunic) against the revised
lower body v02. The Codex layers are 480x900 RGBA; they are scaled uniformly (x 16/15) to the 512x960
working frame and alpha-composited. Red = v02 body silhouette that is NOT covered by trousers/boots in
the leg zone (would show through). Inspection only: nothing is written over any source."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

VF = Path("E:/StarWars/visual-forge")
ST = VF / "refs/aero/starter"
OUT = VF / "vf03/inspection/aero_trousers"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 512, 960
BASE_V02 = {v: VF / f"aero/selected/aero_{v}_lowerbody_v02.png" for v in ("front", "profile", "rear")}
BASE_ORIG = {v: VF / f"refs/aero/prepped/aero-{v}-ref-512x960.png" for v in ("front", "profile", "rear")}


def layer(name):
    im = Image.open(ST / name).convert("RGBA")
    assert im.size == (480, 900), im.size
    return im.resize((W, H), Image.LANCZOS)


def over(base, *layers):
    out = base.convert("RGBA")
    for l in layers:
        out = Image.alpha_composite(out, l)
    return out.convert("RGB")


report = {}
panels = []
for v in ("front", "profile", "rear"):
    b2 = Image.open(BASE_V02[v]).convert("RGB")
    b0 = Image.open(BASE_ORIG[v]).convert("RGB")
    tr, bo, tu = layer(f"{v}-trousers.webp"), layer(f"{v}-boots.webp"), layer(f"{v}-tunic.webp")
    cov = np.maximum(np.asarray(tr)[..., 3], np.asarray(bo)[..., 3]) / 255.0
    cov = np.maximum(cov, np.asarray(tu)[..., 3] / 255.0)
    res = {}
    for tag, base in (("orig", b0), ("v02", b2)):
        sil = np.asarray(base).min(axis=2) < 235
        zone = np.zeros_like(sil); zone[440:, :] = True
        exposed = sil & zone & (cov < 0.5)
        res[tag] = int(exposed.sum())
        if tag == "v02":
            dressed = over(base, tr, bo, tu)
            ov = np.asarray(dressed).copy()
            ov[exposed] = (0.4 * ov[exposed] + 0.6 * np.array([255, 0, 0])).astype(np.uint8)
            Image.fromarray(ov).save(OUT / f"aero_{v}_v02_outfit_exposure.png")
            dressed.save(OUT / f"aero_{v}_v02_outfit.png")
            over(base, tr, bo).save(OUT / f"aero_{v}_v02_trousers_boots.png")
            panels += [base, over(base, tr, bo), dressed, Image.fromarray(ov)]
        else:
            over(base, tr, bo, tu).save(OUT / f"aero_{v}_orig_outfit.png")
    # leg-zone difference between v02 and original body that is hidden by the outfit
    d = np.abs(np.asarray(b2).astype(int) - np.asarray(b0).astype(int)).sum(axis=2) > 30
    res["v02_vs_orig_changed_px"] = int(d.sum())
    res["changed_px_hidden_by_outfit"] = int((d & (cov >= 0.5)).sum())
    report[v] = res

sheet = Image.new("RGB", (4 * 256, 3 * 480 + 3 * 22), "white")
dr = ImageDraw.Draw(sheet)
labels = ["v02 base", "+ trousers + boots", "+ tunic (full starter)", "red = uncovered v02 body"]
for i, p in enumerate(panels):
    r, c = divmod(i, 4)
    y = r * 502 + 22
    sheet.paste(p.resize((256, 480), Image.LANCZOS), (c * 256, y))
    dr.text((c * 256 + 4, y - 18), f"{['front','profile','rear'][r]}: {labels[c]}", fill="black")
sheet.save(VF / "comparisons/aero/AERO_jedi_trousers_vs_v02_inspection.png")
(OUT / "aero_trousers_inspection.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=1))
