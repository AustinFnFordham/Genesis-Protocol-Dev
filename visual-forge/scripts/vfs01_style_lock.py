"""VF-STYLE-01 Genesis Kinetic Realism rendering lock: bounded method comparison.
Style authority = approved Aero + Varon avatars ONLY (refs/aero/aero-avatar.webp, refs/varon/varon-avatar.webp).
Third-party Main_POC_REFS images are never used as conditioning.
Methods (all local, core ComfyUI nodes, already installed):
  uso   : FLUX.1-dev + USO DiT LoRA + USO projector (USOStyleReference) fed by SigLIP vision of each style ref
  redux : FLUX.1-dev + FLUX Redux (StyleModelApply, attn_bias strength) per style ref
  klein : FLUX.2 Klein 4B with both style refs as ReferenceLatents
Experiments: A = noncanonical adult man portrait, B = noncanonical adult woman portrait (simple, no accessories).
Composition matched to the avatars (square, head-and-shoulders, three-quarter view, dark navy painted background).
Every job writes a sidecar with model, workflow, inputs, prompt, seed, sampler, resolution, strengths, time.
Usage: vfs01_style_lock.py EXP METHOD [--seeds 50001,50002] [--strength 1.0] [--tag x]"""
import argparse, sys, time
from pathlib import Path
from PIL import Image

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import node, run_job

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "style-lock/vfs01/candidates"; OUT.mkdir(parents=True, exist_ok=True)
COMFY_IN = Path("E:/ComfyUI/input")
REFS = [VF / "refs/aero/aero-avatar.webp", VF / "refs/varon/varon-avatar.webp"]
SIZE = 1024
SUBJECT = {
    "A": ("Head-and-shoulders portrait of an adult man in his early thirties with short dark-auburn hair, a trimmed "
          "beard shadow, strong straight nose, in three-quarter view looking past the viewer, wearing a dark grey "
          "high-collared field tunic. Dark navy blue painted background, warm key light from the left, cool fill "
          "from the right."),
    "B": ("Head-and-shoulders portrait of an adult woman in her late twenties with dark brown hair pulled back in a "
          "simple low bun, elegant mature features, full lips, in three-quarter view looking past the viewer, "
          "wearing a dark grey high-collared field tunic. No jewelry. Dark navy blue painted background, warm key "
          "light from the left, cool fill from the right."),
    # B2: one variable changed vs B (subject description only): age/feminine structure made explicit because B
    # inherited the masculine references' facial hardening (read 40s-50s, creased, ruddy).
    "B2": ("Head-and-shoulders portrait of a beautiful young adult woman about twenty-five years old with dark brown "
           "hair pulled back in a simple low bun, soft feminine facial structure, smooth youthful skin with no "
           "wrinkles, gently defined cheekbones, delicate jaw, full lips, calm confident expression, in three-quarter "
           "view looking past the viewer, wearing a dark grey high-collared field tunic. No jewelry. Dark navy blue "
           "painted background, warm key light from the left, cool fill from the right."),
}
STYLE_SUFFIX = " Painted illustration."      # deliberately minimal: the style must come from the references


def ref_inputs():
    names = []
    for p in REFS:
        n = f"vfs01_ref_{p.stem}.png"; Image.open(p).convert("RGB").save(COMFY_IN / n); names.append(n)
    return names


def flux1_base(g, prompt, seed, steps, guidance):
    g.update({
        "u": node("UNETLoader", unet_name="flux1-dev.safetensors", weight_dtype="fp8_e4m3fn"),
        "c": node("DualCLIPLoader", clip_name1="clip_l.safetensors", clip_name2="t5xxl_fp8_e4m3fn_scaled.safetensors",
                  type="flux", device="default"),
        "v": node("VAELoader", vae_name="ae.safetensors"),
        "t": node("CLIPTextEncode", text=prompt, clip=["c", 0]),
        "fg": node("FluxGuidance", conditioning=["t", 0], guidance=guidance),
        "lat": node("EmptySD3LatentImage", width=SIZE, height=SIZE, batch_size=1),
        "cv": node("CLIPVisionLoader", clip_name="sigclip_vision_patch14_384.safetensors"),
    })
    for i, n in enumerate(REF_NAMES):
        g[f"li{i}"] = node("LoadImage", image=n)
        g[f"ce{i}"] = node("CLIPVisionEncode", clip_vision=["cv", 0], image=[f"li{i}", 0], crop="center")
    return g


def sampler(g, model, pos, seed, steps, prefix):
    g["neg"] = node("ConditioningZeroOut", conditioning=pos)
    g["ks"] = node("KSampler", model=model, seed=seed, steps=steps, cfg=1.0, sampler_name="euler", scheduler="simple",
                   positive=pos, negative=["neg", 0], latent_image=["lat", 0], denoise=1.0)
    g["dec"] = node("VAEDecode", samples=["ks", 0], vae=["v", 0])
    g["save"] = node("SaveImage", images=["dec", 0], filename_prefix=prefix)
    return g


