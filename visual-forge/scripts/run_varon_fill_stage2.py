"""Varon localized fixes (validation pass), FLUX.1 Fill masked inpainting, composited over the
untouched prepped source so only masked pixels change.
  front  : both hands only (his right hand = screen-left had splayed, elongated fingers).
  profile: shoulder/trapezius/deltoid/upper-arm/chest volume to match the front's broad military
           build. Head, face, crimson eyes, markings, hair, pelvis and legs are outside the mask.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
PREP = VF / "refs/varon/prepped"
WF = VF / "varon/workflows"
OUT = VF / "varon/candidates"
COMFY_IN = Path("E:/ComfyUI/input")
WF.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
BIG = (768, 1440)

STYLE = ("Rich saturated Chiss blue skin, painted comic realism with selective fine ink contour lines, "
         "intentional anatomical shading, warm rim light from the upper left, plain white background, "
         "no text, no signature.")


def mask_for(view):
    m = Image.new("L", (512, 960), 0)
    d = ImageDraw.Draw(m)
    if view == "front":
        d.rounded_rectangle([100, 462, 167, 606], 18, fill=255)   # his right hand (screen-left)
        d.rounded_rectangle([345, 462, 411, 606], 18, fill=255)   # his left hand (screen-right)
        return m.filter(ImageFilter.GaussianBlur(4))
    # profile: below the jaw, shoulders to just above the waistband; back edge widened for volume
    d.polygon([(232, 192), (300, 186), (352, 225), (356, 330), (338, 440), (196, 440),
               (192, 300), (198, 238)], fill=255)
    d.rectangle([0, 0, 511, 188], fill=0)            # head, face, markings, hair locked
    return m.filter(ImageFilter.GaussianBlur(6))


TEXT = {
    "front": ("Full-body painted character art of Varon, a broad-shouldered muscular Chiss man standing "
              "in a neutral front pose, arms relaxed at his sides. Both hands relaxed and natural with "
              "five correctly proportioned fingers, fingers gently curled together, thumbs resting "
              "forward along the outer thigh, believable knuckles and wrists matching the forearm."),
    "profile": ("Full-body painted character art of Varon, a broad-shouldered muscular Chiss soldier in "
                "strict left side profile facing the left edge of the image, standing straight. Broad "
                "military build seen from the side: full rounded deltoid, thick upper arm with biceps "
                "and triceps volume, deep powerful chest, trapezius sloping strongly from the neck into "
                "the shoulder, thick upper back, forearm and hand relaxed at the side."),
}

SEEDS = [int(s) for s in sys.argv[1:]] or [4101, 4102, 4103]
for view in ("front", "profile"):
    src = PREP / f"varon-{view}-ref-512x960.png"
    src_img = Image.open(src).convert("RGB")
    mask = mask_for(view)
    mask.save(WF / f"varon_{view}_fix_mask_512x960.png")
    Image.composite(Image.blend(src_img, Image.new("RGB", src_img.size, (255, 0, 0)), 0.45),
                    src_img, mask).save(WF / f"varon_{view}_fix_mask_overlay.png")
    in_name, m_name = f"vf_varon_{view}_src_768x1440.png", f"vf_varon_{view}_mask_768x1440.png"
    src_img.resize(BIG, Image.LANCZOS).save(COMFY_IN / in_name)
    mask.resize(BIG, Image.LANCZOS).convert("RGB").save(COMFY_IN / m_name)
    prompt = f"{TEXT[view]} {STYLE}"
    for seed in SEEDS:
        job = f"varon_{view}_fix_s{seed}"
        sc = run_job(flux_fill_graph(prompt, in_name, m_name, seed, steps=28, guidance=30.0,
                                     filename_prefix=f"GenesisVF/{job}"),
                     job + "_raw", OUT, timeout=900,
                     meta={"character": "Varon", "view": view, "method": "FLUX.1 Fill masked inpaint",
                           "model": "fluxFillFP8_v10.safetensors", "seed": seed, "steps": 28,
                           "guidance": 30.0, "source_image": str(src),
                           "mask": str(WF / f"varon_{view}_fix_mask_512x960.png"), "prompt": prompt,
                           "stage": "varon_stage2_localized_fix"})
        raw = Image.open(sc["saved_files"][0]).convert("RGB").resize((512, 960), Image.LANCZOS)
        Image.composite(raw, src_img, mask).save(OUT / f"{job}_comp.png")
