"""VF-STYLE-02 -- local five-model native text-to-image benchmark.

TEXT-TO-IMAGE ONLY. No reference images, img2img, reference latents, IP-Adapter,
Redux, USO, ControlNet, pose, identity adapters or LoRAs enter any graph below.
Every graph is: loader(s) -> text encode -> empty latent -> sampler -> VAE decode.

All jobs run on the side-by-side ComfyUI 0.48.0 at :8189 (E:\\ComfyUI-next), which
reads model files from E:\\ComfyUI\\models via extra_model_paths.yaml. Production
ComfyUI (0.22.2, :8188) is untouched; it lacks the Qwen-Image 2.1 nodes, and using
one server for all five models keeps timings comparable.

Usage: python vfs02_benchmark.py [--only MODEL] [--subjects A,B] [--dry]
"""
import argparse
import json
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import genesis_vf as gv  # noqa: E402

gv.SERVER = "http://127.0.0.1:8189"
node = gv.node

ROOT = Path("E:/StarWars/visual-forge/style-lock/vfs02")
OUT = ROOT / "candidates"
SEEDS = [72001, 72002]

# ---------------------------------------------------------------------------
# Common semantic prompts: VF-STYLE-02 Addendum sec. 9 + sec. 10, verbatim.
# ---------------------------------------------------------------------------
SHARED_RENDERING = (
    "Contemporary premium Star Wars graphic-novel character illustration, High Republic "
    "science-fantasy art direction, stylized painterly realism, heroically idealized but "
    "believable anatomy, distinctive expressive facial construction, deliberate artistic "
    "simplification, sculpted painted color planes, confident selective contours, controlled "
    "hard and soft edges, matte skin, restrained painterly texture, expressive sculpted hair "
    "masses, sophisticated visual characterization, intentional proportions, graphic shadow "
    "shapes with painterly transitions, controlled directional highlights, nuanced color "
    "relationships, carefully rendered materials, premium hand-painted illustrated appearance."
)

