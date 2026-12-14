"""VF-03 stage E: corrected Aero starter BOOTS candidate for lower body v02 (only where needed).
Inspection (stage D) found the approved trousers cover v02 legs, but the v02 feet protrude from the
approved boots (profile: toes ahead of the boot, heel strip behind the shaft; front/rear: ankle and
sole slivers). Fix: FLUX.1 Fill over ONLY the uncovered-foot pixels (+3 px) on the v02 + trousers +
boots composite, prompted with the same boot; the new pixels are unioned into the boot alpha. Every
existing boot pixel is kept exactly (alpha-composited back on top). Originals untouched."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import flux_fill_graph, run_job

VF = Path("E:/StarWars/visual-forge")
ST = VF / "refs/aero/starter"
OUT = VF / "vf03/aero-boots-v02fit/candidates"; OUT.mkdir(parents=True, exist_ok=True)
WF = VF / "vf03/aero-boots-v02fit/workflows"; WF.mkdir(parents=True, exist_ok=True)
COMFY_IN = Path("E:/ComfyUI/input")
W, H, BIG = 512, 960, (768, 1440)
FOOT_Y = 700           # boot shafts start ~y 700 in the 512x960 frame; hands end above this
SEEDS = [int(s) for s in sys.argv[1:]] or [33001, 33002]
PROMPT = ("Full-body painted character art, close detail of tall fitted dark brown-black leather Jedi "
          "boots with a folded cuff, worn smooth leather with subtle fine grain, stitched sole, the boot "
          "fully enclosing the foot and heel, no bare skin, no toes visible. Painted comic realism with fine "
          "ink contour lines and hatching, warm key light from the upper left, plain white background, no "
          "text.")


def layer(name):
    return Image.open(ST / name).convert("RGBA").resize((W, H), Image.LANCZOS)


log = {}
for v in ("front", "profile", "rear"):
    base = Image.open(VF / f"aero/selected/aero_{v}_lowerbody_v02.png").convert("RGB")
    tr, bo = layer(f"{v}-trousers.webp"), layer(f"{v}-boots.webp")
    dressed = Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), tr), bo).convert("RGB")
    cov = np.maximum(np.asarray(tr)[..., 3], np.asarray(bo)[..., 3]) / 255.0
    sil = np.asarray(base).min(axis=2) < 235
    expo = sil & (cov < 0.5); expo[:FOOT_Y] = False
    m = Image.fromarray((expo * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
    m = m.filter(ImageFilter.GaussianBlur(1.5))
    m.save(WF / f"aero_{v}_boots_fix_mask.png")
    dressed.save(WF / f"aero_{v}_v02_trousers_boots_in.png")
    log[v] = {"exposed_foot_px": int(expo.sum())}
    if expo.sum() < 20:
        continue
    in_name, m_name = f"vf03_boots_{v}_in.png", f"vf03_boots_{v}_mask.png"
    dressed.resize(BIG, Image.LANCZOS).save(COMFY_IN / in_name)
    m.resize(BIG, Image.LANCZOS).convert("RGB").save(COMFY_IN / m_name)
    bo_a = np.asarray(bo).astype(float)
    for seed in SEEDS:
        job = f"vf03_aero_{v}_boots_v02fit_s{seed}"
        if (OUT / f"{job}_boots_rgba_512x960.png").exists():
            continue
        sc = run_job(flux_fill_graph(PROMPT, in_name, m_name, seed, filename_prefix=f"GenesisVF/{job}"),
                     job + "_raw", OUT, timeout=900,
                     meta={"stage": "vf03_E_aero_boots_v02fit", "view": v, "seed": seed,
                           "model": "fluxFillFP8_v10.safetensors", "steps": 28, "guidance": 30.0,
                           "prompt": PROMPT, "base": f"aero/selected/aero_{v}_lowerbody_v02.png",
                           "approved_layers": [f"refs/aero/starter/{v}-trousers.webp",
                                               f"refs/aero/starter/{v}-boots.webp"],
                           "mask": str(WF / f"aero_{v}_boots_fix_mask.png")})
        raw = np.asarray(Image.open(sc["saved_files"][0]).convert("RGB").resize((W, H), Image.LANCZOS)).astype(float)
        ma = np.asarray(m).astype(float) / 255.0
        # new boot pixels: inside the mask and not background-white
        ink = np.clip((250 - raw.min(axis=2)) / 25.0, 0, 1)
        add_a = ma * ink
        a_old = bo_a[..., 3] / 255.0
        a_new = np.maximum(a_old, add_a)
        rgb = np.where(a_old[..., None] > 0.01,
                       (bo_a[..., :3] * a_old[..., None] + raw * (add_a * (1 - a_old))[..., None]) /
                       np.maximum(a_old + add_a * (1 - a_old), 1e-6)[..., None], raw)
        rgba = np.dstack([np.clip(rgb, 0, 255), a_new * 255]).astype(np.uint8)
        boots = Image.fromarray(rgba, "RGBA")
        # existing approved boot pixels kept exactly where they were opaque
        keep = a_old >= 0.999
        assert (np.asarray(boots)[keep] == np.asarray(bo)[keep]).all()
        boots.save(OUT / f"{job}_boots_rgba_512x960.png")
        boots.resize((480, 900), Image.LANCZOS).save(OUT / f"{job}_boots_rgba_480x900.png")
        Image.alpha_composite(Image.alpha_composite(base.convert("RGBA"), tr), boots).convert("RGB") \
            .save(OUT / f"{job}_dressed.png")
        sil_left = sil & (np.maximum(np.asarray(tr)[..., 3], np.asarray(boots)[..., 3]) < 128)
        sil_left[:FOOT_Y] = False
        log[v][f"s{seed}_remaining_exposed_px"] = int(sil_left.sum())
(WF / "boots_fix_log.json").write_text(json.dumps(log, indent=2))
print(json.dumps(log, indent=1))
