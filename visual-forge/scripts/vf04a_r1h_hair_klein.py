"""VF-04A R1h: hairstyles that change the silhouette (H3b asymmetric shaved side, H4 high ponytail).
FLUX.1 Fill (r1b) stays anchored to the existing silhouette and failed both twice. Here FLUX.2 Klein 4B
instruction-edits the banded H1/C1 R1 image (band v2b already in place); then the SOURCE face (skin of
the face and ears, band, lips, markings below the hairline) is restored over the edit through a face mask, so identity and
band are pixel-identical to R1 and no eye can be introduced.
Usage: vf04a_r1h_hair_klein.py H3b,H4 [--seeds 46001]"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import run_job
from vf03_c3_fit_profile_klein import klein2_graph

VF = Path("E:/StarWars/visual-forge")
COMFY_IN = Path("E:/ComfyUI/input")
SRC = VF / "vf04a/r1-faces/banded-v2/vf04a_r1b2_H1_s42011_band2b_d35_s44001.png"
OUT = VF / "vf04a/r1-faces/hair-klein"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 1584, 1056
KEEP = ("Keep everything else identical: the same woman, same face, same full lips, same black markings, same "
        "bronze skin, same slim black obsidian band over her eyes, same three views, same painted style and light "
        "background. No eyes visible.")
PROMPTS = {
    "H3b": ("Change only her hairstyle to a bold asymmetric undercut: the left side of her head (on the right of the "
            "front view, and the whole visible side of the head in the middle profile) is shaved down to very short "
            "black stubble so the scalp clearly shows; all her long straight black hair is swept over to the other "
            "side and falls as a long heavy curtain past the jaw to the chest. " + KEEP),
    "H4": ("Change only her hairstyle to a sleek HIGH ponytail: hair pulled tightly up and tied high at the crown, "
           "bound with dark-metal rings, the long tail rising from the top-back of the head and falling down behind "
           "her to between the shoulder blades; in both profiles the tie point is high on the crown, well above the "
           "ears. " + KEEP),
    "H5": ("Change only her hairstyle to long dark black hair in loose, deep, flowing waves with a soft side part, "
           "voluminous and glossy, falling past the chest and over the shoulders with graceful movement; refined, "
           "sophisticated and slightly dramatic, not a fantasy princess. " + KEEP),
}
# face/band regions restored from SOURCE (front, left profile, right profile): face below the hairline
FACE = [
    [(178, 318), (400, 318), (420, 420), (395, 520), (345, 590), (290, 610), (235, 590), (185, 520), (160, 420)],
    [(570, 318), (790, 318), (800, 420), (770, 520), (700, 600), (640, 610), (600, 560), (575, 470)],
    [(1315, 318), (1535, 318), (1530, 470), (1505, 560), (1465, 610), (1405, 600), (1335, 520), (1305, 420)],
]


def face_mask(src):
    """v2: restore only SOURCE skin (Lab skin mask) and band pixels inside the face polygons; v1 restored the
    whole polygon and pasted background / band ends over hair that now falls in front of the face."""
    from vf04a_r1e_complexion import lab, skin_mask
    from vf04a_r1d_band_v2 import band_masks
    m = Image.new("L", src.size, 0); d = ImageDraw.Draw(m)
    for p in FACE:
        d.polygon(p, fill=255)
    poly = np.asarray(m) > 0
    skin = skin_mask(lab(src)) > 0.5
    band = np.zeros_like(poly)
    for _, mm, _ in band_masks(src):
        band |= mm
    keep = poly & (skin | band)
    return Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("variants")
    ap.add_argument("--seeds", default="46001")
    a = ap.parse_args()
    src = Image.open(SRC).convert("RGB"); src.save(COMFY_IN / "vf04a_r1h_src.png")
    fm = face_mask(src); fm.save(OUT / "r1h_face_restore_mask.png")
    for hv in a.variants.split(","):
        for s in [int(x) for x in a.seeds.split(",")]:
            job = f"vf04a_r1h_{hv}_s{s}"
            rawp = OUT / f"{job}_raw_00.png"
            if rawp.exists():   # re-composite only (v2 restore mask); never regenerate
                Image.composite(src, Image.open(rawp).convert("RGB").resize(src.size, Image.LANCZOS), fm).save(
                    OUT / f"{job}_comp_v2.png"); print("recomposited", job); continue
            sc = run_job(klein2_graph(PROMPTS[hv], "vf04a_r1h_src.png", "vf04a_r1h_src.png", s, W, H, 4,
                                      f"GenesisVF/{job}"), job + "_raw", OUT, timeout=900,
                         meta={"stage": "vf04a_R1h_hair_klein", "hair_variant": hv, "seed": s, "source": str(SRC),
                               "model": "flux-2-klein-4b.safetensors", "steps": 4, "prompt": PROMPTS[hv],
                               "face_restore_polygons": FACE})
            raw = Image.open(sc["saved_files"][0]).convert("RGB").resize(src.size, Image.LANCZOS)
            Image.composite(src, raw, fm).save(OUT / f"{job}_comp_v2.png")
            print(job)


if __name__ == "__main__":
    main()
