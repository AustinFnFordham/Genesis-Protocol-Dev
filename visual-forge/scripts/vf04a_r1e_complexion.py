"""VF-04A R1e: complexion variants by a deterministic Lab skin-tone remap of ONE approved face/band render
(no regeneration, so face, band and hair stay identical across variants and no eyes can appear).
Skin mask: warm, moderately chromatic pixels (Lab), excluding the band, hair, black markings, lips and the
light background; feathered. Each variant maps skin L/a/b statistics to a target mean and spread.
Usage: vf04a_r1e_complexion.py source.png"""
import json, sys, hashlib
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "vf04a/r1-faces/complexion"; OUT.mkdir(parents=True, exist_ok=True)
# target skin mean (L 0-100, a, b) and L-spread scale
VARIANTS = {
    "C1_bronze":    None,                                # base as rendered: warm tan/bronze
    "C2_umber":     dict(L=36, a=15, b=22, sL=0.85),     # deep brown
    "C3_olive":     dict(L=66, a=8, b=20, sL=0.95),      # light olive
    "C4_moonpale":  dict(L=78, a=6, b=9, sL=0.90),       # cool pale, faintly ashen (still human)
}


def lab(img):
    x = cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2LAB).astype(float)
    return np.stack([x[..., 0] * 100 / 255, x[..., 1] - 128, x[..., 2] - 128], -1)


def unlab(L):
    x = np.stack([L[..., 0] * 255 / 100, L[..., 1] + 128, L[..., 2] + 128], -1).clip(0, 255).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(x, cv2.COLOR_LAB2RGB))


HAIR_RIM = [  # copper rim light on the hair crown in the profile panels (not skin)
    [(700, 160), (1000, 160), (1000, 330), (800, 330), (700, 300)],
    [(1100, 160), (1460, 160), (1440, 300), (1300, 330), (1100, 330)],
]


def skin_mask(Lab):
    """v2: v1 (hue 30-80, chroma>14) missed shadowed / rim-lit skin (blotches on shoulders and temples).
    Broad skin test, then fill enclosed holes that are skin-like (L>25, chroma>4); black markings
    (L<=25) and lips stay out; hair-crown rim light is excluded geometrically."""
    from PIL import ImageDraw
    from scipy.ndimage import binary_fill_holes
    L, a, b = Lab[..., 0], Lab[..., 1], Lab[..., 2]
    chroma = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a))
    m = (((L > 25) & (chroma > 8)) | ((L > 12) & (chroma > 10))) & (L < 92) & (hue > 0) & (hue < 88)
    # v5: warm dark jaw/neck shadow (L 12-25, chromatic) is skin; black markings are near-neutral (chroma<10)
    H, W = L.shape
    yy = np.arange(H)[:, None] * np.ones((1, W))
    # v3: lips test limited to the mouth rows; unrestricted it also caught shadowed skin (L~43, hue~47)
    xx = np.ones((H, 1)) * np.arange(W)[None, :]
    mouth = (yy > 470) & (yy < 540) & (((xx > 225) & (xx < 355)) | ((xx > 575) & (xx < 650)) | ((xx > 1455) & (xx < 1530)))
    lips = (a > 20) & (hue < 48) & (L < 50) & mouth   # v4: mouth boxes only (v3 rows also caught cheeks)
    m &= ~lips
    ex = Image.new("L", (W, H), 0); d = ImageDraw.Draw(ex)
    for poly in HAIR_RIM:
        d.polygon(poly, fill=255)
    m &= ~(np.asarray(ex) > 0)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab_, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros(m.shape, bool)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 400:
            keep |= lab_ == i
    holes = binary_fill_holes(keep) & ~keep & (L > 12) & (chroma > 6) & ~lips
    keep |= holes
    return cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 1.6)


def main():
    src = Path(sys.argv[1]); img = Image.open(src).convert("RGB")
    Lab = lab(img); w = skin_mask(Lab)
    core = w > 0.9
    mu = Lab[core].mean(0); sd = Lab[core, 0].std()
    Image.fromarray((w * 255).astype(np.uint8)).save(OUT / f"{src.stem}_skinmask_m5.png")
    rec = {"source": str(src), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
           "skin_mean_Lab": mu.round(2).tolist(), "skin_L_sd": round(float(sd), 2), "variants": {}}
    for name, t in VARIANTS.items():
        if t is None:
            out = img
        else:
            new = Lab.copy()
            new[..., 0] = t["L"] + (Lab[..., 0] - mu[0]) * t["sL"]
            new[..., 1] = t["a"] + (Lab[..., 1] - mu[1]) * 0.9
            new[..., 2] = t["b"] + (Lab[..., 2] - mu[2]) * 0.9
            mix = Lab * (1 - w[..., None]) + new * w[..., None]
            out = unlab(mix)
        p = OUT / f"{src.stem}_{name}_m5.png"
        if not p.exists():
            out.save(p)
        rec["variants"][name] = {"target": t, "file": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        print(name, p)
    (OUT / f"{src.stem}_complexion.json").write_text(json.dumps(rec, indent=2))


if __name__ == "__main__":
    main()
