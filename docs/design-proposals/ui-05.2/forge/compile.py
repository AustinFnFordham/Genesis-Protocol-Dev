"""Compile review-only palette templates and registered key planes using stdlib."""
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "forge" / "keys"
TOKENS = json.loads((ROOT / "theme-tokens.json").read_text(encoding="utf-8"))
BUILD = {
    "inset": {
        "shell": "M8 4H100L106 11V49L99 57H9L2 49V11Z",
        "rim": "M12 7H96L102 13V46L96 52H12L6 46V13Z",
        "well": "M18 9H90L96 15V44L90 50H18L12 44V15Z",
        "edge": "M8 45v-7M100 45v-7M11 16v5M97 16v5",
        "lamp": "M46 54h16",
    },
    "cartridge": {
        "shell": "M13 3H91L104 12V42L91 57H13L3 47V13Z",
        "rim": "M14 6H90L100 13V42L91 51H14L7 45V14Z",
        "well": "M19 9H88L95 16V43L88 50H19L13 43V16Z",
        "edge": "M12 49h11m62 0h10M18 6h73M8 19v18",
        "lamp": "M44 55h20",
    },
    "radial": {
        "shell": "M11 3H86L106 18V43L91 56H8L2 49V11Z",
        "rim": "M11 6H85L102 19V41L89 53H9L5 48V12Z",
        "well": "M16 8H83L96 19V40L86 50H15L11 45V14Z",
        "edge": "M8 15v13m0 9v8m91-22v15M15 53h24m32 0h14",
        "lamp": "M103 24v12",
    },
}
PLANES = ["shadow", "housing", "trim", "well", "emission"]
PALETTE = {**TOKENS["shared"], **{
    group: dict(zip(roles, TOKENS["palettes"]["default"][group], strict=True))
    for group, roles in TOKENS["roles"].items()
}}
SWATCHES = {
    "#626766": "material.hi", "#3b4344": "material.mid", "#242c2e": "material.base",
    "#171b1d": "material.deep", "#303a3c": "material.mid", "#171e1e": "material.deep",
    "#101619": "material.black", "#11181a": "material.black", "#191e20": "material.deep",
    "#202829": "material.base", "#363f40": "material.mid", "#3d4747": "material.mid",
    "#a49a83": "material.hi", "#666553": "material.mid", "#414640": "material.base",
    "#292f2e": "material.deep", "#0b1013": "reading.well", "#161e21": "reading.well",
    "#242b2a": "reading.field", "#c7b594": "metallic.hi", "#5b625b": "metallic.dark",
    "#292e2c": "material.deep", "#666456": "metallic.dark", "#aaa087": "metallic.mid",
    "#8c8270": "metallic.dark", "#8d8980": "metallic.mid", "#b4a68d": "metallic.mid",
    "#948c75": "metallic.dark", "#c4b697": "metallic.hi", "#a2d8db": "illumination.primary",
    "#000": "shadow.contact",
}
GRADIENT = """<defs><linearGradient id="machined" x2=".14" y2="1" gradientUnits="objectBoundingBox">
  <stop stop-color="{{material.hi}}"/><stop offset=".13" stop-color="{{material.mid}}"/>
  <stop offset=".29" stop-color="{{material.base}}"/><stop offset=".72" stop-color="{{material.deep}}"/>
  <stop offset="1" stop-color="{{material.black}}"/></linearGradient></defs>"""
WELL = """<defs><linearGradient id="seat" x2=".18" y2="1" gradientUnits="objectBoundingBox">
  <stop stop-color="{{reading.well}}"/><stop offset=".48" stop-color="{{reading.well}}"/>
  <stop offset="1" stop-color="{{reading.field}}"/></linearGradient></defs>"""


def svg(content):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 60">' + content + '</svg>'


