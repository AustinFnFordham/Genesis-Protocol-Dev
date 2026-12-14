"""VF-04A R1b: Rassira Gate-A candidates from ONE base face (A s41021), so identity is constant.
FLUX.1 Fill regenerates (a) the sensory-band polygons over the eye region in every view (the original eye
pixels are fully replaced, so no eye can survive inside the band) and (b) the hair region for each hairstyle
variant. Complexion variants are made afterwards by a deterministic skin-tone shift (vf04a_r1c).
Panels in the base: left = front, middle = left profile (faces screen-left), right = right profile."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
BASE = VF / "vf04a/r1-faces/candidates/vf04a_r1_face_A_s41021_00.png"
OUT = VF / "vf04a/r1-faces/band-hair"; OUT.mkdir(parents=True, exist_ok=True)
WF = VF / "vf04a/r1-faces/workflows"; WF.mkdir(parents=True, exist_ok=True)
COMFY_IN = Path("E:/ComfyUI/input")
BAND = [  # eye-region band polygons (base pixel coords)
    [(138, 328), (215, 322), (290, 326), (365, 322), (442, 328), (444, 410), (330, 404), (290, 392), (250, 404), (136, 410)],
    [(586, 330), (700, 322), (835, 318), (842, 402), (700, 410), (592, 414)],
    [(1255, 318), (1390, 322), (1505, 330), (1500, 414), (1390, 410), (1250, 402)],
]
DRAPE = [
    [(110, 380), (178, 380), (178, 1056), (50, 1056)], [(402, 380), (470, 380), (530, 1056), (402, 1056)],
    [(800, 380), (1005, 300), (1015, 1056), (780, 1056)],
    [(1085, 300), (1290, 380), (1305, 1056), (1075, 1056)],
]
HAIR = {
    "H1": "extremely straight glossy jet-black hair with a clean center part, worn loose and falling straight "
          "down past the chest and over the back, sleek and heavy, individual strands crisply painted",
    "H2": "sleek jet-black hair pulled tightly back into a long high ponytail bound with three dark-metal rings, "
          "the ponytail falling straight down the back, a few straight strands framing the face",
    "H3": "asymmetric jet-black hair: the left side closely shaved to fine stubble with the black witch markings "
          "continuing over it, the right side long, straight and glossy, falling past the jaw to the chest",
    # 2026-12-13 hairstyle catalog round (H3 above failed: it came out as a low tail; kept as-is, named H3_orig)
    "H3b": "dramatically asymmetric undercut: the whole LEFT side of her head (screen-right in the front view, the "
           "side seen in the left-facing profile) is buzzed to very short black stubble showing the scalp, with the "
           "black witch markings visible on the shaved side; all remaining hair is swept over to her RIGHT side as a "
           "heavy long straight jet-black curtain falling past the jaw to the chest",
    "H4": "jet-black hair pulled up tightly into a HIGH ponytail tied at the crown on top of the back of the head, "
          "bound with dark-metal rings, the long sleek tail arcing up and falling down behind to between the shoulder "
          "blades, sleek tight sides, athletic and sophisticated",
    "H5": "long dark black hair in loose flowing deep waves with a soft side part, falling past the chest and over "
          "the shoulders with volume and movement, refined and slightly dramatic, glossy painted wave shapes",
}
EXTRA = {  # extra mask area per hairstyle (where the new silhouette needs room)
    "H4": [[(170, 110), (410, 110), (400, 230), (180, 230)],                        # crown seen over the head
           [(760, 150), (1020, 150), (1030, 760), (800, 760)],                      # left profile: back of head
           [(1070, 150), (1340, 150), (1300, 760), (1060, 760)]],                   # right profile
    "H5": [[(40, 300), (200, 300), (190, 1000), (20, 1000)], [(380, 300), (545, 300), (565, 1000), (390, 1000)],
           [(780, 300), (1040, 260), (1050, 1000), (770, 1000)], [(1050, 260), (1310, 300), (1320, 1000), (1040, 1000)]],
}
BAND_TXT = ("Her eye region is covered by a slim solid sensory band of polished obsidian-black composite that "
            "follows the brow and temples and wraps around the head, fully opaque with no openings; fine engraved "
            "angular ritual geometry, delicate dark-metal filigree edges, one thin restrained hunter-green light "
            "line along the lower edge. No eyes anywhere.")
STYLE = ("Semi-realistic painted illustration of the same young adult woman shown three times, painterly "
         "brushwork, soft rendered skin, selective fine ink contour lines, warm key light from the upper left, "
         "plain light warm-grey background, no text.")


def masks(img, hv=None):
    a = np.asarray(img).astype(int)
    dark = a.max(axis=2) < 70
    lab, n = ndi.label(dark)
    hair = np.zeros_like(dark)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) > 5000 and ys.min() < 250:
            hair |= lab == i
    hair = ndi.binary_dilation(hair, iterations=14)
    m = Image.fromarray((hair * 255).astype(np.uint8)); d = ImageDraw.Draw(m)
    for p in DRAPE + EXTRA.get(hv, []):
        d.polygon(p, fill=255)
    band = Image.new("L", img.size, 0); db = ImageDraw.Draw(band)
    for p in BAND:
        db.polygon(p, fill=255)
    band_np = np.asarray(band) > 0
    hm = np.asarray(m) > 0
    hm[band_np] = False          # band handled by its own pass (vf04a_r1c_band.py)
    full = hm
    fm = Image.fromarray((full * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    return fm, band


def main():
    img = Image.open(BASE).convert("RGB")
    img.save(COMFY_IN / "vf04a_r1b_base.png")
    seeds = [int(s) for s in (sys.argv[2].split(",") if len(sys.argv) > 2 else ["42001"])]
    variants = sys.argv[1].split(",") if len(sys.argv) > 1 else list(HAIR)
    for hv in variants:
        fm, band = masks(img, hv)
        sfx = "" if hv not in EXTRA else f"_{hv}"
        fm.save(WF / f"r1b_hair_band_mask{sfx}.png"); band.save(WF / "r1b_band_mask.png")
        Image.composite(Image.blend(img, Image.new("RGB", img.size, (255, 0, 0)), 0.45), img, fm).save(
            WF / f"r1b_mask_overlay{sfx}.png")
        fm.convert("RGB").save(COMFY_IN / f"vf04a_r1b_mask{sfx}.png")
        prompt = (f"{STYLE} Rassira, Miraluka woman, warm bronze-tan skin, bold black claw-stripe witch markings on "
                  f"the cheeks and neck, composed faint one-sided smirk. Hair: {HAIR[hv]}. No jewelry, no circlet, no headband, no "
                  "hair ornaments except where stated.")
        for s in seeds:
            job = f"vf04a_r1b2_{hv}_s{s}"
            if (OUT / f"{job}_comp.png").exists():
                print("exists", job); continue
            sc = run_job(flux_fill_graph(prompt, "vf04a_r1b_base.png", f"vf04a_r1b_mask{sfx}.png", s,
                                         filename_prefix=f"GenesisVF/{job}"), job + "_raw", OUT, timeout=900,
                         meta={"stage": "vf04a_R1b_band_hair", "hair_variant": hv, "seed": s, "base": str(BASE),
                               "model": "fluxFillFP8_v10.safetensors", "steps": 28, "guidance": 30.0,
                               "prompt": prompt, "mask": str(WF / f"r1b_hair_band_mask{sfx}.png"),
                               "band_polygons": BAND})
            raw = Image.open(sc["saved_files"][0]).convert("RGB").resize(img.size, Image.LANCZOS)
            Image.composite(raw, img, fm).save(OUT / f"{job}_comp.png")


if __name__ == "__main__":
    main()
