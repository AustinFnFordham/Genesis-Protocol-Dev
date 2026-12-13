"""Measure existing browser outputs with the established Pillow pixel methodology."""
import json
from pathlib import Path
import sys

from PIL import Image

samples = Path(sys.argv[1])
luminance = [(value / 255) / 12.92 if value <= 10 else ((value / 255 + .055) / 1.055) ** 2.4
             for value in range(256)]


def light(rgb):
    return sum(luminance[value] * weight for value, weight in zip(rgb, (.2126, .7152, .0722)))


def contrast(a, b):
    lower, upper = sorted((light(a), light(b)))
    return (upper + .05) / (lower + .05)


def pixels(image):
    return image.get_flattened_data() if hasattr(image, "get_flattened_data") else image.getdata()


report = []
for sample in json.loads((samples / "contrast-geometry.json").read_text(encoding="utf-8")):
    name = sample["name"]
    ink, bg = (Image.open(samples / f"{name}-{part}.png").convert("RGB")
               for part in ("ink", "background"))
    for region in sample["regions"]:
        original, backdrop = (pixels(image.crop(tuple(region["bounds"]))) for image in (ink, bg))
        measured = [
            contrast(core, back)
            for core, back in zip(original, backdrop)
            if max(abs(a - b) for a, b in zip(core, region["color"])) <= 3
            and max(abs(a - b) for a, b in zip(core, back)) >= 20
        ]
        if not measured:
            raise ValueError(f"No solid ink for {region['label']!r} in {name}")
        report.append({"theme": sample["theme"], "view": sample["view"], "label": region["label"],
                       "pixels": len(measured), "minimum": round(min(measured), 2)})

glass = Image.open(samples / "registered-planes.png").convert("RGBA")
manifest = json.loads(Path("forge/manifest.json").read_text(encoding="utf-8"))
assert glass.size == (2160, 720), glass.size
layers = []
for row, family in enumerate(manifest["keyDerivatives"]):
    for col, plane in enumerate(manifest["layerOrder"]):
        x, y = col * 432, row * 240
        mask = glass.crop((x, y, x + 432, y + 240)).getchannel("A")
        box = mask.getbbox()
        corners = [mask.getpixel(point) for point in ((0,0), (431,0), (0,239), (431,239))]
        assert box and not any(corners), (family, plane, box, corners)
        layers.append({"family": family, "plane": plane, "boundsAt4x": box, "transparentCorners": corners})

worst = min(report, key=lambda row: row["minimum"])
print(f"{len(report)} text-region samples. Worst: {worst}. {len(layers)} transparent planes.")
Path("evidence/contrast-and-alpha.json").write_bytes(
    (json.dumps({"contrast": report, "alpha": layers}, indent=2) + "\n").encode())
assert worst["minimum"] >= 4.5, worst
