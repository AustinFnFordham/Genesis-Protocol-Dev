"""VF-03 stage C2: profile fit with a FULL-TORSO mask (the stage-C profile mask left only narrow torso
strips beside the hanging forearm, so FLUX filled them with skin -> crop-top). Here the forearm zone is
added to the mask so the shirt is painted continuously behind the arm, then the untouched base forearm
(hand-traced polygon, y >= ARM_Y0) is restored on top with a 1.5 px feather. Pixels outside the mask are
bit-identical to the base; pixels inside the restored-arm polygon are the base too.
Usage: vf03_c2_fit_profile.py [char ...] [--seeds 32021,32022]"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job
from vf03_c_fit import BASES, MASKS, WHO, ref_panel, W, H, S, COMFY_IN, VF

ARM_Y0, HEM_PROTECT = 345, 470
ARM = {  # forearm outline, 512x960 frame, traced on gridded crops (front edge down, back edge up)
    "aero": [(258, 318), (254, 367), (251, 433), (247, 476), (287, 476), (292, 433), (297, 400),
             (301, 367), (306, 318)],
    "varon": [(259, 318), (261, 367), (258, 400), (255, 450), (252, 476), (289, 476), (293, 450),
              (302, 400), (306, 367), (316, 318)],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chars", nargs="*", default=["aero", "varon"])
    ap.add_argument("--seeds", default="32021,32022")
    ap.add_argument("--neutral-ref", action="store_true",
                    help="use the neutralized side reference (peach key-light band re-toned to ash grey)")
    args = ap.parse_args()
    sfx = ""
    if args.neutral_ref:
        import vf03_c_fit
        vf03_c_fit.REF["profile"] = VF / "vf03/garment-master/selected/vf03_shirt_master_left_profile_neutralized.png"
        sfx = "_nref"
    out = VF / "vf03/fitting/candidates"
    wf = VF / "vf03/fitting/workflows"
    for ch in args.chars:
        base = Image.open(BASES[ch]["profile"]).convert("RGB")
        m0 = Image.open(MASKS / f"{ch}_profile_shirt_mask.png").convert("L")
        armp = Image.new("L", (W, H), 0); ImageDraw.Draw(armp).polygon(ARM[ch], fill=255)
        add = np.asarray(armp.filter(ImageFilter.MaxFilter(9))) > 0
        add[:300] = False; add[466:] = False
        full = np.maximum(np.asarray(m0), (add * 255).astype(np.uint8))
        mask = Image.fromarray(full).filter(ImageFilter.GaussianBlur(1.5))
        mask.save(wf / f"vf03_fit2_{ch}_profile_fulltorso_mask.png")
        arm_keep = np.asarray(armp).copy(); arm_keep[:ARM_Y0] = 0
        arm_keep = Image.fromarray(arm_keep).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
        arm_keep.save(wf / f"vf03_fit2_{ch}_profile_arm_restore.png")
        ma = np.asarray(mask) > 64
        ys, xs = np.where(ma)
        panel = ref_panel("profile", (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        dip = Image.new("RGB", (2 * W, H), "white"); dip.paste(panel, (0, 0)); dip.paste(base, (W, 0))
        dmask = Image.new("L", (2 * W, H), 0); dmask.paste(mask, (W, 0))
        big = (int(2 * W * S), int(H * S))
        in_name, m_name = f"vf03_fit2_{ch}_profile{sfx}_dip.png", f"vf03_fit2_{ch}_profile{sfx}_dipmask.png"
        dip.resize(big, Image.LANCZOS).save(COMFY_IN / in_name)
        dmask.resize(big, Image.LANCZOS).convert("RGB").save(COMFY_IN / m_name)
        prompt = (
            "A two-panel character equipment sheet. Left panel: a fitted masculine science-fiction "
            "short-sleeve shirt design reference, side view. Right panel: the exact same shirt, identical "
            f"design, worn by {WHO[ch]}, strict left side profile facing the left edge of the image, arm "
            "hanging relaxed at the side in front of the torso. The shirt covers the entire torso from the "
            "neck to the hips: chest, abdomen, waist and lower back are all covered by the warm ash-grey "
            "micro-rib knit; dark graphite shoulder yoke with thin brushed-bronze piping, dark graphite "
            "tapered side panel edged in bronze piping running from the armpit down to the hem, low graphite "
            "ribbed mock-neck collar on the base of the neck, set-in short sleeve with a graphite cuff band "
            "at the upper bicep, straight hem over the waistband. Fabric tension across the chest and "
            "shoulder blade, soft self-shadow under the sleeve and where the arm meets the side. Painted "
            "comic realism with selective fine ink contour lines and hatching, warm key light from the upper "
            "left, plain white background, no text, no logo, no signature.")
        for seed in [int(s) for s in args.seeds.split(",")]:
            job = f"vf03_fit2_{ch}_profile{sfx}_s{seed}"
            if (out / f"{job}_comp.png").exists():
                continue
            sc = run_job(flux_fill_graph(prompt, in_name, m_name, seed, filename_prefix=f"GenesisVF/{job}"),
                         job + "_raw", out, timeout=900,
                         meta={"stage": "vf03_C2_fit_profile_fulltorso", "character": ch, "view": "profile",
                               "method": "FLUX.1 Fill diptych, full-torso mask, base forearm restored on top",
                               "model": "fluxFillFP8_v10.safetensors", "seed": seed, "steps": 28,
                               "guidance": 30.0, "base": str(BASES[ch]["profile"]), "prompt": prompt,
                               "mask": str(wf / f"vf03_fit2_{ch}_profile_fulltorso_mask.png"),
                               "arm_restore": str(wf / f"vf03_fit2_{ch}_profile_arm_restore.png"),
                               "arm_polygon": ARM[ch], "neutral_ref": args.neutral_ref})
            raw = Image.open(sc["saved_files"][0]).convert("RGB").resize((2 * W, H), Image.LANCZOS)
            gen = raw.crop((W, 0, 2 * W, H))
            gen.save(out / f"{job}_gen_noarm_restore.png")
            comp = Image.composite(gen, base, mask)
            comp = Image.composite(base, comp, arm_keep)
            comp.save(out / f"{job}_comp.png")
            assert not (np.asarray(comp) != np.asarray(base)).any(axis=2)[np.asarray(mask) == 0].any()
            print(job, "ok")


if __name__ == "__main__":
    main()
