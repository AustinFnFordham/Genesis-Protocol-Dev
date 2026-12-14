"""VF-04A R1i: appearance hygiene on existing R1 outputs (new derivative files only; inputs untouched).
  bandfix  : remove green tint from band hardware except the status light on the ANATOMICAL LEFT
             (front: screen-right temple; left profile: its temple; right profile: none). Deterministic.
  complexion v6: C1-C4 from the bandfixed H1/C1 image. Fixes the remap artifacts reported at Gate A:
             light halo on silhouettes (background-adjacent pixels excluded + soft highlight roll-off) and
             lip-edge greying (dilated lip mask within the mouth boxes). Verifies band/markings/hair unchanged.
  earrings : localized FLUX.1 Fill of the earring boxes only -> earrings-off variant; everything outside the
             boxes is pixel-identical.
Usage: vf04a_r1i_hygiene.py bandfix <img> [...] | complexion <img> | earrings <img> [--seed 47001]"""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from vf04a_r1d_band_v2 import band_masks
from vf04a_r1e_complexion import lab, unlab, skin_mask, VARIANTS

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "vf04a/r1i-hygiene"; OUT.mkdir(parents=True, exist_ok=True)
COMFY_IN = Path("E:/ComfyUI/input")
STATUS_OK = [(380, 345, 430, 392), (745, 335, 800, 385)]       # allowed green: anatomical-left status light
EARRINGS = [(126, 425, 190, 625), (388, 425, 452, 625), (812, 428, 862, 482), (1255, 428, 1305, 482)]
MOUTH = [(225, 470, 355, 540), (575, 470, 650, 540), (1455, 470, 1530, 540)]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def bandfix(path):
    img = Image.open(path).convert("RGB"); a = np.asarray(img).astype(float)
    H, W = a.shape[:2]
    band = np.zeros((H, W), bool)
    for _, mm, full in band_masks(img):
        band |= full
    band = cv2.dilate(band.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    ok = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in STATUS_OK:
        ok[y0:y1, x0:x1] = True
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = band & ~ok & (g > np.maximum(r, b) + 10)
    grey = a.mean(-1, keepdims=True)
    out = a.copy(); out[green] = np.repeat(grey, 3, -1)[green]
    p = OUT / f"{Path(path).stem}_bandfix.png"
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(p)
    print(p.name, "green px neutralized:", int(green.sum()))
    return p


def complexion(path):
    """v7: continuous remap, no hard masks inside the face. Region = skin (v5 mask) closed + holes filled
    (so markings and their antialiased edges are inside), minus band, minus a background-adjacent zone.
    L is mapped piecewise-linearly through (8 -> 8) [black ink/markings fixed], (skin mean -> target) and
    (skin p99.5 -> <=95) [highlight roll-off, no halo]; chroma moves to the target in proportion to
    alpha = (L-8)/(mean-8), so marking edges lerp black->new skin with no brown fringe. Lips (hue<40, a>18
    inside mouth boxes, dilated) keep their colour."""
    from scipy.ndimage import binary_fill_holes
    src = Path(path); img = Image.open(src).convert("RGB")
    Lab = lab(img); L, A, B = Lab[..., 0], Lab[..., 1], Lab[..., 2]
    H, W = L.shape
    sk = skin_mask(Lab) > 0.5
    reg = cv2.morphologyEx(sk.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)) > 0
    reg = binary_fill_holes(reg)
    prot = np.zeros((H, W), bool)
    for _, mm, full in band_masks(img):
        prot |= full
    bg = (L > 80) & (np.hypot(A, B) < 14)
    prot |= cv2.dilate(bg.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    hairish = (L < 30) & (np.hypot(A, B) < 8) & ~binary_fill_holes(sk)
    reg &= ~prot & ~hairish
    mouth = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in MOUTH:
        mouth[y0:y1, x0:x1] = True
    hue = np.degrees(np.arctan2(B, A))
    lips = mouth & (A > 18) & (hue < 40)
    lips = cv2.morphologyEx(lips.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    lips = cv2.dilate(lips, np.ones((3, 3), np.uint8)).astype(np.float32)
    w = cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 1.0) * (1 - cv2.GaussianBlur(lips, (0, 0), 1.2))
    bandz = np.zeros((H, W), bool)
    for _, mm, full in band_masks(img):
        bandz |= full
    w = w * (1 - bandz)                      # v7b: blur must not bleed into the band
    core = sk & reg & (w > 0.95)
    mu = Lab[core].mean(0); p995 = np.percentile(L[core], 99.5)
    Image.fromarray((w * 255).astype(np.uint8)).save(OUT / f"{src.stem}_skinmask_v7b.png")
    prot_chk = np.zeros((H, W), bool)
    for _, mm, full in band_masks(img):
        prot_chk |= full
    rec = {"source": str(src), "source_sha256": sha(src), "method": "Lab continuous remap v7",
           "skin_mean_Lab": mu.round(2).tolist(), "variants": {}}
    for name, t in VARIANTS.items():
        p = OUT / f"{src.stem}_{name}_v7b.png"
        if t is None:
            out = img
        else:
            T = t["L"]; top = min(95.0, T + (p995 - mu[0]) * t["sL"])
            Ln = np.interp(L, [0, 8, mu[0], p995, 100], [0, 8, T, top, min(100, top + 2)])
            al = np.clip((L - 8) / max(1, mu[0] - 8), 0, 1)
            An = A + al * ((t["a"] + (A - mu[1]) * 0.9) - A)
            Bn = B + al * ((t["b"] + (B - mu[2]) * 0.9) - B)
            new = np.stack([Ln, An, Bn], -1)
            out = unlab(Lab * (1 - w[..., None]) + new * w[..., None])
        if not p.exists():
            out.save(p)
        diff = np.abs(np.asarray(Image.open(p)).astype(int) - np.asarray(img).astype(int)).max(-1)
        marks = (L < 14) & (np.hypot(A, B) < 10)
        chk = {"band_px_changed_gt3": int((diff[prot_chk] > 3).sum()),
               "black_marking_px_changed_gt6": int((diff[marks & ~prot_chk] > 6).sum())}
        rec["variants"][name] = {"target": t, "file": str(p), "sha256": sha(p), "checks": chk}
        print(name, chk)
    (OUT / f"{src.stem}_complexion_v7b.json").write_text(json.dumps(rec, indent=2))


def earrings(path, seed):
    from genesis_vf import flux_fill_graph, run_job
    src = Path(path); img = Image.open(src).convert("RGB")
    m = Image.new("L", img.size, 0); d = ImageDraw.Draw(m)
    for box in EARRINGS:
        d.rounded_rectangle(box, radius=8, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    inn, mn = f"vf04a_r1i_{src.stem}_in.png", "vf04a_r1i_earmask.png"
    img.save(COMFY_IN / inn); m.convert("RGB").save(COMFY_IN / mn); m.save(OUT / "r1i_earring_mask.png")
    prompt = ("Semi-realistic painted illustration of plain smooth bronze skin at the side of the jaw and neck and "
              "the soft lower edge of the ear, nothing attached to the ear, and straight glossy black hair falling "
              "behind; painterly brushwork, warm light. Unadorned.")
    job = f"{src.stem}_earoff2_s{seed}"
    sc = run_job(flux_fill_graph(prompt, inn, mn, seed, filename_prefix=f"GenesisVF/{job}"), job + "_raw", OUT,
                 timeout=900, meta={"stage": "vf04a_R1i_earrings_off", "source": str(src), "seed": seed,
                                    "boxes": EARRINGS, "prompt": prompt, "model": "fluxFillFP8_v10.safetensors"})
    raw = Image.open(sc["saved_files"][0]).convert("RGB").resize(img.size, Image.LANCZOS)
    p = OUT / f"{job}.png"; Image.composite(raw, img, m).save(p); print(p.name)


def earrings_klein(path, seed):
    """Fill twice re-invented studs; Klein instruction edit removes them, composited inside the boxes only."""
    from genesis_vf import run_job
    from vf03_c3_fit_profile_klein import klein2_graph
    src = Path(path); img = Image.open(src).convert("RGB")
    m = Image.new("L", img.size, 0); d = ImageDraw.Draw(m)
    for box in EARRINGS:
        d.rounded_rectangle(box, radius=8, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    inn = f"vf04a_r1i_{src.stem}_k_in.png"; img.save(COMFY_IN / inn)
    prompt = ("Remove all earrings, ear studs and dangling chains from her ears; the earlobes are bare and unpierced. "
              "Keep everything else exactly the same.")
    job = f"{src.stem}_earoffK_s{seed}"
    sc = run_job(klein2_graph(prompt, inn, inn, seed, img.width, img.height, 4, f"GenesisVF/{job}"), job + "_raw",
                 OUT, timeout=900, meta={"stage": "vf04a_R1i_earrings_off_klein", "source": str(src), "seed": seed,
                                         "boxes": EARRINGS, "prompt": prompt, "model": "flux-2-klein-4b.safetensors"})
    raw = Image.open(sc["saved_files"][0]).convert("RGB").resize(img.size, Image.LANCZOS)
    p = OUT / f"{job}.png"; Image.composite(raw, img, m).save(p); print(p.name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("op"); ap.add_argument("imgs", nargs="+"); ap.add_argument("--seed", type=int, default=47001)
    a = ap.parse_args()
    for i in a.imgs:
        {"bandfix": lambda p: bandfix(p), "complexion": complexion,
         "earrings": lambda p: earrings(p, a.seed), "earringsK": lambda p: earrings_klein(p, a.seed)}[a.op](i)


if __name__ == "__main__":
    main()
