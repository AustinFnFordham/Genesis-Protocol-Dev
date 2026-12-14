"""VF-02 finalize: versioned selections, background halo cleanup, before/after + change-overlay
sheets, anatomy proportion overlay and per-view crops, SHA-256 manifest. Sources are only read."""
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

VF = Path("E:/StarWars/visual-forge")
FONT = ImageFont.truetype("arial.ttf", 20)


def clean_bg(img, src, mask):
    """Inside the mask, near-white generated background -> the source's pure white."""
    a, s, m = (np.asarray(x).astype(np.int16) for x in (img, src, mask))
    near_white = (a.min(axis=2) > 232) & (s.min(axis=2) > 245) & (m > 0)
    a[near_white] = s[near_white]
    return Image.fromarray(a.astype(np.uint8))


def change_overlay(src, out):
    d = np.abs(np.asarray(src).astype(np.int16) - np.asarray(out).astype(np.int16)).sum(axis=2)
    heat = np.clip(d * 3, 0, 255).astype(np.uint8)
    base = np.asarray(src.convert("L").convert("RGB")).astype(np.float32) * 0.55
    base[..., 0] = np.maximum(base[..., 0], heat)
    return Image.fromarray(base.astype(np.uint8))


def sheet(out, items, h=860):
    tiles = [(l, Image.open(p).convert("RGB") if isinstance(p, (str, Path)) else p) for l, p in items]
    tiles = [(l, im.resize((round(im.width * h / im.height), h), Image.LANCZOS)) for l, im in tiles]
    W = sum(t.width for _, t in tiles) + 12 * (len(tiles) + 1)
    s = Image.new("RGB", (W, h + 56), (24, 28, 36))
    d = ImageDraw.Draw(s)
    x = 12
    for l, t in tiles:
        s.paste(t, (x, 44)); d.text((x + 4, 12), l, fill=(225, 232, 240), font=FONT); x += t.width + 12
    s.save(out)
    return out


manifest = {"generated": [], "comparisons": []}

# ---------------- Aero
sel = VF / "aero/selected"; sel.mkdir(exist_ok=True)
aero_items = []
for v in ("front", "profile", "rear"):
    src = Image.open(VF / f"refs/aero/prepped/aero-{v}-ref-512x960.png").convert("RGB")
    mask = Image.open(VF / f"aero/workflows/aero_{v}_lowerbody_mask3_512x960.png").convert("L")
    cand = Image.open(VF / f"aero/candidates/aero_{v}_fill4style_d45_s3101_comp.png").convert("RGB")
    out = clean_bg(cand, src, mask)
    p = sel / f"aero_{v}_lowerbody_v01.png"; out.save(p); manifest["generated"].append(str(p))
    ov = change_overlay(src, out); ovp = sel / f"aero_{v}_lowerbody_v01_change_overlay.png"; ov.save(ovp)
    aero_items += [(f"{v.upper()} original", src), (f"{v.upper()} v01", out), (f"{v} changed px", ov)]
c = sheet(VF / "comparisons/aero/AERO_lowerbody_v01_before_after.png", aero_items, h=700)
manifest["comparisons"].append(str(c))

# ---------------- Varon
sel = VF / "varon/selected"; sel.mkdir(exist_ok=True)
src = Image.open(VF / "refs/varon/prepped/varon-profile-ref-512x960.png").convert("RGB")
mask = Image.open(VF / "varon/workflows/varon_profile_fix_mask_512x960.png").convert("L")
out = clean_bg(Image.open(VF / "varon/candidates/varon_profile_fix_s4102_comp.png").convert("RGB"), src, mask)
p = sel / "varon_profile_shoulders_v01.png"; out.save(p); manifest["generated"].append(str(p))
ov = change_overlay(src, out); ov.save(sel / "varon_profile_shoulders_v01_change_overlay.png")
front = Image.open(VF / "refs/varon/prepped/varon-front-ref-512x960.png").convert("RGB")
c = sheet(VF / "comparisons/varon/VARON_v01_before_after.png",
          [("FRONT original (validated, unchanged)", front), ("PROFILE original", src),
           ("PROFILE v01 shoulders/arm/chest", out), ("changed px", ov)], h=760)
manifest["comparisons"].append(str(c))

# ---------------- Anatomy reference
ar = VF / "anatomy-reference"; sel = ar / "selected"; sel.mkdir(exist_ok=True)
sheet_img = Image.open(ar / "candidates/anatomy_sheet_stage4_refine_d38_00.png").convert("RGB")
lo = Image.open(ar / "candidates/anatomy_sheet_stage3_qwenpose_s88201_00.png").convert("RGB")
p = sel / "anatomy_neutral_male_3view_v01_2112x1408.png"; sheet_img.save(p); manifest["generated"].append(str(p))
lo.save(sel / "anatomy_neutral_male_3view_v01_base_1584x1056.png")
# per-view crops (thirds) of the hi-res sheet
W, H = sheet_img.size
for i, v in enumerate(("front", "left_profile", "rear")):
    cp = sel / f"anatomy_neutral_male_{v}_v01.png"
    sheet_img.crop((i * W // 3, 0, (i + 1) * W // 3, H)).save(cp); manifest["generated"].append(str(cp))
# proportion overlay: head-unit lines from crown to ground line + per-figure plumb lines
arr = np.asarray(sheet_img.convert("L")).astype(np.int16)
bg = np.median(arr[:40, :])
fig = np.abs(arr - bg) > 28
rows = np.where(fig[:, :].sum(axis=1) > 8)[0]
crown = int(rows.min()); ground = int(H * 0.925)  # ground line drawn in the sheet near 92.5%
ov = sheet_img.copy(); d = ImageDraw.Draw(ov)
unit = (ground - crown) / 8.0
for k in range(9):
    y = crown + k * unit
    d.line([(0, y), (W, y)], fill=(80, 220, 255), width=2)
    d.text((6, y + 2), f"{k} HU", fill=(80, 220, 255), font=FONT)
for i in range(3):
    cols = np.where(fig[int(crown + 5.5 * unit):ground, i * W // 3:(i + 1) * W // 3].sum(axis=0) > 4)[0]
    if len(cols):
        cx = i * W // 3 + (cols.min() + cols.max()) // 2
        d.line([(cx, crown), (cx, ground)], fill=(255, 90, 90), width=2)
op = sel / "anatomy_neutral_male_3view_v01_proportion_overlay.png"; ov.save(op)
manifest["comparisons"].append(str(op))

# ---------------- hashes
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

lines = ["# VF-02 derivative hashes (SHA-256). Sources: refs/HASHES.txt (unchanged originals)."]
for sub in ("aero/selected", "varon/selected", "anatomy-reference/selected"):
    for f in sorted((VF / sub).glob("*.png")):
        lines.append(f"{sha(f)} *{f.relative_to(VF).as_posix()}")
(VF / "DERIVATIVE_HASHES.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(json.dumps(manifest, indent=1))
