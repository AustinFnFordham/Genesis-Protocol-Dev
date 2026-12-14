"""VF-03 stage F: technical extraction of the fitted shirt as an independent transparent layer, plus a
foreign-pixel audit and equipment-only inspection images.
Alpha = shirt mask AND not background-white AND not body. Body = (a) pixels unchanged from the untouched
base (dE<10: the model left skin/shorts there), (b) skin-hued high-chroma blobs wider than the ~3 px
bronze piping, (c) skin-hued pixels within 5 px of the mask boundary (thin arm/neck edges). Interior
holes < 3000 px are refilled (graphite panels can equal the shorts colour); islands are dropped.
Audit: skin blobs at alpha>0.5 should be 0; alpha outside the mask is hard-asserted 0.
Usage: vf03_f_extract.py char view comp.png [label]"""
import json, sys, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "vf03/equipment"; OUT.mkdir(parents=True, exist_ok=True)
INS = VF / "vf03/inspection/alpha"; INS.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(VF / "scripts"))
from vf03_c_fit import BASES, MASKS  # noqa: E402


def to_lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def extract(ch, view, comp_path, label, mask_path=None):
    base = np.asarray(Image.open(BASES[ch][view]).convert("RGB")).astype(float)
    comp = np.asarray(Image.open(comp_path).convert("RGB")).astype(float)
    mp = Path(mask_path) if mask_path else MASKS / f"{ch}_{view}_shirt_mask.png"
    m = np.asarray(Image.open(mp).convert("L")).astype(float) / 255
    lb, lc = to_lab(base), to_lab(comp)
    # (1) unchanged-from-base pixels are the base itself -> not garment, when the base there is skin,
    #     or when they sit below the generated hem in their column (shorts left visible)
    unchanged = np.sqrt(((lc - lb) ** 2).sum(-1)) < 10
    hb = (np.degrees(np.arctan2(lb[..., 2], lb[..., 1])) + 360) % 360
    cb = np.hypot(lb[..., 1], lb[..., 2])
    base_skin = {"aero": (hb > 20) & (hb < 90) & (cb > 10),
                 "varon": (hb > 200) & (hb < 310) & (cb > 8)}[ch] & (base.min(axis=2) < 235)
    base_skin |= (hb > 35) & (hb < 85) & (cb > 25)          # the base art's warm rim-light line
    changed = (~unchanged) & (m > 0.5)
    below_hem = np.zeros_like(changed)
    for x in range(changed.shape[1]):
        ys_ = np.where(changed[:, x])[0]
        if ys_.size:
            below_hem[ys_.max() + 3:, x] = True
        else:
            below_hem[:, x] = True          # nothing generated in this column: all base
    body = unchanged & (base_skin | below_hem)
    # (2) foreign skin: skin hue + chroma, in blobs wider than the ~3 px bronze piping
    hue = (np.degrees(np.arctan2(lc[..., 2], lc[..., 1])) + 360) % 360
    chroma = np.hypot(lc[..., 1], lc[..., 2])
    skin_hue = {"aero": (hue > 25) & (hue < 85) & (chroma > 16),
                "varon": (hue > 215) & (hue < 300) & (chroma > 14)}[ch]
    sk = Image.fromarray((skin_hue * 255).astype(np.uint8))
    blobs = np.asarray(sk.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(11))) > 0
    skinlike = skin_hue & blobs
    white = comp.min(axis=2) > 246
    a = m.copy()
    a[white] = 0
    a[body] = 0
    a[skinlike] = 0
    # thin skin edges left along the arm/neck contour: skin hue within 5 px of the mask boundary
    # (also the base art's warm rim light carried onto the arm/torso contour)
    edge = ndi.binary_dilation(m < 0.5, iterations=6) & (m >= 0.5)
    edge[452:] = False                      # keep the hem piping
    warm_rim = (hue > 35) & (hue < 85) & (chroma > 28)
    a[(skin_hue | warm_rim) & edge] = 0
    # profile: the mask has an interior hole where the base forearm is restored; the traced polygon
    # sits just inside the real arm, so clear a 5 px band around it (arm-edge pixels; the runtime
    # forearm overlay covers this zone)
    if view == "profile":
        holes = ndi.binary_closing(m >= 0.5, structure=np.ones((1, 71))) & (m < 0.5)
        holes[:300] = False
        a[ndi.binary_dilation(holes, iterations=5)] = 0
    # interior holes (graphite panel == shorts colour) are garment: fill holes < 3000 px
    solid = a > 0.5
    lab_, n_ = ndi.label(ndi.binary_fill_holes(solid) & ~solid)
    if n_:
        sizes = ndi.sum(np.ones_like(lab_), lab_, range(1, n_ + 1))
        small = np.isin(lab_, 1 + np.where(sizes < 3000)[0])
        a[small & (m > 0.5) & ~white & ~skinlike] = 1.0
    # drop disconnected islands (keep the largest component)
    lab2, n2 = ndi.label(a > 0.5)
    if n2 > 1:
        sizes2 = ndi.sum(np.ones_like(lab2), lab2, range(1, n2 + 1))
        a[(lab2 > 0) & (lab2 != 1 + int(np.argmax(sizes2)))] = 0
    # clean: open to drop specks, then a light feather
    A = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    A = A.filter(ImageFilter.GaussianBlur(0.6))
    alpha = np.asarray(A).astype(float) / 255 * (m > 0.02)
    lab3, n3 = ndi.label(alpha > 0.02)
    if n3 > 1:
        sizes3 = ndi.sum(np.ones_like(lab3), lab3, range(1, n3 + 1))
        alpha[(lab3 > 0) & (lab3 != 1 + int(np.argmax(sizes3)))] = 0
    assert not (alpha[m == 0] > 0).any()
    rgba = np.dstack([comp, alpha * 255]).astype(np.uint8)
    name = f"vf03_shirt_{ch}_{view}_{label}"
    Image.fromarray(rgba, "RGBA").save(OUT / f"{name}_rgba_512x960.png")
    Image.fromarray(rgba, "RGBA").resize((480, 900), Image.LANCZOS).save(OUT / f"{name}_rgba_480x900.png")
    # audit
    resid_skin = int((skinlike & (alpha > 0.5)).sum())
    resid_near = int((body & (alpha > 0.5)).sum())
    resid_hue_any = int((skin_hue & (alpha > 0.5)).sum())
    opaque = int((alpha > 0.5).sum())
    # inspection: checker, black, magenta, matte, residual-skin highlight
    ys, xs = np.where(alpha > 0.02)
    box = (max(0, xs.min() - 16), max(0, ys.min() - 16), min(512, xs.max() + 17), min(960, ys.max() + 17))
    tiles = []
    yy, xx = np.mgrid[0:960, 0:512]
    checker = np.where(((yy // 12 + xx // 12) % 2)[..., None] == 0, 200, 150).repeat(3, -1).astype(float)
    for bg in (checker, np.zeros_like(comp), np.tile(np.array([255, 0, 255], float), (960, 512, 1))):
        tiles.append(comp * alpha[..., None] + bg * (1 - alpha[..., None]))
    tiles.append(np.repeat((alpha * 255)[..., None], 3, -1))
    hl = comp * alpha[..., None] + 255 * (1 - alpha[..., None])
    hl[skin_hue & (alpha > 0.5)] = [0, 255, 0]
    tiles.append(hl)
    crops = [Image.fromarray(t.clip(0, 255).astype(np.uint8)).crop(box) for t in tiles]
    w, h = crops[0].size
    sheet = Image.new("RGB", (w * len(crops) + 8 * (len(crops) - 1), h), "white")
    for i, c in enumerate(crops):
        sheet.paste(c, (i * (w + 8), 0))
    sheet.save(INS / f"{name}_alpha_inspection.png")
    rep = {"char": ch, "view": view, "source_comp": str(comp_path), "mask": str(mp), "opaque_px": opaque,
           "skin_blob_at_alpha_gt_0.5": resid_skin, "body_classified_at_alpha_gt_0.5": resid_near, "skin_hue_any_incl_piping": resid_hue_any,
           "alpha_outside_mask_px": 0,
           "rgba_sha256": hashlib.sha256((OUT / f"{name}_rgba_512x960.png").read_bytes()).hexdigest()}
    (INS / f"{name}_audit.json").write_text(json.dumps(rep, indent=2))
    return rep


if __name__ == "__main__":
    ch, view, comp = sys.argv[1:4]
    label = sys.argv[4] if len(sys.argv) > 4 else "cand"
    mask_path = sys.argv[5] if len(sys.argv) > 5 else None
    print(json.dumps(extract(ch, view, comp, label, mask_path), indent=1))
