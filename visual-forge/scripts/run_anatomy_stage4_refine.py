"""Stage 4: hi-res refine of the promoted sheet anatomy_sheet_stage3_qwenpose_s88201 toward the
Genesis painterly look, at low denoise so the approved anatomy is retained."""
import shutil
import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import qwen_refine_graph, run_job

OUT = "E:/StarWars/visual-forge/anatomy-reference/candidates"
SRC = "anatomy_sheet_stage3_qwenpose_s88201_00.png"
shutil.copy(f"{OUT}/{SRC}", f"E:/ComfyUI/input/{SRC}")
POSE = "genesis_pose_sheet_3view_1536x1024.png"

pos = ("A character anatomy turnaround reference sheet: the same lean athletic adult man in front view, "
       "left side profile facing left, and back view, wearing plain dark charcoal boxer briefs, standing "
       "relaxed with feet hip-width apart flat on one ground line. Semi-realistic painted concept art in a "
       "stylized modern comic realism style: painterly brushwork, rendered anatomical form, selective "
       "fine ink contour lines, warm key light from the upper left, cool blue fill, natural skin tones, "
       "relaxed natural hands with five fingers, calm neutral face looking straight ahead, plain flat "
       "slate-grey background with a thin ground line.")
neg = ("3d render, cgi, plastic skin, video game render, mannequin, nude, genitals, text, logo, extra "
       "figures, deformed hands, clenched fists, wide stance, bow legs, cropped feet")

for denoise in (0.38, 0.5):
    tag = f"d{int(denoise*100)}"
    g = qwen_refine_graph(pos, neg, SRC, POSE, seed=88401, width=2112, height=1408, denoise=denoise,
                          cn_strength=0.5, cn_end=0.5,
                          filename_prefix=f"GenesisVF/anatomy_sheet_stage4_{tag}")
    run_job(g, f"anatomy_sheet_stage4_refine_{tag}", OUT, timeout=1200,
            meta={"route": "C_refine_qwen_img2img", "source": SRC, "denoise": denoise, "seed": 88401,
                  "width": 2112, "height": 1408, "positive_prompt": pos, "negative_prompt": neg,
                  "stage": "stage4_hires_refine"})
