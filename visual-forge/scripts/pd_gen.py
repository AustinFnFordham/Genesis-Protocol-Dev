"""Genesis paper-doll generation on Qwen-Image 2.1 Turbo with native reference images (owner direction 2026-12-13).

TextEncodeQwenImage21 takes reference images (seen by the text encoder and spliced in as VAE latents), so one model gives
identity carry-over (from an owner-picked image) + pose/layout control (from the deterministic pd_poses mannequins) +
localized edits (eye fix). No LoRA, no downloads, no paid services. Side-by-side ComfyUI on :8189.
"""
import json, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import vfs02_benchmark as r1                 # noqa: E402  (sets gv.SERVER to :8189, MODELS, GpuSampler)
import vfs02q_qwen_followups as q            # noqa: E402
import genesis_vf as gv                      # noqa: E402
from genesis_vf import node                  # noqa: E402

COMFY_INPUT = Path("E:/ComfyUI-next/input/genesis_pd")
ROOT = Path("E:/StarWars/visual-forge/paperdoll")
STYLE = q.STYLES["S2"]
SIGMAS = "1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0"


def stage_input(path):
    """Copy a local reference into the side-by-side ComfyUI input folder (local only)."""
    COMFY_INPUT.mkdir(parents=True, exist_ok=True)
    path = Path(path)
    dst = COMFY_INPUT / path.name
    if not dst.exists():
        shutil.copy2(path, dst)
    return f"genesis_pd/{path.name}"


def ref_graph(prompt, refs, seed, w=None, h=None, resolution=1024, prefix="genesis_pd/out"):
    """refs: list of local image paths. If w/h are None, the encoder's latent (first ref size) is used (edit mode)."""
    f = r1.MODELS["qwen21turbo"]["files"]
    g = {
        "1": node("UNETLoader", unet_name=f["diffusion_model"], weight_dtype="default"),
        "2": node("CLIPLoader", clip_name=f["text_encoder"], type="qwen_image", device="default"),
        "3": node("VAELoader", vae_name=f["vae"]),
    }
    enc = dict(clip=["2", 0], prompt=prompt, negative_prompt="", resolution=resolution, vae=["3", 0])
    for i, r in enumerate(refs, 1):
        g[f"20{i}"] = node("LoadImage", image=stage_input(r))
        enc[f"images.image_{i}"] = [f"20{i}", 0]
    g["4"] = node("TextEncodeQwenImage21", **enc)
    if w and h:
        g["5"] = node("EmptyLatentImage", width=w, height=h, batch_size=1)
        lat = ["5", 0]
    else:
        lat = ["4", 2]
    g.update({
        "6": node("QwenImage21Cache", model=["1", 0], device="auto", dtype="default"),
        "7": node("CFGGuider", model=["6", 0], positive=["4", 0], negative=["4", 1], cfg=1.0),
        "8": node("KSamplerSelect", sampler_name="euler"),
        "9": node("ManualSigmas", sigmas=SIGMAS),
        "10": node("RandomNoise", noise_seed=seed),
        "11": node("SamplerCustomAdvanced", noise=["10", 0], guider=["7", 0], sampler=["8", 0], sigmas=["9", 0],
                   latent_image=lat),
        "12": node("VAEDecode", samples=["11", 0], vae=["3", 0]),
        "13": node("SaveImage", images=["12", 0], filename_prefix=prefix),
    })
    return g


def run(stage, name, prompt, refs, seed, w=None, h=None, extra=None, resolution=1024):
    out = ROOT / stage
    out.mkdir(parents=True, exist_ok=True)
    job = f"pd_{stage}_{name}_s{seed}"
    if (out / f"{job}_00.png").exists():
        print(f"[{job}] exists -- skip")
        return out / f"{job}_00.png"
    g = ref_graph(prompt, refs, seed, w, h, resolution)
    meta = {"milestone": "Genesis paper-doll system (owner direction 2026-12-13)", "stage": stage, "variant": name,
            "model_label": r1.MODELS["qwen21turbo"]["label"], "model_files": r1.MODELS["qwen21turbo"]["files"],
            "seed": seed, "width": w, "height": h, "executed_positive": prompt,
            "reference_images": [str(Path(r)) for r in refs],
            "method": "Qwen-Image 2.1 native reference conditioning (no LoRA)", **(extra or {})}
    with r1.GpuSampler() as gs:
        side = gv.run_job(g, job, out, meta, timeout=1800)
    side["gpu_peak_mib"] = max(gs.samples) if gs.samples else None
    (out / f"{job}.json").write_text(json.dumps(side, indent=2), encoding="utf-8")
    return out / f"{job}_00.png"