COMMON = {
"A": """Original adult male Echani Jedi duelist during the Star Wars High Republic era.

Handsome young adult with a refined, lean athletic physique, distinctive expressive facial construction, intelligent observant demeanor, quietly assured confidence, pale warm complexion, naturally silver-white tousled hair arranged in expressive sculpted masses, mature masculine facial proportions, defined cheekbones, strong but refined jawline.

Wearing sophisticated charcoal Jedi field garments with an overlapping tailored tunic, understated layered construction, high neckline, fine textured technical fabric, subtle material seams and practical science-fantasy craftsmanship.

His appearance communicates precision, intelligence, elegance and disciplined physical capability.

Contemporary premium Star Wars graphic-novel illustration, stylized painterly realism, heroically idealized facial construction, deliberate artistic simplification, sculpted color planes, matte skin, restrained selective contour work, subtle painterly texture, expressive hair construction, controlled directional highlights and graphic shadow shapes with painterly transitions.

Head-and-shoulders portrait, three-quarter view, relaxed confident posture, neutral expression with a subtle suggestion of amusement, subdued neutral blue-grey background, warm directional key light and controlled cool fill.

Original character design, not an existing named Jedi.""",
"B": """Original adult female Chiss intelligence officer during the Star Wars High Republic era.

Striking young adult woman with sophisticated feminine facial construction, natural deep-blue skin, distinctive red Chiss eyes, dark blue-black hair styled in elegant flowing waves, graceful athletic physical presence, mature feminine proportions, confident and observant expression.

Her appearance combines disciplined military intelligence, aristocratic refinement and understated elegance.

Wearing a beautifully tailored dark charcoal and deep-indigo Republic intelligence uniform with intentional feminine tailoring, structured but refined shoulders, subtle metallic fastening, elegant neckline, sophisticated woven technical fabric and restrained faction-inspired detailing.

The garment complements her individual physique without excessive armor or unnecessary bulk.

Contemporary premium Star Wars graphic-novel illustration, stylized painterly realism, expressive idealized anatomy, sculpted painted color planes, subtle painterly surface texture, controlled hard and soft edges, restrained contours, matte blue skin, graphic shadow shapes, expressive hair masses, nuanced highlights and sophisticated material rendering.

Head-and-shoulders portrait, three-quarter view, composed posture, subtle confident expression, subdued neutral blue-grey background, warm directional lighting and controlled cool fill.

Original Chiss character design, not an existing named character.""",
"C": """Original adult female Mirialan bounty hunter operating along the frontier of the Star Wars High Republic.

Clearly adult woman with a compact, curvaceous athletic physique, balanced heroic proportions, distinctive green Mirialan skin, selective dark geometric facial markings, dark flowing hair, confident and sophisticated physical presence.

Strong but controlled muscular definition, natural feminine curves, believable anatomical volume, balanced shoulder and pelvic structure, natural waist-to-hip transition, strong athletic legs, anatomically coherent hands and feet.

Wearing sophisticated fitted science-fantasy bounty-hunting clothing consisting of a tailored technical-fabric upper garment, fine leather construction, defined waist, independent utility belt, asymmetric hip panels, fitted mobility-oriented trousers, elegant practical combat boots and restrained protective equipment.

The clothing should appear professionally constructed around her individual anatomy, preserving natural physical volume, fabric tension, seams, material thickness and believable tailoring.

Avoid generic medieval fantasy armor or contemporary military clothing.

Contemporary premium Star Wars graphic-novel full-body illustration, stylized painterly realism, heroically idealized but believable anatomy, sculpted painted color planes, restrained contour work, matte surface rendering, deliberate highlights, expressive character construction, sophisticated science-fantasy materials and controlled illustrative texture.

Full-length front-facing neutral fitting pose, balanced weight distribution, relaxed arms slightly separated from the torso, clearly visible hands, naturally aligned knees, feet resting flat on a consistent ground plane.

Entire character visible from head to soles, no cropping, simple neutral background.""",
"D": """Original premium Star Wars High Republic frontier field jacket designed for a professional bounty hunter or independent Republic frontier operative.

A complete independent science-fantasy garment, displayed without a character, mannequin or human anatomy.

Sophisticated charcoal technical fabric combined with fine dark leather, structured shoulder construction, refined collar, intentional panel seams, reinforced material regions, subtle asymmetric detailing, restrained metallic hardware, practical fastening systems, carefully integrated equipment attachment points and believable material thickness.

The jacket should communicate durable craftsmanship, sophisticated frontier fashion and practical function within the Star Wars galaxy.

Avoid contemporary Earth military uniforms, generic medieval clothing, excessive cyberpunk neon and shapeless generic fantasy garments.

Contemporary premium graphic-novel equipment illustration, stylized painterly realism, sculpted material color planes, controlled highlights and shadows, restrained contours, subtle painterly texture, clearly differentiated fabric, leather and metallic surfaces.

Complete garment visible from collar to hem and sleeve cuffs.

Clean isolated equipment presentation against a simple neutral background.

The garment should possess a complete recognizable independent design rather than appearing as a cropped fragment extracted from a character.""",
}

SUBJECT_TITLE = {
    "A": "Echani Jedi duelist (masculine portrait)",
    "B": "Chiss aristocratic intelligence officer (feminine portrait)",
    "C": "Mirialan frontier bounty hunter (full body)",
    "D": "High Republic frontier field jacket (independent equipment)",
}
RES = {"A": (1024, 1024), "B": (1024, 1024), "C": (832, 1216), "D": (1024, 1024)}

