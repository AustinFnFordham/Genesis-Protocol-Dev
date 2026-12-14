"""VF-04A R1d: sensory band v2. R1c (vf04a_r1c_band.py) read as a flat rectangular cloth blindfold with
stitched zigzags (rejected on review). v2 changes the underpainting, not the method:
 - contoured shape: top edge follows the brow, lower edge notches over the nose bridge, ends taper and
   tuck UNDER the hair (hair pixels at the band ends are excluded from the mask so they stay on top);
 - glossy obsidian volume: bevel from a distance transform (lit top bevel, dark lower bevel), horizontal
   wrap falloff toward the far side, a broken specular streak from the upper-left key;
 - fine dark-metal inlay double line inset along both edges, a small central ritual sigil (front),
   faint engraved angular glyphs (darker than the gloss, not light stitches), tactile nodes at the temples;
 - a single small hunter-green status slit on the character's ANATOMICAL LEFT temple only
   (screen-right in front view, visible in the left profile, absent in the right-facing profile).
Then FLUX.1 Fill at low denoise over the band only. Starting from an opaque band, no eyes can be drawn.
Usage: vf04a_r1d_band_v2.py comp.png [...] [--seed 44001] [--denoise 0.5] [--preview]"""
import argparse, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "vf04a/r1-faces/banded-v2"; OUT.mkdir(parents=True, exist_ok=True)
WF = VF / "vf04a/r1-faces/workflows"; WF.mkdir(parents=True, exist_ok=True)
COMFY_IN = Path("E:/ComfyUI/input")

FRONT = [(162, 352), (200, 342), (250, 338), (290, 338), (330, 338), (380, 342), (422, 352),
         (424, 396), (382, 408), (330, 407), (305, 399), (290, 393), (275, 399), (250, 407), (200, 408), (160, 396)]
PROF = [(585, 338), (620, 334), (680, 332), (740, 334), (800, 342), (845, 352),
        (848, 384), (800, 392), (740, 402), (680, 408), (622, 410), (596, 406), (587, 390), (583, 360)]
# v2b (slimmer, below the brows) supersedes the first v2 polygons; the d50/d35/d28 tests used:
# FRONT_v2a top y 323-344 / PROF_v2a top y 318-344 (see sidecars).
MIRROR_X = 2105
RIGHT = [(MIRROR_X - x, y) for x, y in PROF]
# per panel: polygon, sigil centre or None, status slit centre or None, wrap direction (+1 = far side at +x),
# hair-exclusion test (x -> bool, where dark hair may overlap the band end)
PANELS = [
    dict(poly=FRONT, sigil=(290, 356), status=(408, 368), wrap=0, hair=lambda x: (x < 172) | (x > 414),
         nodes=[(182, 372), (196, 368), (388, 368), (402, 372)]),
    dict(poly=PROF, sigil=None, status=(772, 358), wrap=+1, hair=lambda x: x > 770,
         nodes=[(712, 362), (730, 360), (748, 360)]),
    dict(poly=RIGHT, sigil=None, status=None, wrap=-1, hair=lambda x: x < MIRROR_X - 770,
         nodes=[(MIRROR_X - 712, 362), (MIRROR_X - 730, 360), (MIRROR_X - 748, 360)]),
]
PROMPT = ("Semi-realistic painted illustration, close detail of a contoured sensory band worn over the eye region, "
          "a single solid piece of polished obsidian-black volcanic glass and composite, curved to the brow and "
          "temples and tucked under the hair, completely opaque, glossy with a soft specular highlight from the "
          "upper-left key light, fine dark-metal inlay lines along its edges, faint engraved angular ritual "
          "geometry, a small dark-metal sigil at the centre of the brow, tiny tactile studs at the temples, one "
          "tiny restrained hunter-green status light. Painterly brushwork, selective fine ink contours. "
          "Hard polished material, not fabric, not a visor, not goggles; nothing shows through it.")


def poly_mask(poly, W, H):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    return np.asarray(m) > 0


