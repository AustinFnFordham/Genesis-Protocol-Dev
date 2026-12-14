"""Aero lower body v02: remove the v01 style seam without changing the approved v01 forms.
Inside the existing mask3 only:
  (a) Lab colour match of v01 skin/briefs to the ORIGINAL legs' skin/briefs statistics
      (removes the warmer, more saturated cast; rear also gets its lightness back).
  (b) Grain transfer: the artist's own fine grain / hatch texture (high-pass of the source,
      sigma GRAIN_SIGMA) is quilted from untouched source regions (torso+arm skin for skin,
      source briefs for fabric) and added so the regenerated area carries the same speckled,
      cross-hatched surface as the original.
Everything outside the mask is the v01 pixel data, which is the original source pixel data.
Deterministic: RNG seed is logged. Inputs are read only; outputs are new v02 files.
usage: run_aero_v02_seam.py [seed] [grain_gain]
"""
import hashlib
import json
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from skimage import color

VF = Path("E:/StarWars/visual-forge")
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 5201
GAIN = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
GRAIN_SIGMA = 1.2
PATCH, STEP = 20, 10
TAG = f"v02_s{SEED}_g{int(GAIN*100)}"
OUTDIR = VF / "aero/candidates/v02"
OUTDIR.mkdir(parents=True, exist_ok=True)


def to_lab(img):
    return color.rgb2lab(np.asarray(img).astype(np.float64) / 255.0)


def to_rgb(lab):
    return Image.fromarray(np.clip(color.lab2rgb(lab) * 255.0 + 0.5, 0, 255).astype(np.uint8))


