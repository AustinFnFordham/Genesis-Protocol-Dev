"""VF-STYLE-02 Round 2 -- same five models, four subjects, two seeds, same graphs and settings as Round 1;
only the RENDERING language and negatives change, to the owner's reference direction (2026-12-13):
semi-realistic anime-influenced Star Wars character concept art.

The owner's reference images are described in words only; they are NOT generation inputs (still pure
text-to-image, no reference conditioning of any kind). Subject content (species, maturity, physique,
clothing, composition) is unchanged from Round 1. Costumes stay practical/layered (owner default).
Round 1 outputs are never touched: Round 2 writes to style-lock/vfs02/candidates_r2/.
"""
import json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import vfs02_benchmark as r1  # noqa: E402
import genesis_vf as gv       # noqa: E402

OUT = r1.ROOT / "candidates_r2"
ROUND = "Round 2 - semi-realistic anime-influenced (owner reference direction)"

R2_STYLE = (
    "Semi-realistic anime-influenced Star Wars character concept art. Clean confident tapered linework, "
    "cel-shaped shadows softened with painted gradients, smooth matte skin. Stylized adult face with large "
    "almond eyes, defined lash line and bright iris highlight, small refined nose, full lips, strong expressive "
    "brows. Hair in large clumped locks with sharp tips and glossy highlight bands. Idealized heroic proportions. "
    "Layered Star Wars costume design with clear cloth, leather and metal separation. Muted earthy palette with "
    "one saturated accent."
)
R2_STYLE_EQUIP = (
    "Semi-realistic anime-influenced Star Wars equipment concept art. Clean confident tapered linework, "
    "cel-shaped shadows softened with painted gradients, clear cloth, leather and metal separation, muted earthy "
    "palette with one saturated accent, clean design-sheet presentation."
)


def subject_without_rendering(s):
    """Round-1 subject prompt minus its rendering paragraph (the one beginning 'Contemporary premium')."""
    paras = [p for p in r1.COMMON[s].split("\n\n") if not p.startswith("Contemporary premium")]
    return "\n\n".join(paras)


# SDXL style vocab
TAG_STYLE = ("semi-realistic, anime coloring, detailed face, sharp eyes, eyelashes, lineart, soft shading, "
             "star wars, science fiction, layered clothing, muted colors")
TAG_STYLE_EQUIP = ("semi-realistic, lineart, soft shading, star wars, science fiction, no humans, "
                   "concept art, muted colors")
NL_STYLE = ("semi-realistic anime-influenced Star Wars character concept art, clean tapered linework, "
            "cel-shaped shadows with soft painted gradients, matte skin, large almond eyes, clumped glossy hair, "
            "muted earthy palette")
NL_STYLE_EQUIP = ("semi-realistic anime-influenced Star Wars equipment concept art, clean tapered linework, "
                  "cel-shaped shadows with soft painted gradients, muted earthy palette")
R2_NEG = ("photorealistic, photograph, 3d render, chibi, moe, child, loli, oversized eyes, flat color, sketch, "
          "muddy painting, blurry, malformed hands, extra fingers, distorted anatomy, bad proportions, "
          "revealing clothes, cleavage, text, watermark, signature, logo")
R2_NEG_EXTRA = {"A": ", multiple views", "B": ", multiple views",
                "C": ", cropped feet, floating feet, cropped, out of frame, multiple views",
                "D": ", person, mannequin, human body, head, hands, cropped, vehicle, robot"}
R2_COMMON_NEG = ("Photorealistic rendering, photographic skin, generic 3D render, chibi or moe proportions, "
                 "childlike faces, oversized eyes, flat colour, sketchiness, muddy painting, malformed hands, "
                 "distorted anatomy, revealing costume, text, watermarks, logos.")


def executed_prompts(mk, s):
    if mk == "qwen21turbo":
        return (R2_STYLE_EQUIP if s == "D" else R2_STYLE) + "\n\n" + subject_without_rendering(s), ""
    m = r1.MODELS[mk]
    tagged = mk in ("illustrious11", "noobai11eps")
    style = (TAG_STYLE_EQUIP if s == "D" else TAG_STYLE) if tagged else (NL_STYLE_EQUIP if s == "D" else NL_STYLE)
    pos = m["prefix"] + r1.SDXL_SUBJECT[s] + ", " + style
    neg = m["neg_prefix"] + R2_NEG + R2_NEG_EXTRA[s]
    return pos, neg


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for mk in r1.ORDER:
        m = r1.MODELS[mk]
        r1.free_server()
        base_used, total = r1.gpu_used()
        first = True
        for s in "ABCD":
            w, h = r1.RES[s]
            pos, neg = executed_prompts(mk, s)
            for seed in r1.SEEDS:
                job = f"vfs02r2_{mk}_{s}_s{seed}"
                if (OUT / f"{job}_00.png").exists():
                    print(f"[{job}] exists -- skipping (never overwrite)"); first = False; continue
                g = r1.qwen_graph(pos, seed, w, h) if mk == "qwen21turbo" else r1.sdxl_graph(mk, pos, neg, seed, w, h)
                meta = {
                    "milestone": "VF-STYLE-02", "round": ROUND,
                    "method": "native text-to-image (no reference conditioning; owner refs described in words only)",
                    "model_key": mk, "model_label": m["label"], "model_family": m["family"],
                    "model_files": m["files"], "settings_source": m["settings_source"],
                    "subject": s, "subject_title": r1.SUBJECT_TITLE[s], "seed": seed, "width": w, "height": h,
                    "common_semantic_prompt": {"shared_rendering": R2_STYLE_EQUIP if s == "D" else R2_STYLE,
                                               "subject": subject_without_rendering(s)},
                    "common_negative_constraints": R2_COMMON_NEG,
                    "executed_positive": pos, "executed_negative": neg if mk != "qwen21turbo" else None,
                    "negative_note": ("Not applicable at official CFG 1; left empty as in the template."
                                      if mk == "qwen21turbo" else "Round 2 negative (anime/cel/outline bans removed)."),
                    "sampling": ({"sampler": "euler", "sigmas": "ManualSigmas 8-step official", "cfg": 1.0, "steps": 8}
                                 if mk == "qwen21turbo" else {k: m[k] for k in ("sampler", "scheduler", "steps", "cfg")}),
                    "includes_model_load": first, "gpu_baseline_mib_before_model": base_used, "gpu_total_mib": total,
                    "comfyui": "E:/ComfyUI-next 0.48.0 (6fe8a34) :8189, torch 2.8.0+cu129",
                    "no_upscale_inpaint_refine": True,
                }
                with r1.GpuSampler() as gs:
                    side = gv.run_job(g, job, OUT, meta, timeout=1800)
                side["gpu_peak_mib"] = max(gs.samples) if gs.samples else None
                (OUT / f"{job}.json").write_text(json.dumps(side, indent=2), encoding="utf-8")
                first = False


if __name__ == "__main__":
    main()
