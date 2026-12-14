"""VF-03 refinement H: refit Varon's Republic Weave PROFILE layer to the selected v01 profile anatomy
(broader shoulder, trapezius and upper back). Owner request 2026-12-12: preserve the approved design,
materials and the front/rear representations.
Method (deterministic landmark registration, no generation): per row y in [Y0, Y1], compare the v01 body
extent with the approved weave's alpha extent. Where the body passes the weave edge, the outer P px of
the weave on that side are stretched horizontally so the weave edge lands DELTA px outside the body
contour. Row offsets are smoothed vertically, so the contour stays continuous. The ink edge, texture and
seams are preserved: they are resampled, never painted. The source layer is read-only; outputs are
candidates at 480x900 (runtime) and 512x960."""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

VF = Path("E:/StarWars/visual-forge")
KIT = Path("E:/StarWars/ui/01a256a8-d39c-78a0-ba1b-a86cebe22e6e/genesis-art-review/varon-vis08/production/layers")
OUT = VF / "vf03/varon-weave-refit"; OUT.mkdir(parents=True, exist_ok=True)
BASE = VF / "varon/selected/varon_profile_shoulders_v01.png"
W, H = 480, 900                       # work in the runtime frame of the layer
Y0, Y1, P, DELTA, SMOOTH = 170, 450, 24, 2.0, 4.0
ORDER = ["combat-weave", "leg-guards", "boots", "torso-plates", "forearm-guards", "utility-belt",
         "holster", "sling", "sidearm-stowed", "rifle-slung", "hand", "hair"]

src = KIT / "profile-combat-weave.webp"
weave = np.asarray(Image.open(src).convert("RGBA")).astype(float)
base = Image.open(BASE).convert("RGB").resize((W, H), Image.LANCZOS)
sil = np.asarray(base).min(axis=2) < 235
wa = weave[..., 3] > 128

back_off = np.zeros(H); front_off = np.zeros(H)
for y in range(Y0, Y1 + 1):
    bx = np.nonzero(sil[y])[0]; wx = np.nonzero(wa[y])[0]
    if not len(bx) or not len(wx):
        continue
    back_off[y] = max(0.0, bx.max() + DELTA - wx.max())
    front_off[y] = max(0.0, wx.min() - (bx.min() - DELTA))
back_off = ndi.gaussian_filter1d(ndi.maximum_filter1d(back_off, 5), SMOOTH)
front_off = ndi.gaussian_filter1d(ndi.maximum_filter1d(front_off, 5), SMOOTH)

out = weave.copy()
xs = np.arange(W, dtype=float)
for y in range(Y0 - 3 * int(SMOOTH), min(H, Y1 + 3 * int(SMOOTH))):
    wx = np.nonzero(weave[y, :, 3] > 8)[0]
    if not len(wx):
        continue
    l, r = wx.min(), wx.max()
    src_x = xs.copy()
    ob, of = back_off[y], front_off[y]
    if ob > 0.05:   # back = screen-right side (profile faces screen-left)
        a0, a1 = r - P, r + ob           # destination span [a0, a1] samples source [r-P, r]
        m = (xs >= a0) & (xs <= a1 + 1)
        src_x[m] = (r - P) + (xs[m] - a0) * P / (P + ob)
    if of > 0.05:
        b0, b1 = l - of, l + P
        m = (xs >= b0 - 1) & (xs <= b1)
        src_x[m] = l + (xs[m] - b1) * P / (P + of) + P
    for c in range(4):
        out[y, :, c] = np.interp(src_x, xs, weave[y, :, c], left=0, right=0)
    # outside the stretched spans the row is unchanged
    keep = ~(((xs >= r - P) & (xs <= r + ob + 1)) | ((xs >= l - of - 1) & (xs <= l + P)))
    out[y, keep] = weave[y, keep]
res = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
p480 = OUT / "varon_profile_combat_weave_refit_v01anat_cand_480x900.png"
res.save(p480)
res.resize((512, 960), Image.LANCZOS).save(OUT / "varon_profile_combat_weave_refit_v01anat_cand_512x960.png")

# coverage check with the whole kit, before vs after
def kit(weave_img):
    layers = [weave_img] + [Image.open(KIT / f"profile-{p}.webp").convert("RGBA") for p in ORDER[1:]
                            if (KIT / f"profile-{p}.webp").exists()]
    cov = np.zeros((H, W))
    dressed = base.convert("RGBA")
    for l in layers:
        cov = np.maximum(cov, np.asarray(l)[..., 3] / 255.0); dressed = Image.alpha_composite(dressed, l)
    expo = sil & (cov < 0.5); expo[:175] = False
    return dressed.convert("RGB"), expo

before, eb = kit(Image.open(src).convert("RGBA"))
after, ea = kit(res)
def red(im, e):
    a = np.asarray(im).copy(); a[e] = (0.35 * a[e] + 0.65 * np.array([255, 0, 0])).astype(np.uint8); return Image.fromarray(a)
crop = (150, 150, 380, 520)
tiles = [("approved weave on v01 (red = body shows)", red(before, eb).crop(crop)),
         ("refit candidate on v01", red(after, ea).crop(crop)),
         ("refit candidate, clean", after.crop(crop))]
sh = Image.new("RGB", (3 * 230 * 2 + 40, 370 * 2 + 30), "white"); d = ImageDraw.Draw(sh)
for i, (lab, t) in enumerate(tiles):
    sh.paste(t.resize((460, 740), Image.LANCZOS), (i * 480 + 10, 30)); d.text((i * 480 + 12, 8), lab, fill="black")
sh.save(VF / "comparisons/varon/VARON_profile_weave_refit_before_after.png")
after.save(OUT / "varon_profile_v01_full_kit_refit_preview_480x900.png")
# changed pixels confined to the outer spans
chg = (np.abs(out - weave).sum(axis=2) > 0)
info = {"source_layer": str(src), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "anatomy": str(BASE), "params": {"Y0": Y0, "Y1": Y1, "P": P, "DELTA": DELTA, "SMOOTH": SMOOTH},
        "max_back_offset_px": float(back_off.max()), "max_front_offset_px": float(front_off.max()),
        "uncovered_body_px_before": int(eb.sum()), "uncovered_body_px_after": int(ea.sum()),
        "changed_px": int(chg.sum()),
        "candidate_sha256_480": hashlib.sha256(p480.read_bytes()).hexdigest(),
        "front_rear_layers": "unchanged (not touched)"}
(OUT / "varon_weave_profile_refit.json").write_text(json.dumps(info, indent=2))
print(json.dumps(info, indent=1))
