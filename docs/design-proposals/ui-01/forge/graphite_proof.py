"""Stage and submit the static graphite proof to the selected loopback ComfyUI API."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
SIZE = (640, 384)
SEED = 740151
REFERENCE = "ui-01-graphite-guide.png"
PROMPT = (
    "Edit the supplied technical material coupon. Preserve the centered flat rectangular plate outline "
    "exactly, including the cut upper-left and lower-right corners and clear border. Orthographic, no "
    "perspective. Replace the flat gray interior only with fine matte bead-blasted graphite ceramic, "
    "mostly dark neutral slate values with very subtle cool mineral micrograin. An understated glancing "
    "warm key from upper left and cooler low right, diffuse and uniform. The center 60 percent is a "
    "clean uninterrupted repeatable texture field. No markings, no graphic content, no text, no numbers, "
    "no symbols, no interface, no fasteners, no scratches, no panel lines, no illumination, no glass. "
    "Outer background stays solid near-black."
)


def graph(conditioned):
    def node(kind, **inputs):
        return {"class_type": kind, "inputs": inputs}

    w, h = SIZE
    result = {
        "4": node("VAELoader", vae_name="flux2-vae.safetensors"),
        "5": node("CLIPLoader", clip_name="qwen_3_4b.safetensors", type="flux2", device="default"),
        "6": node("UNETLoader", unet_name="flux-2-klein-4b.safetensors", weight_dtype="default"),
        "8": node("CLIPTextEncode", text=PROMPT, clip=["5", 0]),
        "10": node("BasicGuider", model=["6", 0], conditioning=["9" if conditioned else "8", 0]),
        "11": node("EmptyFlux2LatentImage", width=w, height=h, batch_size=1),
        "12": node("Flux2Scheduler", steps=4, width=w, height=h),
        "13": node("KSamplerSelect", sampler_name="euler"),
        "14": node("RandomNoise", noise_seed=SEED),
        "15": node("SamplerCustomAdvanced", noise=["14", 0], guider=["10", 0], sampler=["13", 0],
                   sigmas=["12", 0], latent_image=["11", 0]),
        "16": node("VAEDecode", samples=["15", 0], vae=["4", 0]),
        "17": node("SaveImage", images=["16", 0], filename_prefix="ui-01-graphite"),
    }
    if conditioned:
        result.update({
            "1": node("LoadImage", image=REFERENCE),
            "7": node("VAEEncode", pixels=["1", 0], vae=["4", 0]),
            "9": node("ReferenceLatent", conditioning=["8", 0], latent=["7", 0]),
        })
    return result


def request(server, route, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = Request(server + route, data=data, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=20) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument("--port", type=int, default=51887)
    parser.add_argument("--ledger", required=True, type=Path)
    args = parser.parse_args()
    coupon = Image.new("RGB", SIZE, "#101518")
    draw = ImageDraw.Draw(coupon)
    draw.polygon([(92, 53), (568, 53), (568, 299), (533, 332), (70, 332), (70, 76)], fill="#657178")
    draw.line([(92, 53), (568, 53), (568, 299), (533, 332), (70, 332), (70, 76), (92, 53)],
              fill="#a4adaf", width=2)
    coupon.save(args.input_dir / REFERENCE)
    server = f"http://127.0.0.1:{args.port}"
    stats = request(server, "/system_stats")
    registry = request(server, "/object_info")
    model_slots = {
        "UNETLoader": ("unet_name", "flux-2-klein-4b.safetensors"),
        "CLIPLoader": ("clip_name", "qwen_3_4b.safetensors"),
        "VAELoader": ("vae_name", "flux2-vae.safetensors"),
    }
    required = sorted({node["class_type"] for node in graph(True).values()})
    missing = set(required) - registry.keys()
    if missing:
        raise RuntimeError(f"Required nodes are unavailable: {sorted(missing)}")
    for kind, (slot, value) in model_slots.items():
        if value not in registry[kind]["input"]["required"][slot][0]:
            raise RuntimeError(f"Missing model for {kind}: {value}")
    jobs = {}
    for name in ("conditioned", "repeat", "unconditioned"):
        response = request(server, "/prompt", {"prompt": graph(name != "unconditioned")})
        jobs[name] = response["prompt_id"]
    environment = {
        "system": {key: stats["system"].get(key) for key in ("comfyui_version", "python_version", "pytorch_version", "os")},
        "devices": [{key: device.get(key) for key in ("name", "type", "vram_total")} for device in stats["devices"]],
        "registeredNodeCount": len(registry),
        "verifiedNodes": required,
        "verifiedModelInputs": {kind: value for kind, (_, value) in model_slots.items()},
        "jobs": jobs,
    }
    args.ledger.write_text(json.dumps(environment, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(environment, indent=2))


if __name__ == "__main__":
    main()
