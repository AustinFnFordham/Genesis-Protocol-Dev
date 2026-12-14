"""VF-04A R1g: rendering-continuity correction (bounded: <= 2 delivered candidates) on the H1/C1 control.
FLUX.2 Klein 4B edit with two reference latents: image 1 = R1 H1/C1 sheet (identity, band, markings),
image 2 = the approved Aero + Varon avatar artwork side by side (rendering style only).
Afterwards the band region is checked for eyes; the source band can be re-composited (--reband) if needed.
Usage: vf04a_r1g_render_continuity.py [--seeds 45001,45002] [--variant A|B]"""
import argparse, sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import run_job
from vf03_c3_fit_profile_klein import klein2_graph

VF = Path("E:/StarWars/visual-forge")
COMFY_IN = Path("E:/ComfyUI/input")
SRC = VF / "vf04a/r1-faces/banded-v2/vf04a_r1b2_H1_s42011_band2b_d35_s44001.png"
STYLE = [VF / "refs/aero/aero-avatar.webp", VF / "refs/varon/varon-avatar.webp"]
OUT = VF / "vf04a/r1g-render/candidates"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 1584, 1056
PROMPTS = {
    "A": ("Redraw image 1 in the exact illustration style of image 2: stylized modern comic-book realism, confident "
          "selective black ink contours, painterly brush texture, clearly defined facial planes, simple controlled "
          "shadow shapes, warm directional rim light, cinematic contrast, hair built from illustrated ink-and-paint "
          "strands, less airbrushing. Keep image 1's composition, three head views, pose, background and lighting "
          "direction. Keep the SAME young woman exactly: same face shape, cheekbones, jaw, full lips, feminine and "
          "attractive, same black markings on cheeks and neck, same long straight black hair, same bronze skin. "
          "Keep the same slim black obsidian band covering her eye region with its small brow sigil; her eyes are "
          "completely hidden by the band and no eyes, eyelashes or eyebrows show below it."),
    "B": ("Repaint image 1 using the rendering technique of image 2 only (not its people or colors): bold but "
          "selective ink outlines, flat painted color planes with crisp shadow edges, visible dry-brush texture, "
          "graphic highlights, comic-book kinetic realism. Change nothing else: same woman, same feminine facial "
          "structure, same lips, same markings, same hair, same bronze skin tone, same solid black eye band with no "
          "eyes visible, same three views on the same light background."),
    "C": ("Keep image 1 almost exactly and only adjust its rendering toward the painted artwork of image 2: add "
          "selective confident ink contours on the silhouette, jaw, nose and hair, firmer painted facial planes with "
          "crisper shadow shapes, visible painterly dry-brush texture on skin and hair, warm directional rim light, "
          "richer cinematic contrast, less airbrushed smoothness. Keep the realistic proportions and the same "
          "attractive feminine face: same full lips, cheekbones and jaw, same markings, same long straight black "
          "hair, same bronze skin, same earrings. Keep the slim polished obsidian band with its small brow sigil and "
          "fine metal inlay exactly; it fully covers the eye region and no eyes, lashes or lids show through it."),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="45001")
    ap.add_argument("--variant", default="A")
    a = ap.parse_args()
    st = [Image.open(p).convert("RGB").resize((768, 768), Image.LANCZOS) for p in STYLE]
    ref2 = Image.new("RGB", (1536, 768)); ref2.paste(st[0], (0, 0)); ref2.paste(st[1], (768, 0))
    ref2.save(COMFY_IN / "vf04a_r1g_style_aero_varon.png")
    Image.open(SRC).convert("RGB").save(COMFY_IN / "vf04a_r1g_src_H1C1.png")
    for s in [int(x) for x in a.seeds.split(",")]:
        job = f"vf04a_r1g_{a.variant}_s{s}"
        if list(OUT.glob(job + "_*.png")):
            print("exists", job); continue
        run_job(klein2_graph(PROMPTS[a.variant], "vf04a_r1g_src_H1C1.png", "vf04a_r1g_style_aero_varon.png", s,
                             W, H, 4, f"GenesisVF/{job}"), job, OUT, timeout=900,
                meta={"stage": "vf04a_R1g_render_continuity", "source": str(SRC), "style_refs": [str(p) for p in STYLE],
                      "seed": s, "variant": a.variant, "prompt": PROMPTS[a.variant],
                      "model": "flux-2-klein-4b.safetensors", "steps": 4, "size": [W, H]})


if __name__ == "__main__":
    main()
