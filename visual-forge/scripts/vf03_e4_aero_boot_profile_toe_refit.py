"""VF-03 refinement E4: Aero profile boot TOE refit. The coverage plausibility check (max_enclosure_px=16)
found the v02 profile toes sit up to 17.7 px ahead of the approved boot: a genuine fit difference, which
occlusion must not hide (owner rule #3). Same deterministic row registration as the Varon weave refit:
in the foot rows, the boot's front P px are stretched so the toe lands DELTA px ahead of the v02 foot.
The rest of the boot (shaft, cuff, heel, sole thickness, leather) is unchanged. A new coverage mask is
built against the refit boot + trousers. 480x900 runtime frame."""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

VF = Path("E:/StarWars/visual-forge")
ST = VF / "refs/aero/starter"
OUT = VF / "vf03/aero-boots-v02fit/profile-toe-refit"; OUT.mkdir(parents=True, exist_ok=True)
W, H, FOOT_Y, P, DELTA, SMOOTH = 480, 900, 640, 40, 1.0, 2.0

boot = np.asarray(Image.open(ST / "profile-boots.webp").convert("RGBA")).astype(float)
trou = np.asarray(Image.open(ST / "profile-trousers.webp").convert("RGBA")).astype(float)
base = Image.open(VF / "aero/selected/aero_profile_lowerbody_v02.png").convert("RGB").resize((W, H), Image.LANCZOS)
sil = np.asarray(base).min(axis=2) < 235
ba = boot[..., 3] > 128
off = np.zeros(H)
for y in range(FOOT_Y, H):
    bx, wx = np.nonzero(sil[y])[0], np.nonzero(ba[y])[0]
    if len(bx) and len(wx):
        off[y] = max(0.0, wx.min() - (bx.min() - DELTA))     # profile faces screen-left: toe = min x
off = ndi.gaussian_filter1d(ndi.maximum_filter1d(off, 5), SMOOTH)
out = boot.copy(); xs = np.arange(W, dtype=float)
for y in range(FOOT_Y, H):
    wx = np.nonzero(boot[y, :, 3] > 8)[0]
    if not len(wx) or off[y] < 0.05:
        continue
    l, o = wx.min(), off[y]
    b0, b1 = l - o, l + P
    sx = xs.copy(); m = (xs >= b0 - 1) & (xs <= b1)
    sx[m] = l + (xs[m] - b1) * P / (P + o) + P
    for c in range(4):
        out[y, :, c] = np.interp(sx, xs, boot[y, :, c], left=0, right=0)
    keep = ~m; out[y, keep] = boot[y, keep]
res = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
pb = OUT / "aero_profile_boots_toe_refit_v02_cand_480x900.png"; res.save(pb)
res.resize((512, 960), Image.LANCZOS).save(OUT / "aero_profile_boots_toe_refit_v02_cand_512x960.png")
cov = np.maximum(out[..., 3], trou[..., 3])
clip = sil & (cov < 0.98 * 255); clip[:FOOT_Y] = False
clip = ndi.binary_dilation(clip, iterations=1) & (cov < 0.98 * 255); clip[:FOOT_Y] = False
pc = OUT / "aero_profile_boots_anatomy_coverage_toe_refit_480x900.png"
Image.fromarray((clip * 255).astype(np.uint8)).save(pc)
d = ndi.distance_transform_edt(cov < 128)
body = np.asarray(base).copy(); body[clip] = 255
before = Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), Image.fromarray(trou.astype(np.uint8))),
                               Image.fromarray(boot.astype(np.uint8))).convert("RGB")
after = Image.alpha_composite(Image.alpha_composite(Image.fromarray(body).convert("RGBA"),
                                                    Image.fromarray(trou.astype(np.uint8))), res).convert("RGB")
box = (150, 700, 360, 880)
sh = Image.new("RGB", (2 * 420 + 30, 360 + 30), "white"); dr = ImageDraw.Draw(sh)
for i, (lab, im) in enumerate((("approved boot on v02 (toes show)", before), ("toe-refit boot + coverage", after))):
    sh.paste(im.crop(box).resize((420, 360), Image.LANCZOS), (10 + i * 440, 28)); dr.text((12 + i * 440, 6), lab, fill="black")
sh.save(VF / "comparisons/aero/AERO_jedi_boot_profile_toe_refit.png")
info = {"max_toe_offset_px": float(off.max()), "clip_px": int(clip.sum()),
        "max_dist_hidden_to_equipment_px": float(d[clip].max()) if clip.any() else 0.0,
        "boot_sha256": hashlib.sha256(pb.read_bytes()).hexdigest(), "coverage_sha256": hashlib.sha256(pc.read_bytes()).hexdigest(),
        "params": {"FOOT_Y": FOOT_Y, "P": P, "DELTA": DELTA, "SMOOTH": SMOOTH}}
(OUT / "aero_profile_boot_toe_refit.json").write_text(json.dumps(info, indent=2))
print(info)
