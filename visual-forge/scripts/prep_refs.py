"""Composite hair layers onto body bases and resize to Flux2-friendly 512x960 canvases.
Outputs go to visual-forge/refs/<char>/prepped/ and are copied into the active
ComfyUI input directory so LoadImage nodes can address them by filename.
"""
from pathlib import Path
from PIL import Image

REFS = Path("E:/StarWars/visual-forge/refs")
COMFY_INPUT = Path("E:/ComfyUI/input")
SIZE = (512, 960)

JOBS = [
    ("aero", "aero-front-base.webp", "aero-front-hair.webp", "aero-front-ref"),
    ("aero", "aero-profile-base.webp", "aero-profile-hair.webp", "aero-profile-ref"),
    ("aero", "rear-base.webp", None, "aero-rear-ref"),
    ("varon", "varon-front-base.webp", "varon-front-hair.webp", "varon-front-ref"),
    ("varon", "varon-profile-base.webp", "varon-profile-hair.webp", "varon-profile-ref"),
]

def flatten(base_path, hair_path):
    body = Image.open(base_path).convert("RGBA")
    if hair_path is not None:
        hair = Image.open(hair_path).convert("RGBA")
        body.alpha_composite(hair)
    canvas = Image.new("RGBA", body.size, (255, 255, 255, 255))
    canvas.alpha_composite(body)
    return canvas.convert("RGB")

def main():
    for char, base, hair, out_name in JOBS:
        base_path = REFS / char / base
        hair_path = REFS / char / hair if hair else None
        out_dir = REFS / char / "prepped"
        out_dir.mkdir(parents=True, exist_ok=True)
        img = flatten(base_path, hair_path)
        img = img.resize(SIZE, Image.Resampling.LANCZOS)
        out_path = out_dir / f"{out_name}-512x960.png"
        img.save(out_path)
        COMFY_INPUT.mkdir(parents=True, exist_ok=True)
        img.save(COMFY_INPUT / out_path.name)
        print("wrote", out_path)

if __name__ == "__main__":
    main()
