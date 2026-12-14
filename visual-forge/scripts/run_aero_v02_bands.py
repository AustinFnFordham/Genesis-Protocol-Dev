"""Aero lower body v02 (band-matched): remove the v01 style seam while keeping v01's approved forms.
Diagnosis (scripts/seam_metrics + band study): v01 legs carry only 40-56% of the original's finest
grain energy (<2.8 px period = the artist's speckle/hatch surface) and, in front/rear, 1.5-2.8x too
much soft mid-scale modelling (4-25 px) = the airbrushed look. Colour is warmer (a* +1.1..1.2).
v02, inside mask3 only, on v01's L channel (Lab):
  large  = blur(L, 6)            -> untouched (v01 anatomy)
  mid    = blur(L,1.2)-blur(L,6) -> scaled by k = clip(sqrt(R_TARGET / measured_ratio), K_MIN, 1)
                                    (never boosted; dark ink strokes protected)
  fine   = L - blur(L,1.2)       -> kept, plus random-phase synthesized grain whose 2D spectrum is
                                    the per-frequency MISSING energy vs the original legs, scaled so
                                    the fine-band energy matches the original exactly
  a*/b*  -> Lab colour match to the original legs (skin and briefs separately).
Outside the mask: bit-identical to v01 == original source (verified, logged).
usage: run_aero_v02_bands.py [seed] [r_target]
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
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 5401
R_TARGET = float(sys.argv[2]) if len(sys.argv) > 2 else 1.25
K_MIN, T = 0.6, 24
S_FINE, S_MID = 1.2, 6.0
TAG = f"v02band_s{SEED}_r{int(R_TARGET*100)}"
OUTDIR = VF / "aero/candidates/v02"
OUTDIR.mkdir(parents=True, exist_ok=True)
WIN = np.outer(np.hanning(T), np.hanning(T))
fy, fx = np.meshgrid(np.fft.fftfreq(T), np.fft.fftfreq(T), indexing="ij")
FREQ = np.hypot(fx, fy)
FINE_BAND = FREQ >= 0.36          # period < 2.8 px


def to_lab(img):
    return color.rgb2lab(np.asarray(img).astype(np.float64) / 255.0)


def to_rgb(lab):
    return Image.fromarray(np.clip(color.lab2rgb(lab) * 255.0 + 0.5, 0, 255).astype(np.uint8))


def classes(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    return (L > 38) & (L < 92) & (C > 8), (L <= 42) & (C < 14)


def blur(x, s):
    return cv2.GaussianBlur(x, (0, 0), s)


COVERAGE_USED = {}


def tile_centres(sel, rng, n=300, key=None):
    """Tile centres whose TxT window is covered by `sel` at the highest coverage available."""
    cov = cv2.boxFilter(sel.astype(np.float64), -1, (T, T), normalize=True)
    H, W = sel.shape
    border = np.zeros_like(sel)
    border[T // 2:H - T // 2, T // 2:W - T // 2] = True
    for thr in (0.999, 0.85, 0.7):
        ys, xs = np.nonzero((cov >= thr) & border)
        if len(ys) >= 20:
            if key:
                COVERAGE_USED[key] = thr
            idx = rng.choice(len(ys), size=min(n, len(ys)), replace=False)
            return ys[idx], xs[idx]
    raise RuntimeError("no tiles available for selection")


def power(img_band, centres):
    acc = np.zeros((T, T))
    for y, x in zip(*centres):
        p = img_band[y - T // 2:y + T // 2, x - T // 2:x + T // 2]
        acc += np.abs(np.fft.fft2((p - p.mean()) * WIN)) ** 2
    return acc / len(centres[0])


def band_energy(P, lo, hi):
    return P[(FREQ >= lo) & (FREQ < hi)].sum()


def synth(amp, shape, rng):
    H, W = shape
    step = T // 2
    acc = np.zeros((H + T, W + T)); wsum = np.zeros_like(acc)
    for y in range(0, H + 1, step):
        for x in range(0, W + 1, step):
            ph = np.fft.fft2(rng.standard_normal((T, T)))
            ph /= np.maximum(np.abs(ph), 1e-9)
            t = np.real(np.fft.ifft2(amp * ph))
            acc[y:y + T, x:x + T] += t * WIN; wsum[y:y + T, x:x + T] += WIN ** 2
    return (acc / np.sqrt(np.maximum(wsum, 1e-6)))[:H, :W]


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


log = {"tag": TAG, "rng_seed": SEED, "mid_ratio_target": R_TARGET, "k_min": K_MIN, "tile": T,
       "sigma_fine": S_FINE, "sigma_mid": S_MID,
       "method": "Lab colour match + mid-band tempering + missing fine-band spectral grain synthesis",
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
    w_skin = blur((n_skin & (m > 0)).astype(np.float64), 1.5) * m
    w_brief = blur((n_brief & (m > 0)).astype(np.float64), 1.5) * m

    # (a) colour
    out = match(N, n_skin & core, s_skin & core, S, w_skin, (0.9, 1.05))
    out = match(out, n_brief & core, s_brief & core, S, w_brief, (0.85, 1.1))

    Ls, Lo = S[..., 0], out[..., 0]
    s_mid, s_fine = blur(Ls, S_FINE) - blur(Ls, S_MID), Ls - blur(Ls, S_FINE)
    info = {}
    for name, s_sel, n_sel, w in (("skin", s_skin & core, n_skin & core, w_skin),
                                  ("briefs", s_brief & core, n_brief & core, w_brief)):
        cs = tile_centres(s_sel, rng, key=f"{v}_{name}_src")
        cn = tile_centres(n_sel, rng, key=f"{v}_{name}_v01")
        large = blur(Lo, S_MID)
        mid = blur(Lo, S_FINE) - large
        fine = Lo - blur(Lo, S_FINE)
        # (b) mid-band tempering, never a boost; dark ink strokes protected
        r_mid = band_energy(power(mid, cn), 0.04, 0.25) / max(band_energy(power(s_mid, cs), 0.04, 0.25), 1e-9)
        k = float(np.clip(np.sqrt(R_TARGET / r_mid), K_MIN, 1.0))
        ink = blur(((Lo - blur(Lo, 3.0)) < -4.0).astype(np.float64), 1.0)
        kk = k + (1.0 - k) * np.clip(ink * 1.5, 0, 1)
        mid2 = mid * kk
        # (c) missing fine-band energy, synthesized from the per-frequency difference
        Ps, Pn = power(s_fine, cs), power(fine, cn)
        amp = np.sqrt(np.clip(Ps - Pn, 0, None)) * FINE_BAND
        e_t, e_n = Ps[FINE_BAND].sum(), Pn[FINE_BAND].sum()
        add = np.zeros_like(Lo); scale = 0.0
        if e_t > e_n and amp.sum() > 0:
            tex = synth(amp, Lo.shape, rng)
            tex_fine = tex - blur(tex, S_FINE)
            e_x = power(tex_fine, cn)[FINE_BAND].sum()
            scale = float(np.sqrt((e_t - e_n) / max(e_x, 1e-9)))
            add = tex_fine * scale
        newL = large + mid2 + fine + add
        Lo = Lo + (newL - Lo) * w
        Pn2 = power(Lo - blur(Lo, S_FINE), cn)
        r_mid2 = band_energy(power(blur(Lo, S_FINE) - blur(Lo, S_MID), cn), 0.04, 0.25) / \
            max(band_energy(power(s_mid, cs), 0.04, 0.25), 1e-9)
        info[name] = {"mid_ratio_v01": round(r_mid, 3), "mid_k": round(k, 3),
                      "mid_ratio_v02": round(r_mid2, 3),
                      "fine_ratio_v01": round(e_n / e_t, 3), "fine_ratio_v02": round(Pn2[FINE_BAND].sum() / e_t, 3),
                      "grain_scale": round(scale, 4)}
    out[..., 0] = Lo

    res = to_rgb(out)
    fa = np.asarray(Image.composite(res, v01, Image.fromarray((m * 255).astype(np.uint8)))).copy()
    fa[outside] = np.asarray(v01)[outside]
    # (d) ghost cleanup: inside the mask, near-white pixels more than 2px from the body become the
    #     canvas white (the prepped source canvas is uniform 255). Removes v01 Flux halo lines,
    #     pale heel crescents and specks in the leg gap where the original had leg pixels.
    labf = to_lab(Image.fromarray(fa))
    body = (labf[..., 0] < 88) | (np.hypot(labf[..., 1], labf[..., 2]) > 5)
    body = cv2.dilate(body.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    sa_ = np.asarray(src)
    assert (sa_[:8, :8] == 255).all() and (sa_[-8:, -8:] == 255).all(), "canvas not pure white"
    ghost = (m > 0) & ~body & (fa.min(axis=2) >= 225)
    ghost_px = int((fa[ghost] != 255).any(axis=1).sum())
    fa[ghost] = 255
    # tiny detached specks inside the mask (not connected to the figure) -> canvas white
    labf = to_lab(Image.fromarray(fa))
    nonbg = ((labf[..., 0] < 97) | (np.hypot(labf[..., 1], labf[..., 2]) > 3)).astype(np.uint8)
    n_c, lbl, st, _ = cv2.connectedComponentsWithStats(nonbg, 8)
    specks = np.isin(lbl, [i for i in range(1, n_c) if st[i, cv2.CC_STAT_AREA] < 30]) & (m > 0)
    ghost_px += int(specks.sum())
    fa[specks] = 255
    changed_out = int((fa[outside] != np.asarray(src)[outside]).any(axis=1).sum())
    p = OUTDIR / f"aero_{v}_lowerbody_{TAG}.png"
    Image.fromarray(fa).save(p)
    log["views"][v] = {"source": str(src_p), "v01_input": str(v01_p), "mask": str(mask_p),
                       "output": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                       "bands": info, "ghost_outline_px_cleaned": ghost_px,
                       "pixels_changed_outside_mask_vs_original": changed_out}
log["tile_coverage_used"] = COVERAGE_USED
log["elapsed_seconds"] = round(time.time() - t0, 2)
(OUTDIR / f"aero_lowerbody_{TAG}.json").write_text(json.dumps(log, indent=2), encoding="utf-8")
for v, d in log["views"].items():
    print(v, "outside-changed:", d["pixels_changed_outside_mask_vs_original"], "ghost px cleaned:", d["ghost_outline_px_cleaned"])
    for k2, b in d["bands"].items():
        print("   ", k2, b)
print("elapsed", log["elapsed_seconds"], "s")





