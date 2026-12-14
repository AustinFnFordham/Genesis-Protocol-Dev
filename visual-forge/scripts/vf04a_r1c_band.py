"""VF-04A R1c: sensory band pass. FLUX.1 Fill at full denoise redraws EYES inside the band region (R1b test),
so the band gets an underpainting first and is then rendered at LOW denoise:
 1) underpainting (not the finished art): each band polygon is filled with obsidian black under an
    upper-left key-light gradient, a top rim highlight, engraved angular ritual-geometry lines a little
    lighter than the band, dark-metal edge lines, and one thin hunter-green light line on the lower edge;
 2) FLUX.1 Fill at denoise D (default 0.45) over the band only (+3 px) renders it into the painting.
    Starting from an opaque dark band, the sampler cannot produce eyes; the result is also checked for
    luminance inside the band (no bright eye-white blobs).
Usage: vf04a_r1c_band.py comp.png [comp.png ...] [--seed 43001] [--denoise 0.45]"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job
from vf04a_r1b_band_hair import BAND

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "vf04a/r1-faces/banded"; OUT.mkdir(parents=True, exist_ok=True)
WF = VF / "vf04a/r1-faces/workflows"
COMFY_IN = Path("E:/ComfyUI/input")
PROMPT = ("Semi-realistic painted illustration, close detail of a slim solid sensory band worn over the eye region, "
          "polished obsidian-black composite following the brow and temples, completely opaque, fine engraved "
          "angular ritual geometry on its surface, delicate dark-metal filigree edging, one thin restrained "
          "hunter-green light line along its lower edge, soft specular highlight from the upper-left key light, "
          "painterly brushwork, selective fine ink contours. The band is smooth and solid; nothing shows through it.")


def underpaint(img):
    a = np.asarray(img).astype(float).copy()
    H, W = a.shape[:2]
    for poly in BAND:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
        mm = np.asarray(m) > 0
        ys, xs = np.where(mm)
        y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        gy = (np.arange(H)[:, None] - y0) / max(1, y1 - y0)
        gx = (np.arange(W)[None, :] - x0) / max(1, x1 - x0)
        light = 1 - 0.55 * gy - 0.25 * gx                                  # upper-left key
        col = np.stack([16 + 26 * light, 17 + 27 * light, 20 + 30 * light], -1)
        a[mm] = col[mm]
        # top rim highlight
        top = mm & ~np.roll(mm, 3, axis=0)
        a[top] = [92, 96, 104]
        # engraved geometry: zigzag chevrons
        g = Image.new("L", (W, H), 0); dg = ImageDraw.Draw(g)
        step = 22; mid = (y0 + y1) / 2; amp = (y1 - y0) * 0.22
        pts = [(x, mid + (amp if (i % 2) else -amp)) for i, x in enumerate(range(x0, x1 + step, step))]
        dg.line(pts, fill=255, width=2)
        for x in range(x0 + step // 2, x1, step * 2):
            dg.polygon([(x, mid - amp * 0.6), (x + 6, mid), (x, mid + amp * 0.6), (x - 6, mid)], outline=255)
        gm = (np.asarray(g) > 0) & mm
        a[gm] = a[gm] * 0.4 + np.array([70, 74, 80]) * 0.6
        # dark-metal edges
        e = Image.new("L", (W, H), 0); ImageDraw.Draw(e).polygon(poly, outline=255, width=2)
        em = np.asarray(e) > 0
        a[em] = [58, 60, 66]
        # hunter-green light line along the lower edge
        bot = mm & ~np.roll(mm, -4, axis=0) & np.roll(mm, -1, axis=0)
        glow = Image.fromarray((bot * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
        gw = (np.asarray(glow).astype(float) / 255)[..., None] * mm[..., None]
        a = a * (1 - gw) + np.array([70, 175, 95]) * gw
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comps", nargs="+")
    ap.add_argument("--seed", type=int, default=43001)
    ap.add_argument("--denoise", type=float, default=0.45)
    a = ap.parse_args()
    for cp in a.comps:
        cp = Path(cp)
        img = Image.open(cp).convert("RGB")
        under = underpaint(img)
        bm = Image.new("L", img.size, 0); d = ImageDraw.Draw(bm)
        for p in BAND:
            d.polygon(p, fill=255)
        bm = bm.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.5))
        stem = cp.stem.replace("_comp", "")
        under.save(WF / f"{stem}_band_underpaint.png")
        inn, mn = f"vf04a_r1c_{stem}_in.png", f"vf04a_r1c_{stem}_m.png"
        under.save(COMFY_IN / inn); bm.convert("RGB").save(COMFY_IN / mn)
        job = f"{stem}_band_d{int(a.denoise*100)}_s{a.seed}"
        sc = run_job(flux_fill_graph(PROMPT, inn, mn, a.seed, denoise=a.denoise, filename_prefix=f"GenesisVF/{job}"),
                     job + "_raw", OUT, timeout=900,
                     meta={"stage": "vf04a_R1c_band", "source": str(cp), "seed": a.seed, "denoise": a.denoise,
                           "model": "fluxFillFP8_v10.safetensors", "prompt": PROMPT, "band_polygons": BAND,
                           "underpaint": str(WF / f"{stem}_band_underpaint.png")})
        raw = Image.open(sc["saved_files"][0]).convert("RGB").resize(img.size, Image.LANCZOS)
        comp = Image.composite(raw, img, bm)
        comp.save(OUT / f"{job}.png")
        inside = np.asarray(comp.convert("L"))[np.asarray(bm) > 200]
        print(job, "band p99 luminance", float(np.percentile(inside, 99)), "max", int(inside.max()))


if __name__ == "__main__":
    main()
