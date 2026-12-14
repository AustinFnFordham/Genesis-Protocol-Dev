"""VF-03 stage C4: finish the Klein profile fits.
1) per image, find the generated sleeve-cuff bottom inside the arm polygon (lowest dark low-chroma row)
   and restore the untouched base arm from just below it (removes the band of re-drawn upper arm);
2) style harmonization: FLUX.1 Fill at denoise 0.40 over the shirt only (full-torso mask minus the
   restored arm), prompted with the base art style, so the Klein ink-hatching settles into the bases'
   painterly comic realism without changing the design; 3) restore the arm again; composite over base.
Usage: vf03_c4_profile_harmonize.py aero:32043 varon:32042 ... [--seeds 34001] [--denoise 0.4]"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job
from vf03_c_fit import BASES, WHO, W, H, COMFY_IN, VF
from vf03_c2_fit_profile import ARM
from vf03_f_extract import to_lab

WF = VF / "vf03/fitting/workflows"
OUT = VF / "vf03/fitting/candidates"
BIG = (768, 1440)


def cuff_bottom(gen, ch):
    poly = Image.new("L", (W, H), 0); ImageDraw.Draw(poly).polygon(ARM[ch], fill=255)
    pa = np.asarray(poly) > 0
    lab = to_lab(np.asarray(gen).astype(float))
    cloth = (np.hypot(lab[..., 1], lab[..., 2]) < 9) & (lab[..., 0] < 62)
    rows = [y for y in range(300, 420) if pa[y].any() and cloth[y][pa[y]].mean() > 0.6]
    return (max(rows) + 2) if rows else 345


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("picks", nargs="+")
    ap.add_argument("--seeds", default="34001")
    ap.add_argument("--denoise", type=float, default=0.40)
    args = ap.parse_args()
    for pick in args.picks:
        ch, s = pick.split(":")
        base = Image.open(BASES[ch]["profile"]).convert("RGB")
        gen = Image.open(OUT / f"vf03_fit3k_{ch}_profile_s{s}_gen.png").convert("RGB")
        mask = Image.open(WF / f"vf03_fit2_{ch}_profile_fulltorso_mask.png").convert("L")
        y0 = cuff_bottom(gen, ch)
        armp = Image.new("L", (W, H), 0); ImageDraw.Draw(armp).polygon(ARM[ch], fill=255)
        keep = np.asarray(armp).copy(); keep[:y0] = 0
        keep = Image.fromarray(keep).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
        stage1 = Image.composite(base, Image.composite(gen, base, mask), keep)
        hmask = Image.fromarray(np.minimum(np.asarray(mask), 255 - np.asarray(keep)).astype(np.uint8))
        tag = f"{ch}_profile_k{s}"
        stage1.save(WF / f"vf03_fit4_{tag}_stage1.png"); hmask.save(WF / f"vf03_fit4_{tag}_harm_mask.png")
        in_name, m_name = f"vf03_fit4_{tag}_in.png", f"vf03_fit4_{tag}_mask.png"
        stage1.resize(BIG, Image.LANCZOS).save(COMFY_IN / in_name)
        hmask.resize(BIG, Image.LANCZOS).convert("RGB").save(COMFY_IN / m_name)
        prompt = (f"Full-body painted character art of {WHO[ch]}, strict left side profile, wearing a fitted "
                  "ash-grey micro-rib knit short-sleeve shirt with dark graphite shoulder yoke and side panel, "
                  "thin bronze piping, graphite mock-neck collar and cuff bands. Painterly comic realism, soft "
                  "painted cloth modelling with selective fine ink contour lines, subtle fabric tension and "
                  "self-shadow, warm key light from the upper left, plain white background, no text.")
        for seed in [int(x) for x in args.seeds.split(",")]:
            job = f"vf03_fit4_{tag}_h{int(args.denoise*100)}_s{seed}"
            if (OUT / f"{job}_comp.png").exists():
                continue
            sc = run_job(flux_fill_graph(prompt, in_name, m_name, seed, denoise=args.denoise,
                                         filename_prefix=f"GenesisVF/{job}"), job + "_raw", OUT, timeout=900,
                         meta={"stage": "vf03_C4_profile_harmonize", "character": ch, "view": "profile",
                               "klein_source": f"vf03_fit3k_{ch}_profile_s{s}_gen.png", "cuff_bottom_y": y0,
                               "method": "FLUX.1 Fill low-denoise style harmonization over shirt only",
                               "model": "fluxFillFP8_v10.safetensors", "seed": seed, "denoise": args.denoise,
                               "steps": 28, "guidance": 30.0, "prompt": prompt})
            raw = Image.open(sc["saved_files"][0]).convert("RGB").resize((W, H), Image.LANCZOS)
            comp = Image.composite(base, Image.composite(raw, stage1, hmask), keep)
            comp = Image.composite(comp, base, mask)
            comp.save(OUT / f"{job}_comp.png")
            assert not (np.asarray(comp) != np.asarray(base)).any(axis=2)[np.asarray(mask) == 0].any()
            print(job, "cuff_y", y0, "ok")


if __name__ == "__main__":
    main()
