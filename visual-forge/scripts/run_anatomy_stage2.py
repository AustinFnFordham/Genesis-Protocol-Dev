"""Stage 2 neutral masculine anatomy reference: single-image three-view turnaround sheet
(front | anatomical-left profile facing screen-left | rear) so all views share one figure.
Route A: SDXL (juggernautXL) + OpenPoseXL2 with a hand-built skeleton sheet.
Route B: Qwen-Image text-to-image (layout by prompt).
Low resolution first; inspect before refining.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import sdxl_openpose_graph, qwen_t2i_graph, run_job
from openpose_sheet import sheet

OUT = "E:/StarWars/visual-forge/anatomy-reference/candidates"
WF = Path("E:/StarWars/visual-forge/anatomy-reference/workflows")
WF.mkdir(parents=True, exist_ok=True)
pose_path = WF / "pose_sheet_3view_1536x1024.png"
sheet(1536, 1024, str(pose_path))
shutil.copy(pose_path, "E:/ComfyUI/input/genesis_pose_sheet_3view_1536x1024.png")

SUBJECT = (
    "the same single adult man shown three times, identical body, identical proportions, short dark "
    "cropped hair, neutral calm expression, lean athletic heroic but believable male physique, about "
    "eight heads tall, natural sloped trapezius into broad shoulders, believable chest and back volume, "
    "correctly proportioned arms with relaxed natural hands at his sides, distinct skeletal pelvis with "
    "iliac crest above the exterior hip, natural rounded gluteal volume, athletic thighs, natural knee "
    "alignment with straight legs, defined calves, bare feet flat on the floor pointing forward, both "
    "feet firmly grounded on one shared floor line, wearing plain fitted dark charcoal boxer briefs, "
    "standing relaxed upright in a neutral anatomical A-pose stance, arms slightly away from the body"
)

STYLE = (
    "painterly digital illustration in a stylized modern comic realism style, selective clean "
    "inkwork, soft painted rendering, intentional anatomical shading, warm key light from upper left, "
    "cool fill, plain flat neutral grey-blue studio background"
)

NEG_SDXL = (
    "woman, female, feminine, breasts, long hair, nude, naked, genitals, nsfw, bow-legged, knock-knees, "
    "square pelvis, boxy hips, flat buttocks, deformed hands, extra fingers, fused fingers, floating "
    "feet, tiptoe, cropped feet, cropped head, different people, inconsistent body, bodybuilder, oily "
    "skin, extreme muscles, mannequin, plastic, 3d render, photo, text, watermark, logo, extra limbs, "
    "extra person, fourth figure, looking at camera in rear view"
)

# --- Route A: SDXL + OpenPose
pos_a = (f"character anatomy turnaround reference sheet, three views left to right: front view, "
         f"left side profile view facing left, back view. {SUBJECT}. {STYLE}")
for seed in (88101, 88102):
    graph = sdxl_openpose_graph(
        checkpoint="juggernautXL_ragnarokBy.safetensors", positive=pos_a, negative=NEG_SDXL,
        pose_image="genesis_pose_sheet_3view_1536x1024.png", seed=seed, width=1536, height=1024,
        steps=30, cfg=6.0, cn_strength=0.95, cn_end=0.8,
        filename_prefix=f"GenesisVF/anatomy_sheet_sdxlpose_s{seed}")
    run_job(graph, f"anatomy_sheet_stage2_sdxlpose_s{seed}", OUT,
            meta={"route": "A_sdxl_openposexl2", "checkpoint": "juggernautXL_ragnarokBy.safetensors",
                  "controlnet": "SDXL/OpenPoseXL2.safetensors", "pose_image": str(pose_path),
                  "seed": seed, "positive_prompt": pos_a, "negative_prompt": NEG_SDXL,
                  "stage": "stage2_sheet_lowres"}, timeout=600)

# --- Route B: Qwen-Image
pos_b = (f"A professional character anatomy turnaround reference sheet with exactly three full-body "
         f"figures side by side, evenly spaced, all the same size and standing on the same floor line. "
         f"Left figure: front view facing the viewer. Middle figure: strict side profile view, the man "
         f"faces to the left of the image. Right figure: back view, the man faces away from the viewer, "
         f"we see his back and the back of his head. {SUBJECT}. {STYLE}. Head to feet fully visible in "
         f"every figure, no text, no labels.")
neg_b = "nude, genitals, woman, text, labels, watermark, extra figures, cropped feet, deformed hands, bow legs"
for seed in (88201, 88202):
    graph = qwen_t2i_graph(pos_b, neg_b, seed, width=1584, height=1056, steps=24, cfg=2.5,
                           filename_prefix=f"GenesisVF/anatomy_sheet_qwen_s{seed}")
    run_job(graph, f"anatomy_sheet_stage2_qwen_s{seed}", OUT,
            meta={"route": "B_qwen_image", "model": "qwen_image_fp8_e4m3fn.safetensors",
                  "text_encoder": "qwen_2.5_vl_7b_fp8_scaled.safetensors", "seed": seed,
                  "positive_prompt": pos_b, "negative_prompt": neg_b, "steps": 24, "cfg": 2.5,
                  "stage": "stage2_sheet_lowres"}, timeout=900)
