"""Compare solid text pixels with the matching rendered overlay backdrop."""
import json
from pathlib import Path
import sys

from PIL import Image

directory = Path(sys.argv[1])
luminance = [(c / 255) / 12.92 if c <= 10 else ((c / 255 + .055) / 1.055) ** 2.4 for c in range(256)]


def light(color):
    return sum(luminance[value] * weight for value, weight in zip(color, (.2126, .7152, .0722)))


def ratio(first, second):
    lo, hi = sorted((light(first), light(second)))
    return (hi + .05) / (lo + .05)


results = []
for sample in json.loads((directory / "regions.json").read_text(encoding="utf-8")):
    theme = sample["theme"]
    images = [Image.open(directory / f"{theme}-{name}.png").convert("RGB")
              for name in ("ink", "background")]
    for region in sample["regions"]:
        rendered, backdrop = [image.crop(region["bounds"]).get_flattened_data() for image in images]
        measured = [ratio(color, bg) for color, bg in zip(rendered, backdrop)
                    if max(abs(a - b) for a, b in zip(color, region["color"])) <= 3
                    and max(abs(a - b) for a, b in zip(color, bg)) >= 20]
        assert measured, (theme, region["label"])
        results.append({"theme":theme, "label":region["label"],
                        "minimum":round(min(measured), 2), "pixels":len(measured)})
out = Path(__file__).with_name("evidence") / "overlay-contrast.json"
out.write_bytes((json.dumps(results,indent=2)+"\n").encode())
worst = min(results, key=lambda region: region["minimum"])
assert worst["minimum"] >= 4.5, worst
print(len(results), "rendered text regions;", worst)
