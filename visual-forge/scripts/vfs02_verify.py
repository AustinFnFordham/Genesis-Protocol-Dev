"""Verify downloaded VF-STYLE-02 weights against publisher hashes (HF LFS sha256 / Civitai SHA256)."""
import hashlib, json, urllib.request
from pathlib import Path
M = Path("E:/ComfyUI/models")
ITEMS = [  # local, (hf repo, path) or civitai sha
    ("checkpoints/Illustrious-XL-v1.1.safetensors", ("OnomaAIResearch/Illustrious-XL-v1.1", "Illustrious-XL-v1.1.safetensors")),
    ("checkpoints/NoobAI-XL-v1.1.safetensors", ("Laxhar/noobai-XL-1.1", "NoobAI-XL-v1.1.safetensors")),
    ("checkpoints/DreamShaperXL1.0Alpha2_fixedVae_half_00001_.safetensors", ("Lykon/DreamShaper", "DreamShaperXL1.0Alpha2_fixedVae_half_00001_.safetensors")),
    ("checkpoints/_Cheyenne_2.0_VAE_Baked_.fp16.safetensors", "7363E6274CC5C121C75AC10D8D25F0CDD4365964B1424DDC8BB40FE2F50E923C"),
    ("diffusion_models/qwen_image_2.1_turbo_bf16.safetensors", ("Comfy-Org/Qwen-Image-2.1", "diffusion_models/qwen_image_2.1_turbo_bf16.safetensors")),
    ("text_encoders/qwen3vl_8b_bf16.safetensors", ("Comfy-Org/Qwen-Image-2.1", "text_encoders/qwen3vl_8b_bf16.safetensors")),
    ("vae/qwen_image_2.1_vae_bf16.safetensors", ("Comfy-Org/Qwen-Image-2.1", "vae/qwen_image_2.1_vae_bf16.safetensors")),
]
cache = {}
out = []
for local, src in ITEMS:
    if isinstance(src, tuple):
        repo, path = src
        if repo not in cache:
            cache[repo] = json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{repo}?blobs=true", timeout=60))
        sib = next(s for s in cache[repo]["siblings"] if s["rfilename"] == path)
        expect = (sib.get("lfs") or {}).get("sha256", "").upper(); origin = f"https://huggingface.co/{repo}/blob/main/{path}"
    else:
        expect, origin = src.upper(), "https://civitai.com/models/198051?modelVersionId=1055511"
    h = hashlib.sha256()
    with open(M / local, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""): h.update(b)
    got = h.hexdigest().upper()
    out.append({"file": str(M / local), "bytes": (M / local).stat().st_size, "sha256": got, "publisher_sha256": expect,
                "match": got == expect, "source": origin})
    print(local, "MATCH" if got == expect else "MISMATCH", got[:16])
Path("E:/StarWars/visual-forge/style-lock/vfs02/model_verification.json").write_text(json.dumps(out, indent=2))