def band_masks(img):
    W, H = img.size
    lum = np.asarray(img.convert("L")).astype(float)
    hsv = np.asarray(img.convert("HSV")).astype(float)
    xs = np.arange(W)[None, :].repeat(H, 0)
    out = []
    for p in PANELS:
        mm = poly_mask(p["poly"], W, H)
        hair = (lum < 48) & (hsv[..., 1] < 120) & p["hair"](xs)
        hair = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        # never stand out into the background past the facial profile (at most ~2 px proud of the skin)
        bg = (lum > 190) & (hsv[..., 1] < 60)
        bg = cv2.erode(bg.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        mm = mm & ~bg
        out.append((p, mm & ~hair, mm))
    return out


def underpaint(img):
    a = np.asarray(img).astype(float).copy()
    H, W = a.shape[:2]
    for p, mm, full in band_masks(img):  # 'full' = polygon minus background (hair still included)
        ys, xs = np.where(full)
        y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        dist = cv2.distanceTransform(full.astype(np.uint8), cv2.DIST_L2, 5)
        gy = (np.arange(H)[:, None] - y0) / max(1, y1 - y0) * np.ones((1, W))
        gx = (np.arange(W)[None, :] - x0) / max(1, x1 - x0) * np.ones((H, 1))
        if p["wrap"] == 0:
            wrap = np.cos((gx - 0.45) * np.pi * 0.95).clip(0.15, 1)       # turns away at both temples
        elif p["wrap"] > 0:
            wrap = (1 - 0.75 * gx).clip(0.2, 1)                           # front lit, recedes backward
        else:
            wrap = (0.25 + 0.75 * gx).clip(0.2, 1)
        base = 10 + 22 * wrap * (1 - 0.6 * gy)
        col = np.stack([base, base * 1.03 + 1, base * 1.12 + 2], -1)
        # bevel: top bevel lit, lower bevel dark
        bev = np.exp(-dist / 3.0)
        col += (bev * (gy < 0.5) * 55 * wrap)[..., None]
        col *= (1 - 0.5 * bev * (gy >= 0.5))[..., None]
        # broken specular streak in the upper third
        rng = np.random.default_rng(7)
        streak = np.exp(-((gy - 0.26) / 0.07) ** 2) * wrap ** 2
        breaks = np.repeat(rng.uniform(0.35, 1, size=(1, W // 18 + 1)), 18, axis=1)[:, :W]
        breaks = cv2.GaussianBlur(breaks.astype(np.float32), (0, 0), 6)
        col += (streak * breaks * 70)[..., None]
        # engraved glyphs: darker angular marks along the centre line
        g = Image.new("L", (W, H), 0); dg = ImageDraw.Draw(g)
        mid = y0 + (y1 - y0) * 0.58; amp = (y1 - y0) * 0.11
        step = 26
        for i, x in enumerate(range(x0 + 20, x1 - 20, step)):
            if p["sigil"] and abs(x - p["sigil"][0]) < 34:
                continue
            dg.line([(x - 7, mid + amp), (x, mid - amp), (x + 7, mid + amp)], fill=255, width=1)
            if i % 2:
                dg.line([(x, mid - amp - 4), (x, mid - amp - 9)], fill=255, width=1)
        gm = (np.asarray(g) > 0) & full
        col[gm] = col[gm] * 0.45
        # dark-metal inlay double lines inset along the contour
        for inset, val in ((4, 104), (7, 70)):
            k = np.ones((2 * inset + 1, 2 * inset + 1), np.uint8)
            er = cv2.erode(full.astype(np.uint8), k)
            edge = (er > 0) & ~(cv2.erode(er, np.ones((3, 3), np.uint8)) > 0)
            col[edge] = col[edge] * 0.3 + np.array([val, val + 2, val + 8]) * 0.7 * wrap[edge][:, None] ** 0.5
        # outer edge
        oe = full & ~(cv2.erode(full.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
        col[oe] = [40, 41, 46]
        # tactile nodes
        n = Image.new("L", (W, H), 0); dn = ImageDraw.Draw(n)
        hl = Image.new("L", (W, H), 0); dh = ImageDraw.Draw(hl)
        for cx, cy in p["nodes"]:
            dn.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=255)
            dh.point([(cx - 1, cy - 1)], fill=255)
        nm = (np.asarray(n) > 0) & full
        col[nm] = [62, 64, 70]
        col[(np.asarray(hl) > 0) & full] = [150, 152, 158]
        # central sigil: diamond with inner ring
        if p["sigil"]:
            cx, cy = p["sigil"]
            s = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(s)
            ds.polygon([(cx, cy - 13), (cx + 11, cy), (cx, cy + 13), (cx - 11, cy)], outline=255, width=2)
            ds.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], outline=255, width=1)
            ds.line([(cx - 22, cy), (cx - 13, cy)], fill=255); ds.line([(cx + 13, cy), (cx + 22, cy)], fill=255)
            sm = (np.asarray(s) > 0) & full
            col[sm] = [118, 120, 128]
        # status slit (anatomical left only)
        if p["status"]:
            cx, cy = p["status"]
            st = Image.new("L", (W, H), 0); ImageDraw.Draw(st).rounded_rectangle(
                [cx - 6, cy - 1, cx + 6, cy + 1], radius=1, fill=255)
            glow = np.asarray(st.filter(ImageFilter.GaussianBlur(2.0))).astype(float) / 255 * full
            core = (np.asarray(st) > 0) & full
            col = col * (1 - 0.6 * glow[..., None]) + np.array([40, 120, 64]) * 0.6 * glow[..., None]
            col[core] = [96, 200, 120]
        a[mm] = col[mm]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def fill_mask(img):
    W, H = img.size
    m = np.zeros((H, W), bool)
    for _, mm, _ in band_masks(img):
        m |= mm
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(
        ImageFilter.GaussianBlur(1.2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comps", nargs="+")
    ap.add_argument("--seed", type=int, default=44001)
    ap.add_argument("--denoise", type=float, default=0.5)
    ap.add_argument("--preview", action="store_true", help="write the underpainting only")
    a = ap.parse_args()
    for cp in a.comps:
        cp = Path(cp)
        img = Image.open(cp).convert("RGB")
        under = underpaint(img)
        bm = fill_mask(img)
        stem = cp.stem.replace("_comp", "")
        under.save(WF / f"{stem}_band2_underpaint.png")
        if a.preview:
            print("underpaint", WF / f"{stem}_band2_underpaint.png"); continue
        inn, mn = f"vf04a_r1d_{stem}_in.png", f"vf04a_r1d_{stem}_m.png"
        under.save(COMFY_IN / inn); bm.convert("RGB").save(COMFY_IN / mn)
        job = f"{stem}_band2b_d{int(a.denoise*100)}_s{a.seed}"
        if (OUT / f"{job}.png").exists():
            print("exists", job); continue
        sc = run_job(flux_fill_graph(PROMPT, inn, mn, a.seed, denoise=a.denoise, filename_prefix=f"GenesisVF/{job}"),
                     job + "_raw", OUT, timeout=900,
                     meta={"stage": "vf04a_R1d_band_v2", "source": str(cp), "seed": a.seed, "denoise": a.denoise,
                           "model": "fluxFillFP8_v10.safetensors", "prompt": PROMPT,
                           "band_polygons": [p["poly"] for p in PANELS],
                           "underpaint": str(WF / f"{stem}_band2_underpaint.png")})
        raw = Image.open(sc["saved_files"][0]).convert("RGB").resize(img.size, Image.LANCZOS)
        comp = Image.composite(raw, img, bm)
        comp.save(OUT / f"{job}.png")
        inside = np.asarray(comp.convert("L"))[np.asarray(bm) > 200]
        print(job, "band p99 luminance", float(np.percentile(inside, 99)), "max", int(inside.max()))


if __name__ == "__main__":
    main()