def uso_graph(prompt, seed, strength, prefix, steps=24):
    g = flux1_base({}, prompt, seed, steps, 3.5)
    g["lo"] = node("LoraLoaderModelOnly", model=["u", 0], lora_name="uso-flux1-dit-lora-v1.safetensors",
                   strength_model=strength)
    g["mp"] = node("ModelPatchLoader", name="uso-flux1-projector-v1.safetensors")
    m = ["lo", 0]
    for i in range(len(REF_NAMES)):
        g[f"us{i}"] = node("USOStyleReference", model=m, model_patch=["mp", 0], clip_vision_output=[f"ce{i}", 0])
        m = [f"us{i}", 0]
    return sampler(g, m, ["fg", 0], seed, steps, prefix)


def redux_graph(prompt, seed, strength, prefix, steps=24):
    g = flux1_base({}, prompt, seed, steps, 3.5)
    g["sm"] = node("StyleModelLoader", style_model_name="flux1-redux-dev.safetensors")
    c = ["fg", 0]
    for i in range(len(REF_NAMES)):
        g[f"sa{i}"] = node("StyleModelApply", conditioning=c, style_model=["sm", 0], clip_vision_output=[f"ce{i}", 0],
                           strength=strength, strength_type="attn_bias")
        c = [f"sa{i}", 0]
    return sampler(g, ["u", 0], c, seed, steps, prefix)


def klein_graph(prompt, seed, strength, prefix, steps=4):
    g = {
        "4": node("VAELoader", vae_name="flux2-vae.safetensors"),
        "5": node("CLIPLoader", clip_name="qwen_3_4b.safetensors", type="flux2", device="default"),
        "6": node("UNETLoader", unet_name="flux-2-klein-4b.safetensors", weight_dtype="default"),
        "8": node("CLIPTextEncode", text=prompt, clip=["5", 0]),
    }
    c = ["8", 0]
    for i, n in enumerate(REF_NAMES):
        g[f"l{i}"] = node("LoadImage", image=n)
        g[f"e{i}"] = node("VAEEncode", pixels=[f"l{i}", 0], vae=["4", 0])
        g[f"r{i}"] = node("ReferenceLatent", conditioning=c, latent=[f"e{i}", 0]); c = [f"r{i}", 0]
    g.update({
        "10": node("BasicGuider", model=["6", 0], conditioning=c),
        "11": node("EmptyFlux2LatentImage", width=SIZE, height=SIZE, batch_size=1),
        "12": node("Flux2Scheduler", steps=steps, width=SIZE, height=SIZE),
        "13": node("KSamplerSelect", sampler_name="euler"),
        "14": node("RandomNoise", noise_seed=seed),
        "15": node("SamplerCustomAdvanced", noise=["14", 0], guider=["10", 0], sampler=["13", 0], sigmas=["12", 0],
                   latent_image=["11", 0]),
        "16": node("VAEDecode", samples=["15", 0], vae=["4", 0]),
        "17": node("SaveImage", images=["16", 0], filename_prefix=prefix),
    })
    return g


KLEIN_PREFIX = ("Create a new, different person (not anyone from the reference images) rendered in exactly the same "
                "illustration style, brushwork, color modeling, contour treatment and lighting as the reference "
                "images. ")
METHODS = {"uso": (uso_graph, "FLUX.1-dev fp8 + USO DiT LoRA v1 + USO projector v1 (USOStyleReference x2)", 24),
           "redux": (redux_graph, "FLUX.1-dev fp8 + FLUX.1 Redux dev (StyleModelApply attn_bias x2)", 24),
           "klein": (klein_graph, "FLUX.2 Klein 4B distilled, 2 ReferenceLatents (style refs)", 4)}


def main():
    global REF_NAMES
    ap = argparse.ArgumentParser()
    ap.add_argument("exp"); ap.add_argument("method")
    ap.add_argument("--seeds", default="50001"); ap.add_argument("--strength", type=float, default=1.0)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    REF_NAMES = ref_inputs()
    fn, desc, steps = METHODS[a.method]
    prompt = (KLEIN_PREFIX if a.method == "klein" else "") + SUBJECT[a.exp] + STYLE_SUFFIX
    for s in [int(x) for x in a.seeds.split(",")]:
        job = f"vfs01_{a.exp}_{a.method}_st{int(a.strength*100)}{a.tag}_s{s}"
        if list(OUT.glob(job + "_*.png")):
            print("exists", job); continue
        t0 = time.time()
        sc = run_job(fn(prompt, s, a.strength, f"GenesisVF/{job}"), job, OUT, timeout=1800,
                     meta={"stage": "VF-STYLE-01", "experiment": a.exp, "method": a.method, "workflow": desc,
                           "style_refs": [str(p) for p in REFS], "prompt": prompt, "seed": s,
                           "sampler": "euler/simple cfg1 guidance3.5" if a.method != "klein" else "euler, Flux2Scheduler",
                           "steps": steps, "resolution": [SIZE, SIZE], "strength": a.strength,
                           "denoise": 1.0})
        print(job, f"{time.time()-t0:.1f}s")


REF_NAMES = []
if __name__ == "__main__":
    main()