COMMON_NEGATIVE = (
    "Photorealistic portrait, photographic skin, hyperrealistic pores, plastic skin, glossy skin, "
    "oily highlights, metallic skin, generic 3D render, generic anime face, oversized anime eyes, "
    "chibi proportions, exaggerated cartoon anatomy, flat cel shading, heavy uniform black outlines, "
    "excessive crosshatching, generic airbrushed concept art, excessive brush texture, shapeless "
    "clothing, generic medieval fantasy clothing, contemporary Earth military uniform, excessive "
    "cyberpunk neon, repetitive faces, malformed hands, distorted anatomy, inconsistent limb "
    "proportions, unnatural joint alignment, floating feet, cropped feet, species-inappropriate anatomy."
)

# ---------------------------------------------------------------------------
# SDXL-family adaptation. SDXL CLIP encoders read 77-token windows; a 350-word
# prompt is split into many chunks that dilute each other. Per Addendum sec. 13,
# the SDXL checkpoints get a condensed structured version of the SAME subject,
# species, maturity, physique, culture, clothing, rendering intent, composition and
# lighting objective. One condensed text per subject is shared by all four SDXL
# models; only the model-native prefix/tag vocabulary differs.
# ---------------------------------------------------------------------------
SDXL_RENDER = (
    "premium Star Wars graphic-novel character illustration, High Republic science-fantasy, "
    "stylized painterly realism, sculpted painted color planes, selective restrained contours, "
    "controlled hard and soft edges, matte skin, graphic shadow shapes with painterly transitions, "
    "hand-painted illustration"
)
SDXL_EQUIP_RENDER = (
    "premium Star Wars graphic-novel equipment illustration, High Republic science-fantasy, "
    "stylized painterly realism, sculpted painted material planes, restrained contours, "
    "controlled highlights and shadows, hand-painted illustration"
)
SDXL_SUBJECT = {
"A": ("original adult male Echani Jedi duelist, handsome young man, lean athletic build, "
      "pale warm skin, silver-white tousled hair in sculpted masses, defined cheekbones, refined strong jaw, "
      "intelligent observant eyes, quiet confidence, subtle amused expression, "
      "charcoal Jedi field garments, overlapping tailored tunic, high neckline, layered technical fabric, "
      "head-and-shoulders portrait, three-quarter view, subdued blue-grey background, "
      "warm directional key light, cool fill"),
"B": ("original adult female Chiss intelligence officer, striking young woman, deep-blue skin, glowing red eyes, "
      "blue-black hair in elegant flowing waves, sophisticated feminine face, confident observant expression, "
      "aristocratic elegance, tailored dark charcoal and deep-indigo Republic intelligence uniform, "
      "structured refined shoulders, subtle metallic fastenings, elegant neckline, "
      "head-and-shoulders portrait, three-quarter view, subdued blue-grey background, "
      "warm directional light, cool fill"),
"C": ("original adult female Mirialan bounty hunter, green skin, dark geometric facial markings, dark flowing hair, "
      "compact curvaceous athletic physique, defined waist, strong legs, confident, "
      "fitted technical-fabric top, fine dark leather, independent utility belt, asymmetric hip panels, "
      "fitted trousers, practical combat boots, light protective gear, "
      "full body, standing, front view, neutral fitting pose, arms slightly away from torso, visible hands, "
      "feet flat on ground, head to toe, simple neutral background"),
"D": ("original High Republic frontier field jacket, standalone garment, no person, no mannequin, "
      "charcoal technical fabric with fine dark leather panels, structured shoulders, refined collar, "
      "visible panel seams, reinforced regions, subtle asymmetric detail, restrained metal hardware, "
      "practical fastenings, equipment attachment points, believable material thickness, "
      "complete jacket from collar to hem and sleeve cuffs, isolated product view, simple neutral background"),
}
SDXL_NEG_CORE = (
    "photorealistic, photograph, hyperrealistic pores, plastic skin, glossy skin, oily skin, 3d render, "
    "anime, chibi, cartoon, flat cel shading, thick outlines, crosshatching, airbrushed, "
    "shapeless clothing, medieval armor, modern military uniform, neon, "
    "malformed hands, extra fingers, distorted anatomy, bad proportions, "
    "text, watermark, signature, logo"
)
SDXL_NEG_EXTRA = {
    "A": "", "B": "",
    "C": ", cropped feet, floating feet, cropped, out of frame",
    "D": ", person, mannequin, human body, head, hands, cropped",
}

