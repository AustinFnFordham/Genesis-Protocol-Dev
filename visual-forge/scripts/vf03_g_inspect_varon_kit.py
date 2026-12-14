"""VF-03 stage G: inspect Varon's Republic Weave + armor (VIS-08 production layers, read-only) against
his VF-02 selected anatomy (front: original prepped; profile: v01 shoulders; rear: VIS-08 rear anatomy
prepped). Layers are 480x900 RGBA, scaled x16/15 to the 512x960 frame. Red = selected-base body that no
kit layer covers (y >= 185, i.e. below the head). Inspection only."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

VF = Path("E:/StarWars/visual-forge")
KIT = Path("E:/StarWars/ui/01a256a8-d39c-78a0-ba1b-a86cebe22e6e/genesis-art-review/varon-vis08/production/layers")
OUT = VF / "vf03/inspection/varon_kit"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 512, 960
BASE = {"front": VF / "refs/varon/prepped/varon-front-ref-512x960.png",
        "profile": VF / "varon/selected/varon_profile_shoulders_v01.png",
        "rear": VF / "refs/varon/prepped/varon-rear-ref-512x960.png"}
ORDER = ["combat-weave", "leg-guards", "boots", "torso-plates", "forearm-guards", "utility-belt",
         "holster", "sling", "sidearm-stowed", "rifle-slung", "hand", "hair"]


def load(view, part):
    p = KIT / f"{view}-{part}.webp"
    if not p.exists():
        return None
    return Image.open(p).convert("RGBA").resize((W, H), Image.LANCZOS)


rep, rows = {}, []
for v in ("front", "profile", "rear"):
    kit_anat = load(v, "anatomy")
    sel = Image.open(BASE[v]).convert("RGB")
    layers = [l for l in (load(v, p) for p in ORDER) if l is not None]
    cov = np.zeros((H, W))
    for l in layers:
        if l is not None:
            cov = np.maximum(cov, np.asarray(l)[..., 3] / 255.0)
    res = {}
    for tag, base in (("kit_anatomy", kit_anat), ("selected", sel)):
        b = base.convert("RGBA") if tag == "selected" else Image.alpha_composite(
            Image.new("RGBA", (W, H), (255, 255, 255, 255)), base)
        dressed = b
        for l in layers:
            dressed = Image.alpha_composite(dressed, l)
        dressed = dressed.convert("RGB")
        sil = np.asarray(b.convert("RGB")).min(axis=2) < 235
        expo = sil & (cov < 0.5); expo[:185] = False
        res[f"{tag}_uncovered_px"] = int(expo.sum())
        ov = np.asarray(dressed).copy()
        ov[expo] = (0.35 * ov[expo] + 0.65 * np.array([255, 0, 0])).astype(np.uint8)
        dressed.save(OUT / f"varon_{v}_{tag}_kit.png")
        Image.fromarray(ov).save(OUT / f"varon_{v}_{tag}_kit_exposure.png")
        rows.append((f"{v}: {tag} + kit", Image.fromarray(ov)))
    # how far the selected base differs from the anatomy the kit was fitted on
    ka = np.asarray(Image.alpha_composite(Image.new("RGBA", (W, H), "white"), kit_anat).convert("RGB")).astype(int)
    d = np.abs(np.asarray(sel).astype(int) - ka).sum(axis=2) > 40
    res["selected_vs_kit_anatomy_changed_px"] = int(d.sum())
    rows.insert(len(rows) - 2, (f"{v}: selected base", sel))
    rep[v] = res

sheet = Image.new("RGB", (3 * 300, 3 * 562 + 10), "white")
dr = ImageDraw.Draw(sheet)
for i, (lab, im) in enumerate(rows):
    r, c = divmod(i, 3)
    sheet.paste(im.resize((300, 562), Image.LANCZOS), (c * 300, r * 562 + 18))
    dr.text((c * 300 + 4, r * 562 + 2), lab, fill="black")
(VF / "comparisons/varon").mkdir(parents=True, exist_ok=True)
sheet.save(VF / "comparisons/varon/VARON_republic_weave_kit_vs_selected_inspection.png")
(OUT / "varon_kit_inspection.json").write_text(json.dumps(rep, indent=2))
print(json.dumps(rep, indent=1))
