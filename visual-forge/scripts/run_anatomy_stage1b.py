import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import sdxl_t2i_graph, run_job

CHECKPOINT = "juggernautXL_ragnarokBy.safetensors"

POSITIVE_BASE = (
    "photographic male fitness anatomy reference photo, one single adult man, masculine muscular "
    "build, short cropped hair, light olive-tan skin, lean athletic idealized male physique, "
    "naturalistic chiseled musculature, correct skeletal proportions, broad natural shoulder-to-"
    "trapezius slope, believable chest and back volume with visible serratus and lat insertion, "
    "anatomically correct pelvis with distinct iliac crest and natural male hip width, natural "
    "rounded gluteal volume, athletic thighs with correct quadriceps and hamstring separation, "
    "natural knee alignment on a hip-knee-ankle plumb line, defined calves, correctly oriented feet "
    "flat and grounded, man is wearing fitted solid dark grey athletic compression shorts fully "
    "covering his hips groin and glutes, opaque shorts fabric, standing fully upright straight "
    "military posture, spine vertical, not bending not crouching not leaning, arms relaxed hanging "
    "at sides slightly away from torso, plain neutral grey seamless studio background, soft even "
    "studio lighting, sharp focus, full body head-to-feet in frame, {view}"
)

NEGATIVE = (
    "woman, female, feminine, breasts, nipples, ponytail, long hair, feminine hips, nude, nudity, "
    "naked, bare groin, visible genitals, nsfw, explicit, underwear removed, no clothing, "
    "bow-legged, bowed legs, knock-knees, square pelvis, boxy hips, flat buttocks, flattened glutes, "
    "no gluteal volume, deformed hands, extra fingers, fused fingers, missing fingers, mutated hands, "
    "narrow shoulders, overly wide joints, mismatched wrist to forearm thickness, floating feet, "
    "feet not touching ground, inconsistent proportions, asymmetric body, disproportionate limbs, "
    "long torso short legs, bending over, crouching, hunched, leaning forward, sitting, cartoon, "
    "anime, 3d render, plastic skin, mannequin, blurry, lowres, watermark, text, logo, extra limbs, "
    "multiple people, cropped feet, cropped head"
)

VIEWS = {
    "front": "front orthographic view, facing camera directly",
    "profile": "anatomical left profile view, facing screen-left, side view, standing straight",
    "rear": "rear orthographic view, back facing camera, standing straight upright",
}

SEED = 715920
WIDTH, HEIGHT = 640, 960
STEPS = 24

for view_key, view_desc in VIEWS.items():
    positive = POSITIVE_BASE.format(view=view_desc)
    graph = sdxl_t2i_graph(
        checkpoint=CHECKPOINT,
        positive=positive,
        negative=NEGATIVE,
        seed=SEED,
        width=WIDTH,
        height=HEIGHT,
        steps=STEPS,
        cfg=6.5,
        sampler_name="dpmpp_2m",
        scheduler="karras",
        filename_prefix=f"GenesisVF/anatomy_{view_key}_stage1b",
    )
    run_job(
        graph,
        job_name=f"anatomy_{view_key}_stage1b",
        dest_dir="E:/StarWars/visual-forge/anatomy-reference/candidates",
        meta={
            "checkpoint": CHECKPOINT,
            "seed": SEED,
            "width": WIDTH,
            "height": HEIGHT,
            "steps": STEPS,
            "view": view_key,
            "positive_prompt": positive,
            "negative_prompt": NEGATIVE,
            "stage": "stage1b_lowres_corrected",
        },
        timeout=300,
    )
