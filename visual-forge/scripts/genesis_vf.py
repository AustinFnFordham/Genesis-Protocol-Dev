"""Genesis VF-02 generation helpers: submit ComfyUI API graphs, poll, and save
images + full reproducibility sidecars (prompt, seed, model, workflow JSON).
"""
import json
import time
import urllib.request
from pathlib import Path

SERVER = "http://127.0.0.1:8188"
COMFY_OUTPUT = Path("E:/ComfyUI/output")


def node(kind, **inputs):
    return {"class_type": kind, "inputs": inputs}


def flux2_edit_graph(prompt, reference_image, seed, width=512, height=960,
                      steps=4, filename_prefix="GenesisVF/edit"):
    """FLUX.2 [Klein] 4B distilled, ReferenceLatent image-edit pattern
    (same graph shape proven in genesis-comfyui/equipment-forge)."""
    return {
        "1": node("LoadImage", image=reference_image),
        "4": node("VAELoader", vae_name="flux2-vae.safetensors"),
        "5": node("CLIPLoader", clip_name="qwen_3_4b.safetensors", type="flux2", device="default"),
        "6": node("UNETLoader", unet_name="flux-2-klein-4b.safetensors", weight_dtype="default"),
        "7": node("VAEEncode", pixels=["1", 0], vae=["4", 0]),
        "8": node("CLIPTextEncode", text=prompt, clip=["5", 0]),
        "9": node("ReferenceLatent", conditioning=["8", 0], latent=["7", 0]),
        "10": node("BasicGuider", model=["6", 0], conditioning=["9", 0]),
        "11": node("EmptyFlux2LatentImage", width=width, height=height, batch_size=1),
        "12": node("Flux2Scheduler", steps=steps, width=width, height=height),
        "13": node("KSamplerSelect", sampler_name="euler"),
        "14": node("RandomNoise", noise_seed=seed),
        "15": node("SamplerCustomAdvanced", noise=["14", 0], guider=["10", 0], sampler=["13", 0],
                   sigmas=["12", 0], latent_image=["11", 0]),
        "16": node("VAEDecode", samples=["15", 0], vae=["4", 0]),
        "17": node("SaveImage", images=["16", 0], filename_prefix=filename_prefix),
    }


def sdxl_t2i_graph(checkpoint, positive, negative, seed, width=768, height=1152,
                    steps=28, cfg=6.0, sampler_name="dpmpp_2m", scheduler="karras",
                    filename_prefix="GenesisVF/anatomy"):
    """Plain SDXL text-to-image for the neutral anatomical reference."""
    return {
        "1": node("CheckpointLoaderSimple", ckpt_name=checkpoint),
        "2": node("CLIPTextEncode", text=positive, clip=["1", 1]),
        "3": node("CLIPTextEncode", text=negative, clip=["1", 1]),
        "4": node("EmptyLatentImage", width=width, height=height, batch_size=1),
        "5": node("KSampler", model=["1", 0], positive=["2", 0], negative=["3", 0],
                  latent_image=["4", 0], seed=seed, steps=steps, cfg=cfg,
                  sampler_name=sampler_name, scheduler=scheduler, denoise=1.0),
        "6": node("VAEDecode", samples=["5", 0], vae=["1", 2]),
        "7": node("SaveImage", images=["6", 0], filename_prefix=filename_prefix),
    }


def sdxl_openpose_graph(checkpoint, positive, negative, pose_image, seed, width=1536, height=1024,
                        steps=30, cfg=6.0, cn_name="SDXL\\OpenPoseXL2.safetensors",
                        cn_strength=0.9, cn_end=0.85, sampler_name="dpmpp_2m",
                        scheduler="karras", filename_prefix="GenesisVF/anatomy_sheet"):
    """SDXL text-to-image constrained by an OpenPose control image."""
    return {
        "1": node("CheckpointLoaderSimple", ckpt_name=checkpoint),
        "2": node("CLIPTextEncode", text=positive, clip=["1", 1]),
        "3": node("CLIPTextEncode", text=negative, clip=["1", 1]),
        "4": node("EmptyLatentImage", width=width, height=height, batch_size=1),
        "8": node("ControlNetLoader", control_net_name=cn_name),
        "9": node("LoadImage", image=pose_image),
        "10": node("ControlNetApplyAdvanced", positive=["2", 0], negative=["3", 0],
                   control_net=["8", 0], image=["9", 0], strength=cn_strength,
                   start_percent=0.0, end_percent=cn_end),
        "5": node("KSampler", model=["1", 0], positive=["10", 0], negative=["10", 1],
                  latent_image=["4", 0], seed=seed, steps=steps, cfg=cfg,
                  sampler_name=sampler_name, scheduler=scheduler, denoise=1.0),
        "6": node("VAEDecode", samples=["5", 0], vae=["1", 2]),
        "7": node("SaveImage", images=["6", 0], filename_prefix=filename_prefix),
    }


