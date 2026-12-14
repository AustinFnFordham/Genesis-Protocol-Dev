"""VF-03 stage E3: render-time ANATOMY CLIP for Aero's approved boots on lower body v02 (profile primary;
front/rear produced too for comparison). The E2 boot extension is rejected for profile (the v02 toes sit
above/ahead of the boot vamp, so extending the boot made a lump). Here the approved boot is untouched; a
clip mask (white = hide body pixel while the boots are equipped) removes the v02 foot pixels that lie
outside the boot+trouser footprint below y=700. No permanent cut to the anatomy master."""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

VF = Path("E:/StarWars/visual-forge")
ST = VF / "refs/aero/starter"
OUT = VF / "vf03/aero-boots-v02fit/clip"; OUT.mkdir(parents=True, exist_ok=True)
W, H, FOOT_Y = 512, 960, 700


def layer(n):
    return Image.open(ST / n).convert("RGBA").resize((W, H), Image.LANCZOS)


log, panels = {}, []
for v in ("front", "profile", "rear"):
    base = Image.open(VF / f"aero/selected/aero_{v}_lowerbody_v02.png").convert("RGB")
    tr, bo = layer(f"{v}-trousers.webp"), layer(f"{v}-boots.webp")
    cov = np.maximum(np.asarray(tr)[..., 3], np.asarray(bo)[..., 3]) / 255.0
    sil = np.asarray(base).min(axis=2) < 235
    clip = sil & (cov < 0.98); clip[:FOOT_Y] = False
    clip = ndi.binary_dilation(clip, iterations=1) & (cov < 0.98)
    clip[:FOOT_Y] = False
    Image.fromarray((clip * 255).astype(np.uint8)).save(OUT / f"aero_{v}_boots_anatomy_clip_512x960.png")
    Image.fromarray((clip * 255).astype(np.uint8)).resize((480, 900), Image.NEAREST) \
        .save(OUT / f"aero_{v}_boots_anatomy_clip_480x900.png")
    body = np.asarray(base).copy(); body[clip] = 255          # preview: clipped body on white canvas
    clipped = Image.fromarray(body)
    before = Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), tr), bo).convert("RGB")
    after = Image.alpha_composite(Image.alpha_composite(clipped.convert("RGBA"), tr), bo).convert("RGB")
    after.save(OUT / f"aero_{v}_v02_boots_clipped_dressed.png")
    rem = sil & (cov < 0.5) & ~clip; rem[:FOOT_Y] = False
    log[v] = {"clipped_px": int(clip.sum()), "exposed_after": int(rem.sum()),
              "sha256_clip": hashlib.sha256((OUT / f"aero_{v}_boots_anatomy_clip_512x960.png").read_bytes()).hexdigest()}
    box = (110, 620, 410, 960)
    panels += [before.crop(box), after.crop(box)]
sheet = Image.new("RGB", (6 * 300 + 30, 364), "white"); d = ImageDraw.Draw(sheet)
for i, p in enumerate(panels):
    x = i * 300 + (i // 2) * 10
    sheet.paste(p, (x, 24))
    d.text((x + 4, 4), f"{['front','profile','rear'][i//2]} {'approved boots on v02' if i % 2 == 0 else 'approved boots + anatomy clip'}", fill="black")
sheet.resize((sheet.width * 3 // 2, sheet.height * 3 // 2), Image.LANCZOS) \
    .save(VF / "comparisons/aero/AERO_jedi_boots_v02_anatomy_clip_before_after.png")
(OUT / "aero_boots_anatomy_clip.json").write_text(json.dumps(log, indent=2))
print(json.dumps(log, indent=1))
