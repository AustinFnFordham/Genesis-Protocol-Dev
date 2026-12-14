import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux2_edit_graph, run_job

STYLE = (
    "Maintain the Genesis Kinetic Realism painted comic style: selective inkwork line, painterly "
    "surface rendering, warm key light from upper-left, cool shadow fill, lean athletic idealized but "
    "believable Echani male physique, silver hair, fair complexion."
)

CORRECTION = (
    "redraw ONLY the lower body below the waistline: pelvis, hips, gluteal region, thighs, knees, "
    "lower legs and feet. Correct the anatomy to a natural skeletal pelvis width with a distinct iliac "
    "crest (not square or boxy), natural rounded gluteal volume visible through the fitted dark briefs, "
    "athletic thigh musculature with clear quadriceps and hamstring separation, natural knee alignment "
    "on a hip-knee-ankle plumb line (no bow-legged or knock-kneed stance), defined calves, and "
    "correctly oriented feet flat and grounded on the floor."
)

KEEP_FRONT = (
    "Keep the head, face, hairstyle, neck, shoulders, arms, hands, torso, abdomen, dark athletic "
    "briefs garment, exact stance, scale and plain white background completely unchanged."
)
KEEP_PROFILE = KEEP_FRONT
KEEP_REAR = (
    "Keep the head, hair silhouette, neck, shoulders, arms, hands, back, dark athletic briefs garment, "
    "exact stance, scale and plain white background completely unchanged."
)

JOBS = [
    {
        "view": "front",
        "reference": "aero-front-ref-512x960.png",
        "prompt": f"In the supplied exact locked orthographic front pose for adult Aero, {CORRECTION} {KEEP_FRONT} {STYLE}",
        "seed": 2201,
    },
    {
        "view": "profile",
        "reference": "aero-profile-ref-512x960.png",
        "prompt": f"In the supplied exact locked anatomical left profile pose for adult Aero, {CORRECTION} {KEEP_PROFILE} {STYLE}",
        "seed": 2202,
    },
    {
        "view": "rear",
        "reference": "aero-rear-ref-512x960.png",
        "prompt": f"In the supplied exact locked rear orthographic pose for adult Aero, {CORRECTION} {KEEP_REAR} {STYLE}",
        "seed": 2203,
    },
]

for job in JOBS:
    graph = flux2_edit_graph(
        prompt=job["prompt"],
        reference_image=job["reference"],
        seed=job["seed"],
        width=512,
        height=960,
        steps=4,
        filename_prefix=f"GenesisVF/aero_{job['view']}_stage1",
    )
    run_job(
        graph,
        job_name=f"aero_{job['view']}_stage1",
        dest_dir="E:/StarWars/visual-forge/aero/candidates",
        meta={
            "character": "Aero",
            "view": job["view"],
            "reference_image": job["reference"],
            "seed": job["seed"],
            "model": "flux-2-klein-4b.safetensors",
            "prompt": job["prompt"],
            "stage": "stage1",
        },
        timeout=300,
    )