# ---------------------------------------------------------------------------
# Model registry: identity, recommended settings, prompt adaptation.
# ---------------------------------------------------------------------------
MODELS = {
    "qwen21turbo": {
        "label": "Qwen-Image 2.1 Turbo BF16",
        "family": "Qwen-Image 2.1 (MMDiT, Qwen3-VL-8B text encoder)",
        "files": {
            "diffusion_model": "qwen_image_2.1_turbo_bf16.safetensors",
            "text_encoder": "qwen3vl_8b_bf16.safetensors",
            "vae": "qwen_image_2.1_vae_bf16.safetensors",
        },
        "settings_source": "Official Comfy-Org template image_qwen_image_2_1_turbo_t2i.json "
                           "(8-step ManualSigmas, euler, CFG 1, QwenImage21Cache auto/default). "
                           "Optional prompt-enhancer LLM branch not used (not downloaded; it would rewrite prompts).",
    },
    "illustrious11": {
        "label": "Illustrious XL v1.1",
        "family": "SDXL (Illustrious)",
        "files": {"checkpoint": "Illustrious-XL-v1.1.safetensors"},
        "sampler": "euler_ancestral", "scheduler": "normal", "steps": 28, "cfg": 6.0,
        "prefix": "masterpiece, best quality, very aesthetic, absurdres, ",
        "neg_prefix": "worst quality, low quality, lowres, jpeg artifacts, ",
        "settings_source": "Official README gives no settings. ASSUMPTION: community-standard Illustrious "
                           "settings (Euler a, 28 steps, CFG 6) and Illustrious quality tags; model card states "
                           "v1.x supports natural-language prompting, so condensed natural language follows the tags.",
    },
    "noobai11eps": {
        "label": "NoobAI XL 1.1 (Epsilon)",
        "family": "SDXL (Illustrious-derived, epsilon-prediction)",
        "files": {"checkpoint": "NoobAI-XL-v1.1.safetensors"},
        "sampler": "euler_ancestral", "scheduler": "normal", "steps": 28, "cfg": 5.5,
        "prefix": "masterpiece, best quality, newest, absurdres, highres, safe, ",
        "neg_prefix": ("nsfw, worst quality, old, early, low quality, lowres, signature, username, logo, "
                       "bad hands, mutated hands, mammal, anthro, furry, ambiguous form, feral, semi-anthro, "),
        "settings_source": "Official Laxhar model card: Euler a, CFG 5-6, 25-30 steps, ~1MP; "
                           "official positive quality prefix and official negative prompt (prepended).",
    },
    "cheyenne20": {
        "label": "Cheyenne SDXL v2.0",
        "family": "SDXL (illustration / painting fine-tune)",
        "files": {"checkpoint": "_Cheyenne_2.0_VAE_Baked_.fp16.safetensors",
                  "vae": "sdxl_vae_fp16_fix_madebyollin.safetensors"},
        "sampler": "dpmpp_2m_sde", "scheduler": "karras", "steps": 30, "cfg": 3.5,
        "prefix": "", "neg_prefix": "",
        "settings_source": "Author (Aurety, Civitai 198051) recommends low CFG (max ~3-3.5) and the external "
                           "madebyollin sdxl-vae-fp16-fix VAE instead of the baked VAE; clip-skip -2 applies only "
                           "to v2.4, not v2.0. Sampler/steps ASSUMPTION: DPM++ 2M SDE Karras, 30 steps. "
                           "Natural-language prompt.",
    },
    "dreamshaperxl10": {
        "label": "DreamShaper XL 1.0 (alpha2 xl1.0, fixed VAE)",
        "family": "SDXL (general fine-tune)",
        "files": {"checkpoint": "DreamShaperXL1.0Alpha2_fixedVae_half_00001_.safetensors"},
        "sampler": "dpmpp_2m_sde", "scheduler": "karras", "steps": 35, "cfg": 6.0,
        "prefix": "", "neg_prefix": "",
        "settings_source": "Author gives no settings for the standard (non-Turbo) XL 1.0 release; baked XL0.9 VAE "
                           "per author note. ASSUMPTION: standard SDXL settings, DPM++ 2M SDE Karras, 35 steps, CFG 6. "
                           "Natural-language prompt. The installed dreamshaperXL_v21TurboDPMSDE is the Turbo variant "
                           "and was NOT used.",
    },
}
ORDER = ["qwen21turbo", "illustrious11", "noobai11eps", "cheyenne20", "dreamshaperxl10"]


