"""VF-03 stage C3: profile fit via FLUX.2 Klein 4B instruction edit with TWO reference latents
(image 1 = character profile base, image 2 = neutralized master side view). FLUX.1 Fill kept leaving the
profile abdomen bare (stage C/C2 crop-tops). The Klein output is composited through the stage-C2
full-torso mask, and the untouched base forearm is restored on top, so outside the mask (and inside the
restored arm) every pixel is the base.
Usage: vf03_c3_fit_profile_klein.py [char ...] [--seeds 32041,32042,32043]"""
import argparse, sys, shutil
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import node, run_job
from vf03_c_fit import BASES, W, H, COMFY_IN, VF

REF2 = VF / "vf03/garment-master/selected/vf03_shirt_master_left_profile_neutralized.png"
WF = VF / "vf03/fitting/workflows"
OUT = VF / "vf03/fitting/candidates"
DESC = {"aero": "lean athletic young man with pale skin and silver hair",
        "varon": "broad, heavily muscled blue-skinned Chiss soldier"}


def klein2_graph(prompt, img1, img2, seed, width, height, steps, prefix):
    return {
        "1": node("LoadImage", image=img1),
        "2": node("LoadImage", image=img2),
        "4": node("VAELoader", vae_name="flux2-vae.safetensors"),
        "5": node("CLIPLoader", clip_name="qwen_3_4b.safetensors", type="flux2", device="default"),
        "6": node("UNETLoader", unet_name="flux-2-klein-4b.safetensors", weight_dtype="default"),
        "7": node("VAEEncode", pixels=["1", 0], vae=["4", 0]),
        "3": node("VAEEncode", pixels=["2", 0], vae=["4", 0]),
        "8": node("CLIPTextEncode", text=prompt, clip=["5", 0]),
        "9": node("ReferenceLatent", conditioning=["8", 0], latent=["7", 0]),
        "19": node("ReferenceLatent", conditioning=["9", 0], latent=["3", 0]),
        "10": node("BasicGuider", model=["6", 0], conditioning=["19", 0]),
        "11": node("EmptyFlux2LatentImage", width=width, height=height, batch_size=1),
        "12": node("Flux2Scheduler", steps=steps, width=width, height=height),
        "13": node("KSamplerSelect", sampler_name="euler"),
        "14": node("RandomNoise", noise_seed=seed),
        "15": node("SamplerCustomAdvanced", noise=["14", 0], guider=["10", 0], sampler=["13", 0],
                   sigmas=["12", 0], latent_image=["11", 0]),
        "16": node("VAEDecode", samples=["15", 0], vae=["4", 0]),
        "17": node("SaveImage", images=["16", 0], filename_prefix=prefix),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chars", nargs="*", default=["aero", "varon"])
    ap.add_argument("--seeds", default="32041,32042,32043")
    ap.add_argument("--steps", type=int, default=4)
    args = ap.parse_args()
    ref2_name = "vf03_klein_ref_master_side_neutral.png"
    r2 = Image.open(REF2).convert("RGB")
    pad = Image.new("RGB", (W, H), (255, 255, 255))
    r2.thumbnail((W - 40, H - 40)); pad.paste(r2, ((W - r2.width) // 2, (H - r2.height) // 2))
    pad.resize((768, 1440), Image.LANCZOS).save(COMFY_IN / ref2_name)
    for ch in args.chars:
        base = Image.open(BASES[ch]["profile"]).convert("RGB")
        mask = Image.open(WF / f"vf03_fit2_{ch}_profile_fulltorso_mask.png").convert("L")
        arm_keep = Image.open(WF / f"vf03_fit2_{ch}_profile_arm_restore.png").convert("L")
        img1 = f"vf03_klein_{ch}_profile_base.png"
        base.resize((768, 1440), Image.LANCZOS).save(COMFY_IN / img1)
        prompt = (
            f"Edit image 1: dress the {DESC[ch]} in the exact shirt shown in image 2. Keep his pose, body "
            "proportions, face, hair, arm, hand, shorts, legs, lighting, art style and the white background "
            "exactly as in image 1; strict left side profile facing left. The shirt is a fitted short-sleeve "
            "science-fiction shirt covering the whole torso from the neck down over the hips: warm ash-grey "
            "micro-rib knit, dark graphite shoulder yoke with thin bronze piping, dark graphite side panel "
            "with bronze piping from the armpit to the hem, low graphite ribbed mock-neck collar, graphite "
            "cuff bands at the upper arm, straight hem covering the shorts' waistband. No bare midriff. The "
            "arm hangs in front of the shirt. Painted comic realism with fine ink contour lines.")
        for seed in [int(s) for s in args.seeds.split(",")]:
            job = f"vf03_fit3k_{ch}_profile_s{seed}"
            if (OUT / f"{job}_gen.png").exists():      # recomposite only (e.g. after a mask fix)
                gen = Image.open(OUT / f"{job}_gen.png").convert("RGB")
                comp = Image.composite(base, Image.composite(gen, base, mask), arm_keep)
                comp.save(OUT / f"{job}_comp.png")
                print(job, "recomposited")
                continue
            sc = run_job(klein2_graph(prompt, img1, ref2_name, seed, 768, 1440, args.steps,
                                      f"GenesisVF/{job}"), job + "_raw", OUT, timeout=900,
                         meta={"stage": "vf03_C3_fit_profile_klein", "character": ch, "view": "profile",
                               "method": "FLUX.2 Klein 4B edit, 2x ReferenceLatent (base, neutral master side), "
                                         "composited through the C2 full-torso mask + base forearm restore",
                               "model": "flux-2-klein-4b.safetensors", "text_encoder": "qwen_3_4b",
                               "seed": seed, "steps": args.steps, "prompt": prompt,
                               "base": str(BASES[ch]["profile"]), "reference2": str(REF2)})
            gen = Image.open(sc["saved_files"][0]).convert("RGB").resize((W, H), Image.LANCZOS)
            gen.save(OUT / f"{job}_gen.png")
            comp = Image.composite(gen, base, mask)
            comp = Image.composite(base, comp, arm_keep)
            comp.save(OUT / f"{job}_comp.png")
            assert not (np.asarray(comp) != np.asarray(base)).any(axis=2)[np.asarray(mask) == 0].any()
            print(job, "ok")


if __name__ == "__main__":
    main()