def classes(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    skin = (L > 38) & (L < 92) & (C > 8)
    briefs = (L <= 42) & (C < 14)
    return skin, briefs


def grain(L):
    return L - cv2.GaussianBlur(L, (0, 0), GRAIN_SIGMA)


def flat_grain(L, sel):
    """median |high-pass| on low-gradient pixels: the speckle/hatch surface, not contours."""
    base = cv2.GaussianBlur(L, (0, 0), 2.0)
    gm = np.hypot(cv2.Sobel(base, cv2.CV_64F, 1, 0), cv2.Sobel(base, cv2.CV_64F, 0, 1))
    flat = sel & (gm < np.percentile(gm[sel], 60))
    return float(np.median(np.abs(grain(L))[flat]))


def quilt(residual, valid, shape, rng):
    """Windowed random-patch synthesis of a residual texture from pixels where `valid`."""
    H, W = shape
    win = np.outer(np.hanning(PATCH), np.hanning(PATCH)) + 1e-3
    ok = cv2.erode(valid.astype(np.uint8), np.ones((PATCH, PATCH), np.uint8),
                   anchor=(0, 0)) > 0
    ys, xs = np.nonzero(ok[: H - PATCH, : W - PATCH])
    acc = np.zeros(shape); wsum = np.zeros(shape)
    for y in range(-PATCH // 2, H, STEP):
        for x in range(-PATCH // 2, W, STEP):
            i = rng.integers(len(ys))
            p = residual[ys[i]:ys[i] + PATCH, xs[i]:xs[i] + PATCH]
            if rng.random() < 0.5:
                p = p[:, ::-1]          # mirror only: hatch angles stay in the same family
            y0, x0 = max(y, 0), max(x, 0)
            y1, x1 = min(y + PATCH, H), min(x + PATCH, W)
            pp = p[y0 - y:y1 - y, x0 - x:x1 - x]; ww = win[y0 - y:y1 - y, x0 - x:x1 - x]
            acc[y0:y1, x0:x1] += pp * ww; wsum[y0:y1, x0:x1] += ww
    tex = acc / wsum
    # windowed averaging lowers amplitude; restore the source's robust amplitude
    src_amp = np.median(np.abs(residual[valid])); tex_amp = np.median(np.abs(tex))
    return tex * (src_amp / max(tex_amp, 1e-6))


def match(lab, sel, tgt_sel, tgt_lab, w, l_std_clip=(0.85, 1.05)):
    out = lab.copy()
    for ch in range(3):
        mu_n, sd_n = lab[..., ch][sel].mean(), lab[..., ch][sel].std()
        mu_t, sd_t = tgt_lab[..., ch][tgt_sel].mean(), tgt_lab[..., ch][tgt_sel].std()
        k = sd_t / max(sd_n, 1e-6)
        if ch == 0:
            k = float(np.clip(k, *l_std_clip))   # keep v01 form shading, only temper contrast
        moved = (lab[..., ch] - mu_n) * k + mu_t
        out[..., ch] = lab[..., ch] + (moved - lab[..., ch]) * w
    return out


log = {"tag": TAG, "rng_seed": SEED, "grain_gain": GAIN, "grain_sigma": GRAIN_SIGMA,
       "patch": PATCH, "step": STEP, "method": "deterministic Lab colour match + source grain quilting (absolute gain)",
       "views": {}}
rng = np.random.default_rng(SEED)
t0 = time.time()
for v in ("front", "profile", "rear"):
    src_p = VF / f"refs/aero/prepped/aero-{v}-ref-512x960.png"
    v01_p = VF / f"aero/selected/aero_{v}_lowerbody_v01.png"
    mask_p = VF / f"aero/workflows/aero_{v}_lowerbody_mask3_512x960.png"
    src, v01 = Image.open(src_p).convert("RGB"), Image.open(v01_p).convert("RGB")
    m = np.asarray(Image.open(mask_p).convert("L")).astype(np.float64) / 255.0
    core, outside = m > 0.8, m == 0

    S, N = to_lab(src), to_lab(v01)
    s_skin, s_brief = classes(S)
    n_skin, n_brief = classes(N)

    # (a) colour match, soft-weighted by class membership and mask
    w_skin = cv2.GaussianBlur((n_skin & (m > 0)).astype(np.float64), (0, 0), 1.5) * m
    w_brief = cv2.GaussianBlur((n_brief & (m > 0)).astype(np.float64), (0, 0), 1.5) * m
    out = match(N, n_skin & core, s_skin & core, S, w_skin)
    out = match(out, n_brief & core, s_brief & core, S, w_brief, l_std_clip=(0.8, 1.1))

    # (b) grain transfer from the source's own rendering
    Rs = grain(S[..., 0])
    tex_skin = quilt(Rs, s_skin & outside, m.shape, rng)          # torso/arm skin grain
    tex_brief = quilt(Rs, s_brief, m.shape, rng)                   # heathered fabric grain
    tgt_skin, tgt_brief = flat_grain(S[..., 0], s_skin & core), flat_grain(S[..., 0], s_brief & core)
    cur_skin = flat_grain(out[..., 0], n_skin & core)
    cur_brief = flat_grain(out[..., 0], n_brief & core)
    # add only the missing grain energy (quadrature): g = sqrt(t^2 - c^2) / tex_amp
    def gain_for(t, c, tex):
        # absolute mode: quilted texture is already at the source's own residual amplitude;
        # v01's residual energy is contour/resampling, not speckle, so it is not subtracted.
        return GAIN
    gs, gb = gain_for(tgt_skin, cur_skin, tex_skin), gain_for(tgt_brief, cur_brief, tex_brief)
    out[..., 0] += (tex_skin * gs) * w_skin + (tex_brief * gb) * w_brief

    res = to_rgb(out)
    final = Image.composite(res, v01, Image.fromarray((m * 255).astype(np.uint8)))
    # hard guarantee: outside the mask is bit-identical to v01 (== original source)
    fa, va, sa = np.asarray(final).copy(), np.asarray(v01), np.asarray(src)
    fa[outside] = va[outside]
    final = Image.fromarray(fa)
    changed_out = int((np.asarray(final)[outside] != sa[outside]).any(axis=1).sum())

    p = OUTDIR / f"aero_{v}_lowerbody_{TAG}.png"
    final.save(p)
    log["views"][v] = {
        "source": str(src_p), "v01_input": str(v01_p), "mask": str(mask_p), "output": str(p),
        "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        "grain_target_skin": round(tgt_skin, 3), "grain_v01_skin": round(cur_skin, 3),
        "grain_target_briefs": round(tgt_brief, 3), "grain_v01_briefs": round(cur_brief, 3),
        "gain_skin": round(gs, 3), "gain_briefs": round(gb, 3),
        "pixels_changed_outside_mask_vs_original": changed_out}
log["elapsed_seconds"] = round(time.time() - t0, 2)
(OUTDIR / f"aero_lowerbody_{TAG}.json").write_text(json.dumps(log, indent=2), encoding="utf-8")
print(json.dumps({v: {k: d[k] for k in ("grain_target_skin", "grain_v01_skin", "grain_target_briefs",
                                          "grain_v01_briefs", "pixels_changed_outside_mask_vs_original")}
                  for v, d in log["views"].items()}, indent=1), log["elapsed_seconds"], "s")

