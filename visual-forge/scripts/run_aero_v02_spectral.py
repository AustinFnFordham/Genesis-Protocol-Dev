"""Aero lower body v02 (spectral grain): remove the v01 style seam, keep v01's approved forms.
Inside mask3 only, on v01:
  (a) Lab colour match of v01 skin/briefs to the ORIGINAL legs' skin/briefs statistics.
  (b) Grain: measure the 2D power spectrum of the artist's surface grain in FLAT, line-free source
      areas (detrended L, strokes clipped), then synthesize texture with that spectrum and random
      phase (overlap-added 64px tiles). Same grain character and hatch directionality, but no
      copied stroke or seam fragments (the quilting attempt, run_aero_v02_seam.py, carried those).
      The added amplitude is the missing energy: sqrt(target^2 - current^2) on flat areas.
Outside the mask: bit-identical to v01 == original source (verified, logged).
usage: run_aero_v02_spectral.py [seed] [gain]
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
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 5301
GAIN = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
TILE, DETREND = 64, 3.0
TAG = f"v02spec_s{SEED}_g{int(GAIN*100)}"
OUTDIR = VF / "aero/candidates/v02"
OUTDIR.mkdir(parents=True, exist_ok=True)


def to_lab(img):
    return color.rgb2lab(np.asarray(img).astype(np.float64) / 255.0)


def to_rgb(lab):
    return Image.fromarray(np.clip(color.lab2rgb(lab) * 255.0 + 0.5, 0, 255).astype(np.uint8))


def classes(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    return (L > 38) & (L < 92) & (C > 8), (L <= 42) & (C < 14)


def detrend(L):
    return L - cv2.GaussianBlur(L, (0, 0), DETREND)


def flat_mask(L, sel, pct=50):
    base = cv2.GaussianBlur(L, (0, 0), 2.0)
    gm = np.hypot(cv2.Sobel(base, cv2.CV_64F, 1, 0), cv2.Sobel(base, cv2.CV_64F, 0, 1))
    flat = sel & (gm < np.percentile(gm[sel], pct))
    # stay away from ink strokes: no strongly dark residual within 2px
    r = detrend(L)
    lines = cv2.dilate((r < -4 * robust_sd(r[sel])).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    return flat & ~lines


def robust_sd(x):
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def grain_level(L, sel):
    f = flat_mask(L, sel)
    return robust_sd(detrend(L)[f]), int(f.sum())


def spectrum(L, sel, rng, n=400):
    """Average 2D amplitude spectrum of TILE x TILE flat patches (strokes clipped)."""
    r = detrend(L)
    sd = robust_sd(r[sel])
    r = np.clip(r, -2.5 * sd, 2.5 * sd)
    f = flat_mask(L, sel).astype(np.uint8)
    ok = cv2.erode(f, np.ones((TILE // 2, TILE // 2), np.uint8)) > 0  # mostly-flat centres
    ys, xs = np.nonzero(ok)
    keep = (ys >= TILE // 2) & (ys < L.shape[0] - TILE // 2) & (xs >= TILE // 2) & (xs < L.shape[1] - TILE // 2)
    ys, xs = ys[keep], xs[keep]
    win = np.outer(np.hanning(TILE), np.hanning(TILE))
    acc = np.zeros((TILE, TILE))
    idx = rng.choice(len(ys), size=min(n, len(ys)), replace=False)
    for i in idx:
        p = r[ys[i] - TILE // 2: ys[i] + TILE // 2, xs[i] - TILE // 2: xs[i] + TILE // 2]
        acc += np.abs(np.fft.fft2((p - p.mean()) * win)) ** 2
    amp = np.sqrt(acc / len(idx))
    amp[0, 0] = 0.0
    return amp, len(idx)


def synth(amp, shape, rng):
    H, W = shape
    step = TILE // 2
    win = np.outer(np.hanning(TILE), np.hanning(TILE))
    acc = np.zeros((H + TILE, W + TILE)); wsum = np.zeros_like(acc)
    for y in range(0, H + step, step):
        for x in range(0, W + step, step):
            ph = np.fft.fft2(rng.standard_normal((TILE, TILE)))
            ph /= np.maximum(np.abs(ph), 1e-9)
            t = np.real(np.fft.ifft2(amp * ph))
            acc[y:y + TILE, x:x + TILE] += t * win; wsum[y:y + TILE, x:x + TILE] += win ** 2
    tex = (acc / np.maximum(wsum, 1e-6) ** 0.5)[:H, :W]
    return tex / robust_sd(tex.ravel())   # unit robust amplitude


def match(lab, sel, tgt_sel, tgt_lab, w, l_std_clip):
    out = lab.copy()
    for ch in range(3):
        mu_n, sd_n = lab[..., ch][sel].mean(), lab[..., ch][sel].std()
        mu_t, sd_t = tgt_lab[..., ch][tgt_sel].mean(), tgt_lab[..., ch][tgt_sel].std()
        k = sd_t / max(sd_n, 1e-6)
        if ch == 0:
            k = float(np.clip(k, *l_std_clip))
        out[..., ch] = lab[..., ch] + (((lab[..., ch] - mu_n) * k + mu_t) - lab[..., ch]) * w
    return out


log = {"tag": TAG, "rng_seed": SEED, "gain": GAIN, "tile": TILE, "detrend_sigma": DETREND,
       "method": "Lab colour match + random-phase spectral grain synthesis from source flat areas",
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

    w_skin = cv2.GaussianBlur((n_skin & (m > 0)).astype(np.float64), (0, 0), 1.5) * m
    w_brief = cv2.GaussianBlur((n_brief & (m > 0)).astype(np.float64), (0, 0), 1.5) * m
    out = match(N, n_skin & core, s_skin & core, S, w_skin, (0.85, 1.05))
    out = match(out, n_brief & core, s_brief & core, S, w_brief, (0.8, 1.1))

    info = {}
    for name, s_sel, n_sel, w in (("skin", s_skin & outside, n_skin & core, w_skin),
                                  ("briefs", s_brief, n_brief & core, w_brief)):
        tgt, n_t = grain_level(S[..., 0], s_sel if name == "skin" else s_brief & outside | (s_brief & core))
        cur, n_c = grain_level(out[..., 0], n_sel)
        amp, n_p = spectrum(S[..., 0], s_sel, rng)
        tex = synth(amp, m.shape, rng)
        add = GAIN * np.sqrt(max(tgt * tgt - cur * cur, 0.0))
        out[..., 0] += tex * add * w
        after, _ = grain_level(out[..., 0], n_sel)
        info[name] = {"target_grain": round(tgt, 3), "v01_grain": round(cur, 3),
                      "added_amplitude": round(add, 3), "v02_grain": round(after, 3),
                      "spectrum_patches": n_p, "flat_px_target": n_t, "flat_px_v01": n_c}

    res = to_rgb(out)
    fa = np.asarray(Image.composite(res, v01, Image.fromarray((m * 255).astype(np.uint8)))).copy()
    fa[outside] = np.asarray(v01)[outside]
    final = Image.fromarray(fa)
    changed_out = int((fa[outside] != np.asarray(src)[outside]).any(axis=1).sum())
    p = OUTDIR / f"aero_{v}_lowerbody_{TAG}.png"
    final.save(p)
    log["views"][v] = {"source": str(src_p), "v01_input": str(v01_p), "mask": str(mask_p),
                       "output": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                       "grain": info, "pixels_changed_outside_mask_vs_original": changed_out}
log["elapsed_seconds"] = round(time.time() - t0, 2)
(OUTDIR / f"aero_lowerbody_{TAG}.json").write_text(json.dumps(log, indent=2), encoding="utf-8")
for v, d in log["views"].items():
    print(v, "outside-changed:", d["pixels_changed_outside_mask_vs_original"],
          {k: (g["target_grain"], g["v01_grain"], g["added_amplitude"], g["v02_grain"]) for k, g in d["grain"].items()})
print("elapsed", log["elapsed_seconds"], "s  (target, v01, added, v02)")
