import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux2_edit_graph, run_job

STYLE = (
    "Maintain the Genesis Kinetic Realism painted comic style: selective inkwork line, painterly "
    "surface rendering, warm key light from upper-left, cool shadow fill, broad athletic military "
    "Chiss male physique, rich blue skin, dark blue-black hair, facial markings."
)

CORRECTION = (
    "redraw ONLY the shoulders, trapezius, upper arms, forearms, hands, knees, ankles and feet. "
    "Correct the shoulder-to-trapezius slope to a broad natural military build, natural arm "
    "proportions with properly constructed hands (five correctly proportioned fingers, natural "
    "palm-to-finger ratio, no fused or distorted digits), natural knee alignment on a hip-knee-ankle "
    "plumb line, correct ankle joint construction, and correctly oriented feet flat and grounded on "
    "the floor."
)

KEEP = (
    "Keep the head, face, facial markings, crimson eyes, hairstyle, neck, pelvis, hips, gluteal "
    "region, thighs, torso, abdomen, dark athletic briefs garment, exact stance, scale and plain "
    "white background completely unchanged."
)

JOBS = [
    {
        "view": "front",
        "reference": "varon-front-ref-512x960.png",
        "prompt": f"In the supplied exact locked orthographic front pose for adult Varon Narik, {CORRECTION} {KEEP} {STYLE}",
        "seed": 3301,
    },
    {
        "view": "profile",
        "reference": "varon-profile-ref-512x960.png",
        "prompt": f"In the supplied exact locked anatomical left profile pose for adult Varon Narik, {CORRECTION} {KEEP} {STYLE}",
        "seed": 3302,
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
        filename_prefix=f"GenesisVF/varon_{job['view']}_stage1",
    )
    run_job(
        graph,
        job_name=f"varon_{job['view']}_stage1",
        dest_dir="E:/StarWars/visual-forge/varon/candidates",
        meta={
            "character": "Varon",
            "view": job["view"],
            "reference_image": job["reference"],
            "seed": job["seed"],
            "model": "flux-2-klein-4b.safetensors",
            "prompt": job["prompt"],
            "stage": "stage1",
        },
        timeout=300,
    )
