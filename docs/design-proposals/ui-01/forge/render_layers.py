"""Render the two UI-01 proof housings as registered transparent layers."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps, PngImagePlugin

ROOT = Path(__file__).resolve().parents[1]
SYSTEM = json.loads((ROOT / "design-system.json").read_text(encoding="utf-8"))
SCALE = 6
LAYERS = ("shadow", "housing-a", "housing-b", "rim", "well", "emission")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rgba_mask(size, points):
    mask = Image.new("L", size)
    ImageDraw.Draw(mask).polygon([(round(x * SCALE), round(y * SCALE)) for x, y in points], fill=255)
    return mask


def silhouette(kind, width, height, inset):
    x, y = inset, inset
    right, bottom = width - inset, height - inset - 3
    cut = SYSTEM["geometry"]["controls" if kind == "cartridge" else "overlays"]["cornerCutPt"]
    if kind == "cartridge":
        return [(x, y + 16), (x + 15, y), (right - cut, y), (right, y + cut),
                (right, bottom - cut), (right - cut, bottom), (x + 15, bottom), (x, bottom - 16)]
    return [(x, y + cut), (x + cut, y), (right - cut, y), (right, y + cut),
            (right, bottom - cut), (right - cut, bottom), (x + cut, bottom), (x, bottom - cut)]


def covered(color, mask):
    image = Image.new("RGBA", mask.size, color)
    image.putalpha(mask)
    return image


def tones(size, stops):
    width, height = size
    gradient = Image.new("L", (128, 128))
    gradient.putdata([round(255 * (0.38 * x + 0.62 * y) / 127) for y in range(128) for x in range(128)])
    highlight, shadow, mid = stops
    return ImageOps.colorize(gradient.resize((width, height), Image.Resampling.BICUBIC), highlight, shadow, mid)


def material_detail(path, size):
    # Take only the neutral interior, away from the source edge and the warm hotspot.
    texture = Image.open(path).convert("L").crop((250, 126, 506, 254))
    detail = ImageChops.subtract(texture, texture.filter(ImageFilter.GaussianBlur(5)), offset=128)
    # Use a shared logical coupon scale. High-pass removal keeps scene light in the authored ramp.
    detail = detail.resize((144 * SCALE, 72 * SCALE), Image.Resampling.BICUBIC)
    tiled = Image.new("L", size, 128)
    for y in range(0, size[1], detail.height):
        for x in range(0, size[0], detail.width):
            tiled.paste(detail, (x, y))
    return tiled.point(lambda level: round(128 + (level - 128) * .76))


def make_layers(kind, spec, sample, trim_detail=True):
    width, height = spec["width"], spec["height"]
    size = (width * SCALE, height * SCALE)
    outer = rgba_mask(size, silhouette(kind, width, height, 3))
    bevel = rgba_mask(size, silhouette(kind, width, height, 4.4))
    inner = rgba_mask(size, silhouette(kind, width, height, 8 if kind == "cartridge" else 10))
    inner_edge = rgba_mask(size, silhouette(kind, width, height, 9.4 if kind == "cartridge" else 11.4))

    shade = Image.new("L", size)
    shade.paste(outer, (0, 2 * SCALE))
    shade = shade.filter(ImageFilter.GaussianBlur(1.0 * SCALE)).point(lambda n: round(n * .72))
    shadow = covered("#05090b", shade)

    flat = tones(size, ("#526269", "#1e2a30", "#34434a"))
    depth = material_detail(sample, size)
    textured = Image.merge("RGB", tuple(ImageChops.add(channel, depth, offset=-128) for channel in flat.split()))
    exposed_housing = ImageChops.subtract(outer, inner_edge)
    ceramic = Image.composite(textured, flat, exposed_housing)
    housing_a, housing_b = flat.convert("RGBA"), ceramic.convert("RGBA")
    housing_a.putalpha(outer)
    housing_b.putalpha(outer)

    rim = Image.new("RGBA", size)
    top_edge = ImageChops.subtract(outer, bevel)
    rim.alpha_composite(covered("#adb0a1", top_edge.point(lambda n: round(n * .7))))
    rim.alpha_composite(covered("#798e8e", ImageChops.subtract(inner, inner_edge).point(lambda n: round(n * .67))))
    accents = ImageDraw.Draw(rim)
    if kind == "cartridge" and trim_detail:
        for step in range(3):
            x = (10 + step * 2.6) * SCALE
            accents.line([(round(x), 24 * SCALE), (round(x), 32 * SCALE)], fill="#a28969", width=SCALE)
        accents.line([(27 * SCALE, 17 * SCALE), (27 * SCALE, 39 * SCALE)], fill="#51666b", width=SCALE)
    elif kind == "overlay":
        for x in (16, width - 17):
            accents.ellipse([(x * SCALE, 15 * SCALE), ((x + 2) * SCALE, 17 * SCALE)], fill="#a58a68")
        accents.line([(22 * SCALE, (height - 16) * SCALE), (62 * SCALE, (height - 16) * SCALE)], fill="#6d7978", width=SCALE)

    glass = tones(size, ("#26373d", "#11191d", "#172328")).convert("RGBA")
    glass.putalpha(inner_edge)

    emitter_mask = Image.new("L", size)
    y = height - (12 if kind == "cartridge" else 17)
    ImageDraw.Draw(emitter_mask).line(
        [((width - 57) * SCALE, y * SCALE), ((width - 24) * SCALE, y * SCALE),
         ((width - 17) * SCALE, (y - 6) * SCALE)], fill=255, width=round(1.4 * SCALE))
    emission = covered("white", emitter_mask)
    return {"shadow": shadow, "housing-a": housing_a, "housing-b": housing_b,
            "rim": rim, "well": glass, "emission": emission}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", default=ROOT / "proof/references/conditioned.png", type=Path)
    parser.add_argument("--registration-rim", action="store_true", help="Write only the undecorated review rim for enlarged controls")
    args = parser.parse_args()
    if args.registration_rim:
        spec = SYSTEM["proof"]["cartridge"]
        rim = make_layers("cartridge", spec, args.sample, trim_detail=False)["rim"]
        target = ROOT / "refinement"
        target.mkdir(exist_ok=True)
        for density in (2, 3):
            size = (spec["width"] * density, spec["height"] * density)
            metadata = PngImagePlugin.PngInfo()
            metadata.add(b"sRGB", bytes([0]))
            rim.resize(size, Image.Resampling.LANCZOS).save(target / f"plain-rim@{density}x.png", optimize=True, pnginfo=metadata)
        return
    for kind, spec in SYSTEM["proof"].items():
        layers = make_layers(kind, spec, args.sample)
        target = ROOT / "proof" / kind
        target.mkdir(parents=True, exist_ok=True)
        for density in (2, 3):
            size = (spec["width"] * density, spec["height"] * density)
            for name in LAYERS:
                image = layers[name].resize(size, Image.Resampling.LANCZOS)
                if name == "emission":
                    image = covered("white", layers[name].getchannel("A").resize(size, Image.Resampling.LANCZOS))
                metadata = PngImagePlugin.PngInfo()
                metadata.add(b"sRGB", bytes([0]))
                image.save(target / f"{name}@{density}x.png", optimize=True, pnginfo=metadata)

    # File-protocol Explorer data stays mechanically identical to the canonical JSON tokens.
    (ROOT / "design-data.js").write_text(
        "/* Generated from design-system.json by forge/render_layers.py. */\n"
        "window.GenesisDesignSystem = " + json.dumps(SYSTEM, indent=2, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(f"Rendered {len(SYSTEM['proof'])} registered object families from {digest(args.sample)[:12]}.")


if __name__ == "__main__":
    main()