def templates(shape):
    shell, rim, well, edge, lamp = (shape[k] for k in ["shell", "rim", "well", "edge", "lamp"])
    return {
        "shadow": svg(f'<path d="{shell}" transform="translate(0 2)" fill="{{{{shadow.contact}}}}" opacity=".81"/>'),
        "housing": svg(GRADIENT + f'<path d="{shell}" fill="url(#machined)" stroke="{{{{shadow.contact}}}}" stroke-width="1.5"/>'),
        "trim": svg(
            f'<path d="{rim}" fill="none" stroke="{{{{metallic.mid}}}}" stroke-width=".8"/>'
            f'<path d="{edge}" fill="none" stroke="{{{{metallic.hi}}}}" stroke-width=".8" opacity=".72"/>'
            '<path d="M22 5h35m4 0h11" stroke="#fff" opacity=".21" stroke-width=".55"/>'
        ),
        "well": svg(WELL + f'<path d="{well}" fill="url(#seat)" stroke="{{{{material.black}}}}" stroke-width="1.6"/>'
                    + f'<path d="{well}" fill="none" stroke="{{{{decoration.line}}}}" stroke-width=".55"/>'),
        "emission": svg(f'<path d="{lamp}" stroke="{{{{illumination.secondary}}}}" stroke-width="3.1" opacity=".24"/>'
                        f'<path d="{lamp}" stroke="{{{{illumination.secondary}}}}" stroke-width="1.3" stroke-linecap="round"/>'),
    }


def resolve(template):
    def value(match):
        group, name = match[1].split(".")
        return PALETTE[group][name]
    return re.sub(r"\{\{([a-z.]+)\}\}", value, template)


def digest(data):
    return sha256(data).hexdigest()


def main():
    key_templates = {key: templates(shape) for key, shape in BUILD.items()}
    OUT.mkdir(parents=True, exist_ok=True)
    keys = {}
    for key, layers in key_templates.items():
        exports = {}
        for plane, template in layers.items():
            path = OUT / f"{key}-{plane}.svg"
            data = (resolve(template) + "\n").encode()
            path.write_bytes(data)
            exports[plane] = {"path": path.relative_to(ROOT).as_posix(), "sha256": digest(data)}
        keys[key] = exports

    source = ROOT.parent / "ui-03" / "assets" / "core-facet"
    core_templates, core_provenance = {}, {}
    swatch = re.compile("|".join(sorted(SWATCHES, key=len, reverse=True)), re.I)
    for plane in ["base", "ceramic", "emission", "housing", "shadow", "sockets", "trim", "well"]:
        path = source / f"{plane}.svg"
        old = path.read_text(encoding="utf-8").encode()
        template = swatch.sub(lambda match: "{{" + SWATCHES[match[0].lower()] + "}}", old.decode())
        core_templates[plane] = template
        core_provenance[plane] = {"path": "../" + path.relative_to(ROOT.parent).as_posix(), "sha256": digest(old)}
    manifest = {
        "version": "0.1", "status": "candidate", "viewBox": [0, 0, 108, 60],
        "layerOrder": PLANES, "protectedPlane": [16, 9, 75, 41],
        "touchMinimumCssPx": 44, "artOnlyMirroredOnRight": True,
        "keyProvenance": "Original procedural SVG. Facet vocabulary follows UI-03 Core; no path copied.",
        "keyDerivatives": keys, "readOnlyCoreSources": core_provenance,
        "sha256Basis": "UTF-8 with LF line endings",
        "selectedForComposition": "radial", "paletteSource": "theme-tokens.json",
    }
    (ROOT / "forge" / "manifest.json").write_bytes((json.dumps(manifest, indent=2) + "\n").encode())
    browser = {"tokens": TOKENS, "keys": key_templates, "core": core_templates}
    (ROOT / "theme-data.js").write_bytes(("// Generated by forge/compile.py\nwindow.GenesisConsoleArt = "
                                          + json.dumps(browser, ensure_ascii=False, separators=(",", ":")) + ";\n").encode())


if __name__ == "__main__":
    main()
