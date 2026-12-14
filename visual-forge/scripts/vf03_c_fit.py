"""VF-03 stage C: fit the selected shirt master (s31004) to Aero and Varon, front / left profile / rear.
Method: FLUX.1 Fill in-context diptych. Left panel = the master view (reference, never masked);
right panel = the character base with the VF-03 shirt mask. Only the right panel's masked pixels are
regenerated; the result is cut back to 512x960 and composited over the untouched base, so every pixel
outside the mask stays bit-identical to the base.
Usage: vf03_c_fit.py [char ...] [--views front,profile,rear] [--seeds 32001,32002]"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
SEL = VF / "vf03/garment-master/selected"
MASKS = VF / "vf03/fitting/masks"
COMFY_IN = Path("E:/ComfyUI/input")
W, H, S = 512, 960, 1.5          # panel size; working scale -> 1536x1440 diptych
BASES = {
    "aero": {"front": VF / "aero/selected/aero_front_lowerbody_v02.png",
             "profile": VF / "aero/selected/aero_profile_lowerbody_v02.png",
             "rear": VF / "aero/selected/aero_rear_lowerbody_v02.png"},
    "varon": {"front": VF / "refs/varon/prepped/varon-front-ref-512x960.png",
              "profile": VF / "varon/selected/varon_profile_shoulders_v01.png",
              "rear": VF / "refs/varon/prepped/varon-rear-ref-512x960.png"},
}
REF = {"front": SEL / "vf03_shirt_master_front.png",
       "profile": SEL / "vf03_shirt_master_left_profile_mirrored.png",
       "rear": SEL / "vf03_shirt_master_rear.png"}
WHO = {
    "aero": ("Aero, a lean athletic young human man with pale skin; the shirt hugs a slim, wiry torso with "
             "narrow waist and defined but not bulky shoulders, light tension across the chest, fabric "
             "falling flat over the flat abdomen"),
    "varon": ("Varon, a broad, heavily muscled Chiss soldier with deep blue skin; the shirt stretches over a "
              "wide deep chest, thick trapezius and big rounded shoulders, sleeves tight around thick upper "
              "arms, strong fabric tension across the chest and upper back, a straight military torso"),
}
VIEW = {"front": "front view, facing the viewer",
        "profile": "strict left side profile, facing the left edge of the image",
        "rear": "back view, seen from behind"}


def ref_panel(view, mask_box):
    """Master view scaled so the shirt spans the character's shirt-mask box, on white."""
    ref = Image.open(REF[view]).convert("RGB")
    a = np.asarray(ref).astype(int)
    bg = np.median(a[:6].reshape(-1, 3), axis=0)
    fg = np.abs(a - bg).sum(axis=2) > 40
    ys, xs = np.where(fg)
    ref = ref.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    x0, y0, x1, y1 = mask_box
    scale = min((x1 - x0) / ref.width, (y1 - y0 + 60) / ref.height)
    ref = ref.resize((max(1, int(ref.width * scale)), max(1, int(ref.height * scale))), Image.LANCZOS)
    panel = Image.new("RGB", (W, H), (255, 255, 255))
    # whiten the ref background so it matches the character canvas
    ra = np.asarray(ref).astype(int)
    rb = np.median(ra[:4].reshape(-1, 3), axis=0)
    soft = np.clip((np.abs(ra - rb).sum(axis=2) - 15) / 40.0, 0, 1)[..., None]
    ra = (ra * soft + 255 * (1 - soft)).astype(np.uint8)
    ref = Image.fromarray(ra)
    panel.paste(ref, ((x0 + x1) // 2 - ref.width // 2, y0 - 10))
    return panel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chars", nargs="*", default=["aero", "varon"])
    ap.add_argument("--views", default="front,profile,rear")
    ap.add_argument("--seeds", default="32001,32002")
    ap.add_argument("--out", default=str(VF / "vf03/fitting/candidates"))
    ap.add_argument("--prefill", action="store_true",
                    help="replace the masked base area with shaded ash-grey cloth before inpainting")
    ap.add_argument("--denoise", type=float, default=1.0)
    args = ap.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    wf = VF / "vf03/fitting/workflows"; wf.mkdir(parents=True, exist_ok=True)
    seeds = [int(s) for s in args.seeds.split(",")]
    for ch in args.chars:
        for view in args.views.split(","):
            base = Image.open(BASES[ch][view]).convert("RGB")
            assert base.size == (W, H), base.size
            mask = Image.open(MASKS / f"{ch}_{view}_shirt_mask.png").convert("L")
            ma = np.asarray(mask) > 64
            ys, xs = np.where(ma)
            panel = ref_panel(view, (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
            dip = Image.new("RGB", (2 * W, H), (255, 255, 255))
            right = base
            if args.prefill:
                b = np.asarray(base).astype(float)
                lum = b.mean(axis=2, keepdims=True)
                shade = np.clip((lum / max(lum[ma].mean(), 1)) ** 0.6, 0.55, 1.25)
                cloth = np.array([128, 124, 119], float) * shade
                ms = (np.asarray(mask).astype(float) / 255.0)[..., None]
                right = Image.fromarray((b * (1 - ms) + cloth * ms).clip(0, 255).astype(np.uint8))
            dip.paste(panel, (0, 0)); dip.paste(right, (W, 0))
            dmask = Image.new("L", (2 * W, H), 0); dmask.paste(mask, (W, 0))
            tag = f"{ch}_{view}" + ("_pf" if args.prefill else "")
            dip.save(wf / f"vf03_fit_{tag}_diptych_in.png"); dmask.save(wf / f"vf03_fit_{tag}_diptych_mask.png")
            big = (int(2 * W * S), int(H * S))
            in_name, m_name = f"vf03_fit_{tag}_dip.png", f"vf03_fit_{tag}_dipmask.png"
            dip.resize(big, Image.LANCZOS).save(COMFY_IN / in_name)
            dmask.resize(big, Image.LANCZOS).convert("RGB").save(COMFY_IN / m_name)
            prompt = (
                "A two-panel character equipment sheet. Left panel: a fitted masculine science-fiction "
                "short-sleeve shirt design reference. Right panel: the exact same shirt, identical design, "
                f"worn by {WHO[ch]}, {VIEW[view]}. Same warm ash-grey micro-rib knit body, dark graphite "
                "shoulder yoke with thin brushed-bronze piping, dark graphite tapered side panels edged in "
                "bronze piping, low graphite ribbed mock-neck collar, set-in short sleeves with graphite cuff "
                "bands at the upper bicep, straight hem over the waistband. The fabric follows the body: "
                "tension folds at the armpits and chest, soft self-shadow under the chest and sleeves, the "
                "collar sits on the base of the neck, the cuffs grip the arm. " +
                ("The shirt covers the whole torso, chest, abdomen and lower back, down to the hips, "
                 "no bare midriff. " if args.prefill else "") +
                "Painted comic realism with "
                "selective fine ink contour lines and hatching, warm key light from the upper left, plain "
                "white background, no text, no logo, no signature.")
            for seed in seeds:
                job = f"vf03_fit_{tag}_s{seed}"
                if (out / f"{job}_comp.png").exists():
                    print(job, "exists, skipped"); continue
                sc = run_job(flux_fill_graph(prompt, in_name, m_name, seed, steps=28, guidance=30.0, denoise=args.denoise,
                                             filename_prefix=f"GenesisVF/{job}"),
                             job + "_raw", out, timeout=900,
                             meta={"stage": "vf03_C_fit_diptych", "character": ch, "view": view,
                                   "method": "FLUX.1 Fill in-context diptych (left=master ref, right=masked base)",
                                   "model": "fluxFillFP8_v10.safetensors", "seed": seed, "steps": 28,
                                   "guidance": 30.0, "base": str(BASES[ch][view]), "reference": str(REF[view]),
                                   "mask": str(MASKS / f"{ch}_{view}_shirt_mask.png"), "prompt": prompt,
                                   "work_size": list(big), "prefill": args.prefill, "denoise": args.denoise})
                raw = Image.open(sc["saved_files"][0]).convert("RGB").resize((2 * W, H), Image.LANCZOS)
                right = raw.crop((W, 0, 2 * W, H))
                comp = Image.composite(right, base, mask)
                comp.save(out / f"{job}_comp.png")
                diff = (np.asarray(comp) != np.asarray(base)).any(axis=2)
                assert not diff[np.asarray(mask) == 0].any(), "pixels outside mask changed"
                print(job, "ok", sc.get("elapsed_s"))


if __name__ == "__main__":
    main()
