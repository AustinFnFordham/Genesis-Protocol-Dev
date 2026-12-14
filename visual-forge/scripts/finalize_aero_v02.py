"""Finalize Aero lower body v02: versioned copies (v01 untouched), change overlays, before/after
sheet + 3x seam-zoom sheet, final metrics (colour dE and grain band ratios vs the original legs),
hash records. Read-only on sources and v01."""
import hashlib
import json
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from skimage import color

VF = Path("E:/StarWars/visual-forge")
CAND = "aero/candidates/v02/aero_{v}_lowerbody_v02band_s5401_r125.png"
SIDE = VF / "aero/candidates/v02/aero_lowerbody_v02band_s5401_r125.json"
SEL = VF / "aero/selected"
FONT = ImageFont.truetype("arial.ttf", 20)
VIEWS = ("front", "profile", "rear")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def lab(img):
    return color.rgb2lab(np.asarray(img).astype(np.float64) / 255.0)


def skin(L3):
    return (L3[..., 0] > 38) & (L3[..., 0] < 92) & (np.hypot(L3[..., 1], L3[..., 2]) > 8)


def bands(L, sel, T=24):
    r = L - cv2.GaussianBlur(L, (0, 0), 3.0)
    win = np.outer(np.hanning(T), np.hanning(T))
    ys, xs = np.nonzero(cv2.erode(sel.astype(np.uint8), np.ones((T, T), np.uint8)) > 0)
    keep = (ys >= T // 2) & (xs >= T // 2) & (ys < L.shape[0] - T // 2) & (xs < L.shape[1] - T // 2)
    ys, xs = ys[keep], xs[keep]
    rng = np.random.default_rng(0)
    acc = np.zeros((T, T)); n = 0
    for i in rng.choice(len(ys), min(300, len(ys)), replace=False):
        p = r[ys[i] - T // 2:ys[i] + T // 2, xs[i] - T // 2:xs[i] + T // 2]
        acc += np.abs(np.fft.fft2((p - p.mean()) * win)) ** 2; n += 1
    P = acc / n
    fy, fx = np.meshgrid(np.fft.fftfreq(T), np.fft.fftfreq(T), indexing="ij"); f = np.hypot(fx, fy)
    return [P[(f >= a) & (f < b)].sum() for a, b in ((0.04, 0.125), (0.125, 0.25), (0.25, 0.36), (0.36, 0.71))]


def change_overlay(a, b):
    d = np.abs(np.asarray(a).astype(np.int16) - np.asarray(b).astype(np.int16)).sum(axis=2)
    base = np.asarray(a.convert("L").convert("RGB")).astype(np.float32) * 0.55
    base[..., 0] = np.maximum(base[..., 0], np.clip(d * 3, 0, 255))
    return Image.fromarray(base.astype(np.uint8))


def sheet(out, items, h):
    tiles = [(l, im.resize((round(im.width * h / im.height), h), Image.LANCZOS)) for l, im in items]
    W = sum(t.width for _, t in tiles) + 12 * (len(tiles) + 1)
    s = Image.new("RGB", (W, h + 56), (24, 28, 36)); d = ImageDraw.Draw(s); x = 12
    for l, t in tiles:
        s.paste(t, (x, 44)); d.text((x + 4, 12), l, fill=(225, 232, 240), font=FONT); x += t.width + 12
    s.save(out)


v01_hash_before = {v: sha(SEL / f"aero_{v}_lowerbody_v01.png") for v in VIEWS}
metrics, items, zoom_rows = {}, [], []
for v in VIEWS:
    src = Image.open(VF / f"refs/aero/prepped/aero-{v}-ref-512x960.png").convert("RGB")
    v01 = Image.open(SEL / f"aero_{v}_lowerbody_v01.png").convert("RGB")
    dst = SEL / f"aero_{v}_lowerbody_v02.png"
    if dst.exists():
        raise SystemExit(f"refusing to overwrite {dst}")
    shutil.copyfile(VF / CAND.format(v=v), dst)
    v02 = Image.open(dst).convert("RGB")
    change_overlay(src, v02).save(SEL / f"aero_{v}_lowerbody_v02_change_overlay.png")
    vs01 = change_overlay(v01, v02); vs01.save(SEL / f"aero_{v}_lowerbody_v02_vs_v01_overlay.png")

    m = np.asarray(Image.open(VF / f"aero/workflows/aero_{v}_lowerbody_mask3_512x960.png").convert("L"))
    S, A, B = lab(src), lab(v01), lab(v02)
    o_sel, a_sel, b_sel = skin(S) & (m > 200), skin(A) & (m > 200), skin(B) & (m > 200)
    mu = lambda X, s: X[s].mean(axis=0)
    o, a, b = mu(S, o_sel), mu(A, a_sel), mu(B, b_sel)
    bo, ba, bb = bands(S[..., 0], o_sel), bands(A[..., 0], a_sel), bands(B[..., 0], b_sel)
    outside = m == 0
    metrics[v] = {
        "dE_vs_original_legs": {"v01": round(float(np.linalg.norm(a - o)), 2), "v02": round(float(np.linalg.norm(b - o)), 2)},
        "a_star_delta": {"v01": round(float(a[1] - o[1]), 2), "v02": round(float(b[1] - o[1]), 2)},
        "band_ratio_vs_original_legs[8-25px,4-8px,2.8-4px,<2.8px]": {
            "v01": [round(x / y, 2) for x, y in zip(ba, bo)], "v02": [round(x / y, 2) for x, y in zip(bb, bo)]},
        "pixels_outside_mask_differing_from_original": int((np.asarray(v02)[outside] != np.asarray(src)[outside]).any(axis=1).sum()),
    }
    items += [(f"{v.upper()} original", src), (f"{v.upper()} v01", v01), (f"{v.upper()} v02", v02),
              (f"{v} v02 vs v01", vs01)]
    box = {"front": (150, 420, 360, 640), "profile": (180, 420, 340, 700), "rear": (150, 420, 360, 640)}[v]
    zoom_rows.append([(f"{v} original 3x", src.crop(box)), (f"{v} v01 3x", v01.crop(box)), (f"{v} v02 3x", v02.crop(box))])

out1 = VF / "comparisons/aero/AERO_lowerbody_v02_before_after.png"
sheet(out1, items, 640)
# 3x seam zoom: one row per view (nearest-neighbour so grain is visible)
rows = []
for row in zoom_rows:
    tmp = VF / "comparisons/aero/_row.png"
    sheet(tmp, [(l, im.resize((im.width * 3, im.height * 3), Image.NEAREST)) for l, im in row], 600)
    rows.append(Image.open(tmp).copy()); tmp.unlink()
W = max(r.width for r in rows)
z = Image.new("RGB", (W, sum(r.height for r in rows)), (24, 28, 36)); y = 0
for r in rows:
    z.paste(r, (0, y)); y += r.height
out2 = VF / "comparisons/aero/AERO_lowerbody_v02_seam_zoom_3x.png"
z.save(out2)

assert all(sha(SEL / f"aero_{v}_lowerbody_v01.png") == v01_hash_before[v] for v in VIEWS), "v01 changed!"
rec = json.loads(SIDE.read_text(encoding="utf-8"))
rec["final_metrics"] = metrics
rec["selected_files"] = {v: str(SEL / f"aero_{v}_lowerbody_v02.png") for v in VIEWS}
rec["comparisons"] = [str(out1), str(out2)]
(SEL / "aero_lowerbody_v02.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
with open(VF / "DERIVATIVE_HASHES.txt", "a", encoding="utf-8") as fh:
    fh.write("# Aero lower body v02 (2026-12-12)\n")
    for f in sorted(SEL.glob("aero_*_v02*.png")):
        fh.write(f"{sha(f)} *{f.relative_to(VF).as_posix()}\n")
print(json.dumps(metrics, indent=1))