def qwen_t2i_graph(positive, negative, seed, width=1584, height=1056, steps=24, cfg=2.5,
                   shift=3.1, filename_prefix="GenesisVF/qwen"):
    """Qwen-Image (fp8) text-to-image, ComfyUI core nodes."""
    return {
        "1": node("UNETLoader", unet_name="qwen_image_fp8_e4m3fn.safetensors", weight_dtype="default"),
        "2": node("CLIPLoader", clip_name="qwen_2.5_vl_7b_fp8_scaled.safetensors", type="qwen_image",
                  device="default"),
        "3": node("VAELoader", vae_name="qwen_image_vae.safetensors"),
        "4": node("ModelSamplingAuraFlow", model=["1", 0], shift=shift),
        "5": node("CLIPTextEncode", text=positive, clip=["2", 0]),
        "6": node("CLIPTextEncode", text=negative, clip=["2", 0]),
        "7": node("EmptySD3LatentImage", width=width, height=height, batch_size=1),
        "8": node("KSampler", model=["4", 0], positive=["5", 0], negative=["6", 0],
                  latent_image=["7", 0], seed=seed, steps=steps, cfg=cfg,
                  sampler_name="euler", scheduler="simple", denoise=1.0),
        "9": node("VAEDecode", samples=["8", 0], vae=["3", 0]),
        "10": node("SaveImage", images=["9", 0], filename_prefix=filename_prefix),
    }


def qwen_pose_graph(positive, negative, pose_image, seed, width=1584, height=1056, steps=24,
                    cfg=2.5, shift=3.1, cn_strength=0.8, cn_end=0.6,
                    filename_prefix="GenesisVF/qwen_pose"):
    """Qwen-Image + InstantX ControlNet Union (openpose) on a pose control image."""
    g = qwen_t2i_graph(positive, negative, seed, width, height, steps, cfg, shift, filename_prefix)
    g["20"] = node("ControlNetLoader", control_net_name="Qwen-Image-InstantX-ControlNet-Union.safetensors")
    g["21"] = node("LoadImage", image=pose_image)
    g["22"] = node("ImageScale", image=["21", 0], upscale_method="lanczos", width=width,
                   height=height, crop="disabled")
    g["23"] = node("ControlNetApplyAdvanced", positive=["5", 0], negative=["6", 0],
                   control_net=["20", 0], image=["22", 0], strength=cn_strength,
                   start_percent=0.0, end_percent=cn_end, vae=["3", 0])
    g["8"]["inputs"]["positive"] = ["23", 0]
    g["8"]["inputs"]["negative"] = ["23", 1]
    return g


def qwen_refine_graph(positive, negative, src_image, pose_image, seed, width, height, denoise,
                      steps=28, cfg=2.5, shift=3.1, cn_strength=0.5, cn_end=0.5,
                      filename_prefix="GenesisVF/qwen_refine"):
    """Hi-res img2img refinement of an approved Qwen candidate (+ optional pose control)."""
    g = qwen_pose_graph(positive, negative, pose_image, seed, width, height, steps, cfg, shift,
                        cn_strength, cn_end, filename_prefix)
    g["30"] = node("LoadImage", image=src_image)
    g["31"] = node("ImageScale", image=["30", 0], upscale_method="lanczos", width=width,
                   height=height, crop="disabled")
    g["32"] = node("VAEEncode", pixels=["31", 0], vae=["3", 0])
    g["8"]["inputs"]["latent_image"] = ["32", 0]
    g["8"]["inputs"]["denoise"] = denoise
    del g["7"]
    return g


