"""Measure the style seam between regenerated legs and Aero's original hatched rendering.
Skin pixels only (not white background, not dark briefs). Regions:
  REF  = untouched skin outside the mask (torso/arms) in the source  -> style target
  ORIG = source skin inside the mask core (the original legs)        -> style target
  NEW  = candidate skin inside the mask core
Metrics: Lab mean L/a/b, chroma; detail = mean |L - blur(L)| ; ink = share of pixels at least
6 L-units darker than their local blur (hatch/contour strokes).
usage: seam_metrics.py <candidate_pattern with {v}> [label]
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from skimage import color

VF = Path("E:/StarWars/visual-forge")


def lab(img):
    return color.rgb2lab(np.asarray(img).astype(np.float32) / 255.0)


def stats(L, a, b, sel, detail, ink):
    return dict(L=L[sel].mean(), a=a[sel].mean(), b=b[sel].mean(),
                C=np.hypot(a[sel], b[sel]).mean(), detail=detail[sel].mean(), ink=ink[sel].mean() * 100)


def measure(cand_path, view):
    from PIL import Image
    src = Image.open(VF / f"refs/aero/prepped/aero-{view}-ref-512x960.png").convert("RGB")
    cand = Image.open(cand_path).convert("RGB")
    m = np.asarray(Image.open(VF / f"aero/workflows/aero_{view}_lowerbody_mask3_512x960.png").convert("L"))
    out = {}
    for name, img in (("src", src), ("cand", cand)):
        Lab = lab(img)
        L, a, b = Lab[..., 0], Lab[..., 1], Lab[..., 2]
        blur = cv2.GaussianBlur(L, (0, 0), 2.0)
        detail = np.abs(L - blur)
        ink = (blur - L) > 6
        skin = (L < 92) & (L > 38) & (np.hypot(a, b) > 8)
        out[name] = (L, a, b, detail, ink, skin)
    L, a, b, d, k, skin = out["src"]
    ref = stats(L, a, b, skin & (m == 0), d, k)
    orig = stats(L, a, b, skin & (m > 200), d, k)
    L, a, b, d, k, skin = out["cand"]
    new = stats(L, a, b, skin & (m > 200), d, k)
    return ref, orig, new


if __name__ == "__main__":
    pat = sys.argv[1]
    label = sys.argv[2] if len(sys.argv) > 2 else pat
    print(f"== {label}")
    print(f"{'view':8}{'region':6}{'L':>7}{'a':>7}{'b':>7}{'C':>7}{'detail':>8}{'ink%':>7}")
    for v in ("front", "profile", "rear"):
        ref, orig, new = measure(pat.format(v=v), v)
        for n, s in (("REF", ref), ("ORIG", orig), ("NEW", new)):
            print(f"{v:8}{n:6}{s['L']:7.1f}{s['a']:7.1f}{s['b']:7.1f}{s['C']:7.1f}{s['detail']:8.2f}{s['ink']:7.1f}")
        dE = np.sqrt((new['L'] - orig['L'])**2 + (new['a'] - orig['a'])**2 + (new['b'] - orig['b'])**2)
        print(f"{'':8}dE(NEW,ORIG)={dE:5.2f}  detail ratio={new['detail']/orig['detail']:.2f}  ink ratio={new['ink']/max(orig['ink'],1e-6):.2f}")
