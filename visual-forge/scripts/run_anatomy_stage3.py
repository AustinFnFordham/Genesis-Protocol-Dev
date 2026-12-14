"""Stage 3 anatomy reference sheet: Qwen-Image + InstantX Union openpose (route C) vs Qwen prompt-only
refined (route B2). Fixes from stage 2 review: hip-width parallel stance, flat seamless background,
painterly volume instead of cel shading, no ecorche/cutaway intrusion, moderated lats.
"""
import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import qwen_t2i_graph, qwen_pose_graph, run_job

OUT = "E:/StarWars/visual-forge/anatomy-reference/candidates"
POSE = "genesis_pose_sheet_3view_1536x1024.png"

SUBJECT = (
    "the same single adult man drawn three times with an identical body and identical proportions, "
    "short dark cropped hair, calm neutral expression, lean athletic heroic but believable male physique, "
    "about eight heads tall, natural sloping trapezius flowing into rounded deltoids, believable chest "
    "and back volume with moderate lats, correctly proportioned upper arms and forearms, relaxed natural "
    "hands with five fingers hanging beside the thighs, skeletal pelvis with the iliac crest visible "
    "above the exterior hip, natural rounded gluteal volume, athletic thighs, straight legs with knees "
    "aligned over the ankles, defined calves, feet hip-width apart, legs parallel and not spread, bare "
    "feet flat on the floor pointing forward, both feet planted on one shared ground line with a soft "
    "contact shadow, wearing plain fitted dark charcoal boxer briefs with no logo"
)
STYLE = (
    "semi-realistic painted concept art in a stylized modern comic realism style, rendered form and "
    "volume with soft brush texture, selective fine ink linework on contours only, intentional anatomical "
    "shading, warm key light from the upper left and cool fill light, plain flat seamless neutral "
    "slate-grey background with no floor texture and no room"
)
NEG = ("nude, genitals, woman, text, labels, logo, watermark, extra figures, cropped feet, deformed hands, "
       "bow legs, wide stance, spread legs, anatomical cutaway, ecorche, muscle diagram, skeleton, bones, "
       "anime, flat cel shading, wooden floor, room interior, lens flare, bodybuilder, oversized lats")

LAYOUT = ("A professional character anatomy turnaround reference sheet with exactly three full-body "
          "figures side by side, evenly spaced, the same size, standing on the same ground line. Left "
          "figure: front view facing the viewer. Middle figure: strict side profile, the man faces the "
          "left edge of the image. Right figure: back view, facing away, we see his back and the back of "
          "his head.")

pos = f"{LAYOUT} {SUBJECT}. {STYLE}. Head to feet fully visible in every figure, no text."

for seed in (88201, 88301):
    g = qwen_pose_graph(pos, NEG, POSE, seed, cn_strength=0.75, cn_end=0.55,
                        filename_prefix=f"GenesisVF/anatomy_sheet_qwenpose_s{seed}")
    run_job(g, f"anatomy_sheet_stage3_qwenpose_s{seed}", OUT, timeout=900,
            meta={"route": "C_qwen_instantx_union_openpose", "model": "qwen_image_fp8_e4m3fn.safetensors",
                  "controlnet": "Qwen-Image-InstantX-ControlNet-Union.safetensors", "cn_strength": 0.75,
                  "cn_end": 0.55, "pose_image": POSE, "seed": seed, "positive_prompt": pos,
                  "negative_prompt": NEG, "stage": "stage3_sheet_lowres"})

for seed in (88201,):
    g = qwen_t2i_graph(pos, NEG, seed, filename_prefix=f"GenesisVF/anatomy_sheet_qwenB2_s{seed}")
    run_job(g, f"anatomy_sheet_stage3_qwenB2_s{seed}", OUT, timeout=900,
            meta={"route": "B2_qwen_prompt_only_refined", "model": "qwen_image_fp8_e4m3fn.safetensors",
                  "seed": seed, "positive_prompt": pos, "negative_prompt": NEG, "stage": "stage3_sheet_lowres"})
