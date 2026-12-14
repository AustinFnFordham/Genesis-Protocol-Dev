"""Aero lower-body correction, stage 2: masked FLUX.1 Fill inpainting.
- Source: refs/aero/prepped/aero-<view>-ref-512x960.png (derived from the hashed originals; never modified).
- Mask: lower body (pelvis/hips/glutes/thighs/knees/lower legs/feet), hands+forearms excluded.
- Inpaint at 768x1440 (lanczos-upscaled copy), then downscale to 512x960 and composite over the
  untouched source with the feathered mask so everything outside the mask is preserved exactly.
Outputs: aero/candidates/aero_<view>_fill_s<seed>_{raw,comp}.png + sidecar JSON.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
PREP = VF / "refs/aero/prepped"
WF = VF / "aero/workflows"
OUT = VF / "aero/candidates"
COMFY_IN = Path("E:/ComfyUI/input")
WF.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
BIG = (768, 1440)


def make_mask(view):
    """Lower-body silhouette (from the original base alpha) dilated ~20px, starting below the
    original waistband; hands/forearms excluded. No open background, so no stray text/signatures."""
    base = {"front": "aero-front-base.webp", "profile": "aero-profile-base.webp", "rear": "rear-base.webp"}[view]
    a = Image.open(VF / "refs/aero" / base).convert("RGBA").resize((512, 960), Image.LANCZOS).getchannel("A")
    sil = a.point(lambda v: 255 if v > 40 else 0)
    region = Image.new("L", (512, 960), 0)
    d = ImageDraw.Draw(region)
    if view in ("front", "rear"):
        d.rectangle([165, 446, 348, 578], fill=255)
        d.rectangle([158, 578, 356, 959], fill=255)
    else:
        d.rectangle([196, 446, 330, 959], fill=255)
    m = Image.composite(sil, Image.new("L", sil.size, 0), region)
    m = m.filter(ImageFilter.MaxFilter(41))               # ~20px dilation for volume changes
    m = Image.composite(m, Image.new("L", m.size, 0), region.filter(ImageFilter.MaxFilter(9)))
    d = ImageDraw.Draw(m)
    d.rectangle([0, 0, 511, 445], fill=0)                 # waistband and everything above kept
    if view in ("front", "rear"):
        d.rectangle([0, 0, 157, 600], fill=0)
        d.rectangle([353, 0, 511, 600], fill=0)
    else:
        d.rectangle([222, 300, 292, 594], fill=0)
    return m.filter(ImageFilter.GaussianBlur(5))


VIEW_TEXT = {
    "front": ("seen from the front. Natural masculine pelvis width with subtle iliac crest at the "
              "waistband, hip line flowing smoothly into the outer thigh, athletic lean thighs with "
              "visible quadriceps and inner-thigh taper, kneecaps facing forward and aligned straight "
              "over the ankles, calves with gentle outward curve, slim ankles, bare feet hip-width "
              "apart, toes pointing forward, flat and firmly grounded with a soft contact shadow"),
    "profile": ("seen in strict left side profile facing the left edge of the image. Natural "
                "forward tilt of the pelvis, rounded gluteal volume clearly projecting behind the "
                "hip, thigh with a gentle forward curve of the quadriceps and hamstring mass behind, "
                "straight knee without hyperextension, calf bulge at the back of the lower leg, heel "
                "directly under the ankle, foot flat on the floor pointing left, firmly grounded"),
    "rear": ("seen from behind. Natural rounded gluteal muscles under the fitted briefs, clear "
             "gluteal fold, hamstrings and inner thighs with athletic definition, back of the knees "
             "aligned straight, calves showing both gastrocnemius heads, Achilles tendons, heels "
             "flat and grounded, feet hip-width apart"),
}

BASE = ("Full-body painted character art of Aero, a lean athletic young Echani man with fair skin, "
        "standing straight in a relaxed neutral pose, wearing fitted dark charcoal boxer briefs with a plain waistband, no text, no logo, no signature. "
        "Lower body {v}. Heroic but believable anatomy, lean not bulky. Stylized modern comic realism, "
        "painterly rendering with selective fine ink contour lines, warm light from the upper left, "
        "plain white background.")

SEEDS = [int(s) for s in sys.argv[1:]] or [3101, 3102]
results = []
for view in ("front", "profile", "rear"):
    src = PREP / f"aero-{view}-ref-512x960.png"
    src_img = Image.open(src).convert("RGB")
    mask = make_mask(view)
    mask.save(WF / f"aero_{view}_lowerbody_mask3_512x960.png")
    # overlay preview for review
    ov = src_img.copy()
    red = Image.new("RGB", ov.size, (255, 0, 0))
    ov = Image.composite(Image.blend(ov, red, 0.45), ov, mask)
    ov.save(WF / f"aero_{view}_lowerbody_mask3_overlay.png")
    big_name = f"vf_aero_{view}_src_768x1440.png"
    big_mask = f"vf_aero_{view}_mask_768x1440.png"
    src_img.resize(BIG, Image.LANCZOS).save(COMFY_IN / big_name)
    mask.resize(BIG, Image.LANCZOS).convert("RGB").save(COMFY_IN / big_mask)
    prompt = BASE.format(v=VIEW_TEXT[view])
    for seed in SEEDS:
        job = f"aero_{view}_fill3_s{seed}"
        g = flux_fill_graph(prompt, big_name, big_mask, seed, steps=28, guidance=30.0,
                            filename_prefix=f"GenesisVF/{job}")
        sc = run_job(g, job + "_raw", OUT, timeout=900, meta={
            "character": "Aero", "view": view, "method": "FLUX.1 Fill fp8 masked inpaint",
            "model": "fluxFillFP8_v10.safetensors", "text_encoders": ["clip_l", "t5xxl_fp8_e4m3fn_scaled"],
            "vae": "ae.safetensors", "seed": seed, "steps": 28, "guidance": 30.0,
            "source_image": str(src), "mask": str(WF / f"aero_{view}_lowerbody_mask3_512x960.png"),
            "prompt": prompt, "stage": "aero_stage3_fill_silmask"})
        raw = Image.open(sc["saved_files"][0]).convert("RGB").resize((512, 960), Image.LANCZOS)
        comp = Image.composite(raw, src_img, mask)
        comp_path = OUT / f"{job}_comp.png"
        comp.save(comp_path)
        results.append(str(comp_path))
print(json.dumps(results, indent=1))

