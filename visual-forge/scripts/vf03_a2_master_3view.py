"""VF-03 stage A2: independent garment DESIGN MASTER, three views (front | anatomical-left side |
back) as an invisible ghost mannequin. Same garment spec as the archived session's
vf03_a_master.py (kept for continuity); continues its seed series. Qwen-Image fp8, prompt only.
Outputs: vf03/garment-master/candidates/ + sidecars."""
import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import qwen_t2i_graph, run_job

OUT = "E:/StarWars/visual-forge/vf03/garment-master/candidates"
GARMENT = (
    "a fitted masculine science-fiction short-sleeve shirt. Body in warm ash-grey matte technical knit "
    "with a fine micro-rib texture. Dark graphite shoulder yoke panel across both shoulders, front and "
    "back, its seam outlined by thin brushed-bronze piping. Dark graphite tapered side panels running from "
    "the underarm to the hem, edged with the same bronze piping, creating a V taper from chest to waist. "
    "Low graphite ribbed mock-neck collar. Set-in short sleeves ending at the upper bicep with a graphite "
    "cuff band. Straight hem at hip level. Clean topstitched seams, tailored athletic cut, no logo, no text, "
    "no emblem.")
PROMPT = (
    "Premium illustrated roleplaying-game equipment design sheet of " + GARMENT +
    " The same shirt shown three times side by side as an invisible ghost mannequin, evenly spaced, same "
    "scale, same height: left, front view, straight-on and symmetrical; middle, strict side view of the "
    "shirt facing the left edge of the image, showing the sleeve, the side panel and the chest and back "
    "depth; right, back view, straight-on, showing the back yoke and the back side panels. The garment is "
    "filled out with an athletic male torso volume, broad shoulders and a tapered waist, but no body is "
    "visible: the neck opening, sleeve openings and hem are hollow. Painterly comic realism with selective "
    "fine ink contour lines, warm key light from the upper left, controlled soft highlights on the fabric, "
    "subtle fabric tension around the chest and shoulder blades, plain light warm-grey studio background, "
    "nothing else in frame.")
NEG = ("person, skin, face, head, hands, arms, neck, mannequin stand, hanger, text, letters, words, logo, "
       "watermark, signature, label, price tag, folded, wrinkled mess, extra shirts, four shirts, two shirts, "
       "cropped, photo")
seeds = [int(s) for s in sys.argv[1:]] or [31002, 31003, 31004]
for s in seeds:
    run_job(qwen_t2i_graph(PROMPT, NEG, s, width=1584, height=1056, steps=28, cfg=3.0,
                           filename_prefix=f"GenesisVF/vf03_master3v_s{s}"),
            f"vf03_master3v_qwen_s{s}", OUT, timeout=1200,
            meta={"stage": "vf03_A2_design_master_3view", "model": "qwen_image_fp8_e4m3fn.safetensors",
                  "text_encoder": "qwen_2.5_vl_7b_fp8_scaled", "seed": s, "steps": 28, "cfg": 3.0,
                  "prompt": PROMPT, "negative": NEG, "garment_spec": GARMENT,
                  "garment_spec_origin": "archived VF-03 session script vf03_a_master.py (kept verbatim)"})