def executed_prompts(model_key, subj):
    if model_key == "qwen21turbo":
        # Organized natural language: shared rendering foundation + full subject prompt.
        return SHARED_RENDERING + "\n\n" + COMMON[subj], ""
    m = MODELS[model_key]
    render = SDXL_EQUIP_RENDER if subj == "D" else SDXL_RENDER
    pos = m["prefix"] + SDXL_SUBJECT[subj] + ", " + render
    neg = m["neg_prefix"] + SDXL_NEG_CORE + SDXL_NEG_EXTRA[subj]
    return pos, neg


def qwen_graph(pos, seed, w, h):
    f = MODELS["qwen21turbo"]["files"]
    return {
        "1": node("UNETLoader", unet_name=f["diffusion_model"], weight_dtype="default"),
        "2": node("CLIPLoader", clip_name=f["text_encoder"], type="qwen_image", device="default"),
        "3": node("VAELoader", vae_name=f["vae"]),
        "4": node("TextEncodeQwenImage21", clip=["2", 0], prompt=pos, negative_prompt="", resolution=1024),
        "5": node("EmptyLatentImage", width=w, height=h, batch_size=1),
        "6": node("QwenImage21Cache", model=["1", 0], device="auto", dtype="default"),
        "7": node("CFGGuider", model=["6", 0], positive=["4", 0], negative=["4", 1], cfg=1.0),
        "8": node("KSamplerSelect", sampler_name="euler"),
        "9": node("ManualSigmas", sigmas="1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0"),
        "10": node("RandomNoise", noise_seed=seed),
        "11": node("SamplerCustomAdvanced", noise=["10", 0], guider=["7", 0], sampler=["8", 0],
                   sigmas=["9", 0], latent_image=["5", 0]),
        "12": node("VAEDecode", samples=["11", 0], vae=["3", 0]),
        "13": node("SaveImage", images=["12", 0], filename_prefix="vfs02/qwen"),
    }


def sdxl_graph(model_key, pos, neg, seed, w, h):
    m = MODELS[model_key]
    g = {
        "1": node("CheckpointLoaderSimple", ckpt_name=m["files"]["checkpoint"]),
        "2": node("CLIPTextEncode", clip=["1", 1], text=pos),
        "3": node("CLIPTextEncode", clip=["1", 1], text=neg),
        "4": node("EmptyLatentImage", width=w, height=h, batch_size=1),
        "5": node("KSampler", model=["1", 0], positive=["2", 0], negative=["3", 0], latent_image=["4", 0],
                  seed=seed, steps=m["steps"], cfg=m["cfg"], sampler_name=m["sampler"],
                  scheduler=m["scheduler"], denoise=1.0),
    }
    vae_ref = ["1", 2]
    if "vae" in m["files"]:
        g["7"] = node("VAELoader", vae_name=m["files"]["vae"])
        vae_ref = ["7", 0]
    g["6"] = node("VAEDecode", samples=["5", 0], vae=vae_ref)
    g["8"] = node("SaveImage", images=["6", 0], filename_prefix=f"vfs02/{model_key}")
    return g