def flux_fill_graph(positive, image, mask_image, seed, steps=28, guidance=30.0, denoise=1.0,
                    filename_prefix="GenesisVF/fill"):
    """FLUX.1 Fill (fp8) masked inpainting. mask_image: white = regenerate."""
    return {
        "1": node("UNETLoader", unet_name="fluxFillFP8_v10.safetensors", weight_dtype="default"),
        "2": node("DualCLIPLoader", clip_name1="clip_l.safetensors",
                  clip_name2="t5xxl_fp8_e4m3fn_scaled.safetensors", type="flux", device="default"),
        "3": node("VAELoader", vae_name="ae.safetensors"),
        "4": node("LoadImage", image=image),
        "5": node("LoadImage", image=mask_image),
        "6": node("ImageToMask", image=["5", 0], channel="red"),
        "7": node("CLIPTextEncode", text=positive, clip=["2", 0]),
        "8": node("CLIPTextEncode", text="", clip=["2", 0]),
        "9": node("FluxGuidance", conditioning=["7", 0], guidance=guidance),
        "10": node("InpaintModelConditioning", positive=["9", 0], negative=["8", 0], vae=["3", 0],
                   pixels=["4", 0], mask=["6", 0], noise_mask=True),
        "11": node("DifferentialDiffusion", model=["1", 0]),
        "12": node("KSampler", model=["11", 0], positive=["10", 0], negative=["10", 1],
                   latent_image=["10", 2], seed=seed, steps=steps, cfg=1.0, sampler_name="euler",
                   scheduler="normal", denoise=denoise),
        "13": node("VAEDecode", samples=["12", 0], vae=["3", 0]),
        "14": node("SaveImage", images=["13", 0], filename_prefix=filename_prefix),
    }


def submit(graph):
    body = json.dumps({"prompt": graph}).encode()
    req = urllib.request.Request(f"{SERVER}/prompt", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)["prompt_id"]


def wait_for(prompt_id, timeout=600, poll=2):
    start = time.time()
    while time.time() - start < timeout:
        with urllib.request.urlopen(f"{SERVER}/history/{prompt_id}", timeout=15) as resp:
            hist = json.load(resp)
        if prompt_id in hist:
            return hist[prompt_id]
        time.sleep(poll)
    raise TimeoutError(f"prompt {prompt_id} did not finish in {timeout}s")


def collect_outputs(history_entry):
    files = []
    for node_id, out in history_entry.get("outputs", {}).items():
        for img in out.get("images", []):
            files.append(img)  # {filename, subfolder, type}
    return files


def fetch_image(img_ref, dest_path):
    params = urllib.parse.urlencode({
        "filename": img_ref["filename"],
        "subfolder": img_ref.get("subfolder", ""),
        "type": img_ref.get("type", "output"),
    })
    with urllib.request.urlopen(f"{SERVER}/view?{params}", timeout=30) as resp:
        dest_path.write_bytes(resp.read())


import urllib.parse  # noqa: E402 (kept near usage for clarity)


def run_job(graph, job_name, dest_dir, meta, timeout=600):
    """Submit, wait, download outputs, write a reproducibility sidecar."""
    dest_dir = Path(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    prompt_id = submit(graph)
    hist = wait_for(prompt_id, timeout=timeout)
    elapsed = time.time() - t0
    status = hist.get("status", {})
    images = collect_outputs(hist)
    saved = []
    for i, img in enumerate(images):
        out_path = dest_dir / f"{job_name}_{i:02d}.png"
        fetch_image(img, out_path)
        saved.append(str(out_path))
    sidecar = {
        "job_name": job_name,
        "prompt_id": prompt_id,
        "elapsed_seconds": round(elapsed, 2),
        "status": status.get("status_str"),
        "saved_files": saved,
        "workflow_graph": graph,
        **meta,
    }
    (dest_dir / f"{job_name}.json").write_text(json.dumps(sidecar, indent=2), encoding="utf-8")
    print(f"[{job_name}] {elapsed:.1f}s -> {saved}")
    return sidecar

