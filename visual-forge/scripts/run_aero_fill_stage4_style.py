"""Aero stage 4: style-match pass over the promoted set A (aero_<view>_fill3_s3101_comp).
Same lower-body mask3, FLUX.1 Fill at partial denoise so the corrected forms stay but the surface
picks up the original's hatched inkwork, contour lines and muted skin. Composited over the untouched
source again so everything outside the mask is the original pixel data."""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "aero/candidates"
WF = VF / "aero/workflows"
COMFY_IN = Path("E:/ComfyUI/input")
BIG = (768, 1440)

STYLE = ("Painted comic illustration with crisp dark-brown ink contour lines and fine cross-hatched "
         "ink shading on the muscles, matching the hatched linework of the torso and arms, muted warm "
         "fair skin tone, the same lighting from the upper left, plain white background, no text.")
VIEW = {
    "front": "Front view of the legs of a lean athletic young man in dark charcoal boxer briefs, kneecaps forward, feet flat and pointing forward.",
    "profile": "Left side profile of the legs of a lean athletic young man in dark charcoal boxer briefs, rounded glutes, straight knee, calf, feet flat facing left.",
    "rear": "Back view of the legs of a lean athletic young man in dark charcoal boxer briefs, gluteal fold, hamstrings, calves, Achilles tendons, heels flat.",
}

for denoise in [float(a) for a in sys.argv[1:]] or [0.55]:
    for view in ("front", "profile", "rear"):
        a_set = OUT / f"aero_{view}_fill3_s3101_comp.png"
        src = VF / f"refs/aero/prepped/aero-{view}-ref-512x960.png"
        mask = Image.open(WF / f"aero_{view}_lowerbody_mask3_512x960.png").convert("L")
        in_name = f"vf_aero_{view}_setA_768x1440.png"
        m_name = f"vf_aero_{view}_mask3_768x1440.png"
        Image.open(a_set).convert("RGB").resize(BIG, Image.LANCZOS).save(COMFY_IN / in_name)
        mask.resize(BIG, Image.LANCZOS).convert("RGB").save(COMFY_IN / m_name)
        prompt = f"{VIEW[view]} {STYLE}"
        tag = f"d{int(denoise*100)}"
        job = f"aero_{view}_fill4style_{tag}_s3101"
        sc = run_job(flux_fill_graph(prompt, in_name, m_name, 3101, steps=28, guidance=30.0,
                                     denoise=denoise, filename_prefix=f"GenesisVF/{job}"),
                     job + "_raw", OUT, timeout=900,
                     meta={"character": "Aero", "view": view, "method": "FLUX.1 Fill style pass",
                           "model": "fluxFillFP8_v10.safetensors", "seed": 3101, "denoise": denoise,
                           "input": str(a_set), "source_image": str(src),
                           "mask": str(WF / f"aero_{view}_lowerbody_mask3_512x960.png"),
                           "prompt": prompt, "stage": "aero_stage4_style"})
        raw = Image.open(sc["saved_files"][0]).convert("RGB").resize((512, 960), Image.LANCZOS)
        Image.composite(raw, Image.open(src).convert("RGB"), mask).save(OUT / f"{job}_comp.png")