class GpuSampler:
    """Polls nvidia-smi (whole-GPU memory.used) every 0.5 s during a job."""
    def __init__(self):
        self.samples, self._stop = [], threading.Event()

    def _run(self):
        while not self._stop.is_set():
            try:
                out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                                     capture_output=True, text=True, timeout=5).stdout.strip()
                self.samples.append(int(out.splitlines()[0]))
            except Exception:
                pass
            self._stop.wait(0.5)

    def __enter__(self):
        self.t = threading.Thread(target=self._run, daemon=True)
        self.t.start()
        return self

    def __exit__(self, *a):
        self._stop.set()
        self.t.join()


def gpu_used():
    out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"],
                         capture_output=True, text=True).stdout.strip().split(",")
    return int(out[0]), int(out[1])


def free_server():
    import urllib.request
    req = urllib.request.Request(f"{gv.SERVER}/free", json.dumps({"unload_models": True, "free_memory": True}).encode(),
                                 {"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30).read()
    time.sleep(3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--subjects", default="A,B,C,D")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    models = [a.only] if a.only else ORDER
    subjects = a.subjects.split(",")
    OUT.mkdir(parents=True, exist_ok=True)
    for mk in models:
        m = MODELS[mk]
        if not a.dry:
            free_server()  # each model starts cold -> first job includes load time (recorded as such)
        base_used, total = gpu_used()
        first = True
        for s in subjects:
            w, h = RES[s]
            pos, neg = executed_prompts(mk, s)
            for seed in SEEDS:
                job = f"vfs02_{mk}_{s}_s{seed}"
                if (OUT / f"{job}_00.png").exists():
                    print(f"[{job}] exists -- skipping (never overwrite)")
                    first = False
                    continue
                g = qwen_graph(pos, seed, w, h) if mk == "qwen21turbo" else sdxl_graph(mk, pos, neg, seed, w, h)
                meta = {
                    "milestone": "VF-STYLE-02", "method": "native text-to-image (no reference conditioning)",
                    "model_key": mk, "model_label": m["label"], "model_family": m["family"],
                    "model_files": m["files"], "settings_source": m["settings_source"],
                    "subject": s, "subject_title": SUBJECT_TITLE[s], "seed": seed, "width": w, "height": h,
                    "common_semantic_prompt": {"shared_rendering": SHARED_RENDERING, "subject": COMMON[s]},
                    "common_negative_constraints": COMMON_NEGATIVE,
                    "executed_positive": pos,
                    "executed_negative": neg if mk != "qwen21turbo" else None,
                    "negative_note": ("Not applicable: official Turbo workflow runs CFG 1, where a negative "
                                      "prompt has no effect; left empty as in the official template.")
                                     if mk == "qwen21turbo" else "Adapted from Addendum sec. 12.",
                    "sampling": ({"sampler": "euler", "sigmas": "ManualSigmas 8-step official", "cfg": 1.0,
                                  "steps": 8} if mk == "qwen21turbo" else
                                 {k: m[k] for k in ("sampler", "scheduler", "steps", "cfg")}),
                    "includes_model_load": first,
                    "gpu_baseline_mib_before_model": base_used, "gpu_total_mib": total,
                    "comfyui": "E:/ComfyUI-next 0.48.0 (6fe8a34) :8189, torch 2.8.0+cu129",
                    "no_upscale_inpaint_refine": True,
                }
                if a.dry:
                    print(job, w, h, "\n  POS:", pos[:160], "...\n  NEG:", (neg or "")[:120])
                    continue
                with GpuSampler() as gs:
                    side = gv.run_job(g, job, OUT, meta, timeout=1800)
                side["gpu_peak_mib"] = max(gs.samples) if gs.samples else None
                side["gpu_samples_n"] = len(gs.samples)
                (OUT / f"{job}.json").write_text(json.dumps(side, indent=2), encoding="utf-8")
                print(f"   peak GPU {side['gpu_peak_mib']} MiB, load_included={first}")
                first = False


if __name__ == "__main__":
    main()
