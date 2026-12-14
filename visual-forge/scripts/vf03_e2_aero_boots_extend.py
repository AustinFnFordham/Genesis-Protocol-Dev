"""VF-03 stage E2: corrected Aero starter BOOTS candidate for lower body v02 (deterministic).
Stage E (FLUX.1 Fill over the exposed-foot slivers) closed only 12-40% of them (log: boots_fix_log.json),
so this pass extends the APPROVED boot layer itself: every v02 foot pixel left uncovered below y=700 is
given the colour of the nearest approved boot pixel (Euclidean nearest, scipy EDT), darkened 12% as a
shadowed edge, then a 1 px smooth; alpha = 1 there. Existing boot pixels with alpha>=0.999 are kept
bit-exact (asserted). The design (cuff, shaft, sole, leather) is unchanged; only the footprint grows to
enclose the revised foot. Originals untouched; candidates at 512x960 and 480x900."""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

VF = Path("E:/StarWars/visual-forge")
ST = VF / "refs/aero/starter"
OUT = VF / "vf03/aero-boots-v02fit/candidates"; OUT.mkdir(parents=True, exist_ok=True)
CMP = VF / "comparisons/aero"
W, H, FOOT_Y = 512, 960, 700


def layer(name):
    return Image.open(ST / name).convert("RGBA").resize((W, H), Image.LANCZOS)


log, panels = {}, []
for v in ("front", "profile", "rear"):
    base = Image.open(VF / f"aero/selected/aero_{v}_lowerbody_v02.png").convert("RGB")
    tr, bo = layer(f"{v}-trousers.webp"), layer(f"{v}-boots.webp")
    b = np.asarray(bo).astype(float)
    cov = np.maximum(np.asarray(tr)[..., 3], b[..., 3]) / 255.0
    sil = np.asarray(base).min(axis=2) < 235
    expo = sil & (cov < 0.5); expo[:FOOT_Y] = False
    expo = ndi.binary_dilation(expo, iterations=1) & (cov < 0.9) & (np.arange(H)[:, None] >= FOOT_Y)
    solid = b[..., 3] >= 250
    _, (iy, ix) = ndi.distance_transform_edt(~solid, return_indices=True)
    fill = b[iy, ix, :3] * 0.88
    rgb = b[..., :3].copy()
    rgb[expo] = fill[expo]
    sm = ndi.uniform_filter(rgb, size=(3, 3, 1))
    rgb[expo] = sm[expo]
    a = b[..., 3].copy(); a[expo] = 255
    out = np.dstack([rgb, a]).clip(0, 255).astype(np.uint8)
    keep = b[..., 3] >= 254.9
    assert (out[keep] == np.asarray(bo)[keep]).all()
    boots = Image.fromarray(out, "RGBA")
    name = f"aero_{v}_boots_v02fit_cand_e2"
    boots.save(OUT / f"{name}_rgba_512x960.png")
    boots.resize((480, 900), Image.LANCZOS).save(OUT / f"{name}_rgba_480x900.png")
    before = Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), tr), bo).convert("RGB")
    after = Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), tr), boots).convert("RGB")
    after.save(OUT / f"{name}_dressed.png")
    cov2 = np.maximum(np.asarray(tr)[..., 3], out[..., 3]) / 255.0
    rem = sil & (cov2 < 0.5); rem[:FOOT_Y] = False
    log[v] = {"exposed_before": int((sil & (cov < 0.5))[FOOT_Y:].sum()), "exposed_after": int(rem.sum()),
              "extended_px": int(expo.sum()),
              "sha256_512": hashlib.sha256((OUT / f"{name}_rgba_512x960.png").read_bytes()).hexdigest()}
    box = (110, 620, 410, 960)
    panels += [before.crop(box), after.crop(box)]
sheet = Image.new("RGB", (6 * 300 + 50, 340 + 24), "white")
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for i, p in enumerate(panels):
    x = i * 300 + (i // 2) * 10
    sheet.paste(p, (x, 24))
    d.text((x + 4, 4), f"{['front','profile','rear'][i//2]} {'approved boots' if i % 2 == 0 else 'v02-fit candidate'}",
           fill="black")
sheet = sheet.resize((sheet.width * 3 // 2, sheet.height * 3 // 2), Image.LANCZOS)
sheet.save(CMP / "AERO_jedi_boots_v02fit_before_after.png")
(OUT / "aero_boots_v02fit_e2.json").write_text(json.dumps(log, indent=2))
print(json.dumps(log, indent=1))
