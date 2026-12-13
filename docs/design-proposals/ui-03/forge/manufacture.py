"""Manufacture registered UI-03 vector planes with the existing ceramic coupon."""
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
COUPON = ROOT.parent / "ui-01/proof/references/conditioned.png"
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
DEFS = """
<linearGradient id="metal" x2=".22" y2="1">
 <stop stop-color="#626766"/><stop offset=".22" stop-color="#3b4344"/>
 <stop offset=".54" stop-color="#242c2e"/><stop offset=".88" stop-color="#171b1d"/>
 <stop offset="1" stop-color="#303a3c"/>
</linearGradient>
<linearGradient id="ceramic" x2=".24" y2="1">
 <stop stop-color="#a49a83"/><stop offset=".31" stop-color="#666553"/>
 <stop offset=".64" stop-color="#414640"/><stop offset="1" stop-color="#292f2e"/>
</linearGradient>
<linearGradient id="well" x2=".2" y2="1">
 <stop stop-color="#0b1013"/><stop offset=".68" stop-color="#161e21"/>
 <stop offset="1" stop-color="#242b2a"/>
</linearGradient>
<linearGradient id="lip" x2=".2" y2="1">
 <stop stop-color="#c7b594"/><stop offset=".44" stop-color="#5b625b"/>
 <stop offset=".76" stop-color="#292e2c"/><stop offset="1" stop-color="#666456"/>
</linearGradient>
<radialGradient id="shadow">
 <stop stop-color="#000" stop-opacity=".85"/><stop offset=".68" stop-color="#000" stop-opacity=".5"/>
 <stop offset="1" stop-color="#000" stop-opacity="0"/>
</radialGradient>
"""


def rect(x, y, w, h, r, fill="none", stroke="none", weight=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{weight}"/>'


def circle(x, y, r, fill="none", stroke="none", weight=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{weight}"/>'


def path(d, fill="none", stroke="none", weight=1):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{weight}" stroke-linecap="round" stroke-linejoin="round"/>'


def polygon(cx, cy, rx, ry, sides, phase=-90):
    points = []
    for i in range(sides):
        angle = (phase + 360 * i / sides) * pi / 180
        points.append(f"{cx + rx * cos(angle):.2f} {cy + ry * sin(angle):.2f}")
    return "M" + "L".join(points) + "Z"


def scaled(mark, cx, cy, factor):
    return f'<g transform="translate({cx} {cy}) scale({factor}) translate({-cx} {-cy})">{mark}</g>'


def coupon_texture():
    with Image.open(COUPON) as source:
        tile = source.convert("L").crop((250, 126, 506, 254)).resize((224, 112))
    baseline = tile.filter(ImageFilter.GaussianBlur(4))
    texture = Image.new("RGBA", tile.size)
    pixels = []
    for value, local in zip(tile.tobytes(), baseline.tobytes()):
        ink = 230 if value > local else 6
        pixels.append((ink, ink, ink, min(80, abs(value - local) * 5)))
    texture.putdata(pixels)
    buffer = BytesIO()
    texture.save(buffer, format="PNG", optimize=True)
    return b64encode(buffer.getvalue()).decode("ascii")


def ceramic_texture(face, hole):
    return (
        '<defs><mask id="grain"><g fill="white">' + face + '</g><g fill="black">' + hole +
        '</g></mask></defs><image x="0" y="0" width="100%" height="100%" preserveAspectRatio="none" '
        'mask="url(#grain)" href="data:image/png;base64,' + TEXTURE + '"/>'
    )


def exclude(contents, width, height, window):
    mask = f'<defs><mask id="exclusion"><rect width="{width}" height="{height}" fill="white"/>{window}</mask></defs>'
    return mask + '<g mask="url(#exclusion)">' + contents + '</g>'


def shadow(w, h, depth):
    return f'<ellipse cx="{w / 2}" cy="{h - depth}" rx="{w * .48}" ry="{depth}" fill="url(#shadow)"/>'


def bolts(points, r):
    return "".join(
        circle(x, y, r, "#11181a", "#8c8270", .7) +
        path(f"M{x-r*.49} {y+r*.32}l{r*.98} {-r*.64}", stroke="#8d8980", weight=.6)
        for x, y in points
    )


def core(obj):
    shape = obj["shape"]
    tone = CATALOG["tone"][obj["tone"]]
    cx, cy = 84, 83
    if shape == "orbit":
        def face(fill, stroke="none", weight=1):
            return circle(cx, cy, 74, fill, stroke, weight)
        garnish = circle(cx, cy, 64, stroke="#99947d", weight=.65)
        joints = [(40, 39), (128, 39), (40, 127), (128, 127)]
        emission = path("M57 27A62 62 0 0 1 111 27 M76 143l8 4 8-4", stroke=tone, weight=2.5)
    elif shape == "facet":
        contour = "M60 8H108L149 32 161 61V105L149 135 108 158H60L19 135 7 105V61L19 32Z"
        def face(fill, stroke="none", weight=1):
            return path(contour, fill, stroke, weight)
        garnish = path("M22 63l12-27 29-17h42l29 17 12 27m0 40-12 27-29 17H63l-29-17-12-27",
                       stroke="#aaa087", weight=.8)
        joints = [(35, 44), (133, 44), (35, 122), (133, 122)]
        emission = path("M65 19h38 M21 74v18 M147 74v18 M78 143h12", stroke=tone, weight=2.3)
    else:
        contour = (
            "M25 23h26l9 8a60 60 0 0 1 48 0l9-8h26l14 17v21l-8 8v29l8 8v21l-14 17h-26l-9-8"
            "a60 60 0 0 1-48 0l-9 8H25l-14-17v-21l8-8V69l-8-8V40Z"
        )
        def face(fill, stroke="none", weight=1):
            return path(contour, fill, stroke, weight)
        garnish = path("M26 34h21l8 8-25 31v21l25 32-8 8H26l-6-9v-15l8-10V67l-8-10V43Z",
                       "url(#metal)", "#85806c", 1)
        garnish += f'<g transform="translate(168 0) scale(-1 1)">{garnish}</g>'
        joints = [(33, 46), (135, 46), (33, 121), (135, 121)]
        emission = path("M33 68l-5 9v12l5 9m102-30 5 9v12l-5 9 M76 34h16", stroke=tone, weight=2.3)

    collar = scaled(face("url(#ceramic)", "#c4b697", 1.1), cx, cy, .886)
    grain = ceramic_texture(scaled(face("white"), cx, cy, .873), circle(cx, cy, 54, "black"))
    accents = '<g opacity=".52">' + "".join(
        f'<g transform="rotate({angle} {cx} {cy})">' +
        path("M82 28h4 M80 31h8", stroke="#b4a68d", weight=.65) + '</g>'
        for angle in (0, 30, 60, 120, 150, 180, 210, 240, 300, 330)
    ) + '</g>'
    sockets = "".join(rect(x, 92, 10, 5, 1.4, "#191e20", "#948c75", .65) for x in (23, 135))
    return {
        "shadow": shadow(168, 168, 15),
        "base": f'<g transform="translate(0 4)">{face("#101619", "#363f40")}</g>',
        "housing": face("url(#metal)", "url(#lip)", 1.35),
        "ceramic": collar,
        "material-b": grain,
        "trim": garnish + bolts(joints, 3) + accents,
        "well": circle(cx, cy, 52.5, "#202829", "#171e1e", 2)
        + circle(cx, cy, 49, "url(#well)", "url(#lip)", 1.15)
        + circle(cx, cy, 46.5, stroke="#3d4747", weight=.55),
        "sockets": sockets,
        "emission": emission,
    }


def token(obj):
    style = obj["shape"]
    tone = CATALOG["tone"][obj["tone"]]
    cx, cy = 32, 30
    contours = {
        "ally": "M17 7h30l10 10v26L47 53H17L7 43V17Z",
        "hostile": "M15 8h34l9 12-5 22-21 14-21-14-5-22Z",
        "neutral": polygon(cx, cy, 27, 24, 6, 0),
    }
    def face(fill, stroke="none", weight=1):
        if style == "player":
            return circle(cx, cy, 25, fill, stroke, weight)
        return path(contours[style], fill, stroke, weight)

    collar = scaled(face("url(#ceramic)", "#aaa48b", .8), cx, cy, .84)
    faction_marks = {
        "player": "M23 12a19 19 0 0 1 18 0 M23 48a19 19 0 0 0 18 0",
        "ally": "M12 21v-4l7-6h4m18 0h4l7 6v4",
        "hostile": "M15 17l5-5h24l5 5",
        "neutral": "M10 31l11-18h22l11 18",
    }
    condition_clearance = circle(47, 47, 9, "black")
    return {
        "shadow": shadow(64, 64, 10),
        "base": f'<g transform="translate(0 3)">{face("#101719", "#64706a", 1.1)}</g>',
        "housing": face("url(#metal)", "url(#lip)", 1.2),
        "ceramic": collar,
        "material-b": ceramic_texture(scaled(face("white"), cx, cy, .82), circle(cx, cy, 17, "black")),
        "identity-socket": circle(cx, cy, 17.4, "url(#well)", "#a9aea2", 1)
        + circle(cx, cy, 15.1, stroke="#485352", weight=.65),
        "faction": exclude(path(faction_marks[style], stroke=tone, weight=1.25), 64, 64, condition_clearance),
        "selection": circle(cx, cy, 28.4, stroke="#c3eeeb", weight=1.3)
        + path("M28 2l4 4 4-4", stroke="#f0e8d9", weight=1.35),
        "status": exclude(path("M12 44a26 26 0 0 0 22 12m3 0a26 26 0 0 0 15-9", stroke="#a4d3a6", weight=1.7),
                          64, 64, condition_clearance),
        "condition-socket": circle(47, 47, 8, "#131d1c", "#a4d3a6", 1.1),
        "targeting": path("M1 17V9h8m46 0h8v8M1 43v8h8m46 0h8v-8", stroke="#f4d4b0", weight=1.6),
        "nameplate": rect(22, 56, 20, 4, 1, "#1b2528", "#899792", .7),
        "emission": exclude(path(faction_marks[style], stroke=tone, weight=2.15), 64, 64, condition_clearance),
    }


SIGNALS = {
    "arc": ("M10 48V26L36 8l26 18v22l-8 8v-25L36 19 18 31v25Z", "M15 33v-5l21-15 21 15v5"),
    "fracture": ("M26 8l-9 19 12-4-9 21 16-8-2 27 17-31-11 3 9-24-12 6 1-9Z", "M26 16l-6 11m26 12L36 56"),
    "caliper": ("M29 10H16L8 18v13h8V22l5-5h8Zm14 0h13l8 8v13h-8v-9l-5-5h-8ZM8 41v13l8 8h13v-7h-8l-5-5v-9Zm56 0v13l-8 8H43v-7h8l5-5v-9Z", "M13 26v-6l5-6h6m35 12v-6l-5-6h-6"),
    "burst": ("m36 6 6 15 15-6-6 15 15 6-15 6 6 15-15-6-6 15-6-15-15 6 6-15-15-6 15-6-6-15 15 6Z", "m12 36 11-4m13-20 5 12m19 12-11 5"),
    "barrier": ("M13 15h11v42H13L7 50V22ZM48 15h11l6 7v28l-6 7H48Z", "M12 28v16m48-16v16"),
    "seal": ("M16 11h40l9 12v27l-9 11H16L7 50V23Z", "M19 16h34m-34 40h34"),
    "siphon": ("M20 12h31l10 9v13h-8V25l-6-6H24l-5 6v9h-8V21Zm-9 27h8v10l5 5h7v8H20l-9-9Zm50 0v14l-10 9H41v-8h6l6-5V39Z", "M24 16h24m8 27v7l-7 7"),
    "notch": ("M9 12h16l11 18 11-18h16L48 36l15 24H47L36 42 25 60H9l15-24Z", "M17 16h6l8 13m24-13h-6l-8 13"),
}


def signal(obj):
    contour, light = SIGNALS[obj["shape"]]
    tone = CATALOG["tone"][obj["tone"]]
    cx = cy = 36
    clear = path(polygon(cx, cy, 15, 15, 8, -112.5), "black")
    return {
        "shadow": shadow(72, 72, 14),
        "housing": path(contour, "url(#metal)", "url(#lip)", 1.1),
        "trim": exclude(scaled(path(contour, stroke="#6b6c60", weight=.7), cx, cy, .95), 72, 72, clear),
        "well": polygon_well(cx, cy, 15, 15, 8),
        "emission": exclude(path(light, stroke=tone, weight=1.9), 72, 72, clear),
    }


def polygon_well(cx, cy, rx, ry, sides):
    return path(polygon(cx, cy, rx, ry, sides, -112.5), "url(#well)", "#88978f", .85)


def custom(obj):
    w, h = obj["width"], obj["height"]
    tone = CATALOG["tone"][obj["tone"]]
    k = obj["shape"]
    if k == "ring":
        return {
            "housing": circle(28, 28, 23, stroke="#789593", weight=2),
            "trim": path("M23 6l5 6 5-6m-10 44 5-6 5 6", "#162326", "#bfe5dc", 1.2),
            "emission": path("M10 17a22 22 0 0 0 0 22m36-22a22 22 0 0 1 0 22", stroke=tone, weight=1.6),
        }
    if k == "target":
        marks = "M3 16V4h13m24 0h13v12M3 40v12h13m24 0h13V40"
        return {
            "housing": path(marks, stroke="#20292b", weight=5),
            "trim": path(marks, stroke="#e7cba6", weight=2),
            "emission": path("M3 7v-3h4m43 0h3v3M3 49v3h4m43 0h3v-3", stroke=tone, weight=1),
        }
    recipes = {
        "marker": ("M12 9h32l8 12-4 16-20 14L8 37 4 21Z", "M14 15h28l6 7", (14, 13, 28, 27, 8)),
        "gauge": ("M5 16 21 5h132l18 11v27l-10 10H14L5 43Z", "M17 17l7-6h125l10 6",
                  (17, 16, 142, 27, 5)),
        "socket": (polygon(28, 27, 24, 23, 8, -112.5), "M18 11h20l7 7", (14, 13, 28, 28, 9)),
        "initiative": ("M5 18 16 8h36l11 10v21l-12 9H17L5 39Z", "M15 18l4-4h30l4 4", (15, 16, 38, 25, 5)),
        "condition": ("M27 5 49 17v22L27 50 5 39V17Z", "M10 21l17-9 17 9", (14, 15, 26, 25, 7)),
        "die": (polygon(56, 55, 50, 48, 6), "M34 37l22-23 22 23m-39 43 17 15 17-15", (32, 32, 48, 43, 5)),
        "cradle": ("M8 21l18-12 28 8h46l28-8 18 12v42l-21 14-25-7H54l-25 7L8 63Z",
                   "M16 26l11-8 24 8m52 0 24-8 11 8", (40, 22, 74, 41, 12)),
        "ability": ("M13 17 26 6h38l13 11v47L45 92 13 64Z", "M20 22l9-9h32l9 9", (22, 24, 46, 44, 10)),
        "spine": ("M5 29 20 14h27l12 9h141l13-9h28l14 15v27l-14 15h-28l-13-9H59l-12 9H20L5 56Z",
                  "M14 30l11-9h19l12 9h148l10-9h20l12 9", (32, 27, 196, 32, 5)),
        "combo-seal": ("M39 9h42l28 20v53l-28 21H39L11 82V29Z", "M21 34l22-17h34l22 17",
                       (30, 30, 60, 52, 11)),
        "encounter": ("M4 27 25 8h207l51 27 5 18-5 25-31 23H25L4 84Z",
                      "M16 34l14-15h196l43 24", (49, 23, 198, 65, 6)),
        "resolution": ("M7 22 30 13h232l23 9v57l-26 12h-83l-18 12h-24l-18-12H33L7 79Z",
                       "M23 29l10-5h226l10 5m-153 57 18 10h24l18-10", (45, 30, 202, 48, 6)),
    }
    outline, light, slot = recipes[k]
    cx, cy = w / 2, h / 2
    detail = ""
    if k == "die":
        detail = path("M56 7v7L34 37 18 44l-5-15m86 0-5 15-16-7M13 79l26 1 17 15v8m43-24-26 1",
                      stroke="#b3a583", weight=1.1)
        detail += path("M18 44l21 36m55-36L73 80", stroke="#666e64", weight=1.4)
    if k == "cradle":
        detail = path("M19 29v28l13 10m103-38v28l-13 10", stroke="#aaa08a", weight=2)
    if k in ("spine", "encounter", "resolution"):
        detail = bolts([(23, cy), (w - 23, cy)], 3)
    no_trim = rect(*slot, "black")
    return {
        "shadow": shadow(w, h, h * .12),
        "base": f'<g transform="translate(0 3)">{path(outline, "#141a1c", "#495650")}</g>',
        "housing": path(outline, "url(#metal)", "url(#lip)", 1.3),
        "trim": exclude(scaled(path(outline, "url(#ceramic)", "#62675b", .9), cx, cy, .9) + detail, w, h, no_trim),
        "well": rect(*slot, "url(#well)", "#7c8376", .9),
        "emission": exclude(path(light, stroke=tone, weight=1.95), w, h, no_trim),
    }


def registration(obj):
    w, h = obj["width"], obj["height"]
    batch, key = obj["batch"], obj["key"]
    anchor = [w / 2, h / 2]
    native = ["glyph", "label"]
    sockets = []
    if batch == "core":
        box = [41, 52, 86, 62]
        anchor = [84, 83]
        sockets = [[23, 92, 10, 5], [135, 92, 10, 5]]
    elif batch == "tactical":
        box = [19, 17, 26, 26]
        anchor = [32, 30]
        native = ["identity-glyph", "nameplate-label", "condition-glyph"]
        sockets = [[39, 39, 16, 16]]
    elif batch == "feedback":
        box = [24, 24, 24, 24]
        native = ["glyph", "external-label"]
    elif key == "die":
        box = [32, 31, 48, 45]
        native = ["roll-value"]
    elif key == "initiative":
        box = [19, 16, 30, 25]
        native = ["initiative-value"]
    elif key in ("spatial-marker", "resource-socket", "condition"):
        box = [w / 2 - 11.5, h / 2 - 11.5, 23, 23]
    elif key == "resource-gauge":
        box = [25, 19, 126, 21]
        native = ["reserve-count", "reserve-ticks", "label"]
    elif key in ("encounter", "resolution"):
        box = [60, 33, 170, 41]
    elif key == "combo-spine":
        box = [42, 28, 176, 31]
        native = ["label", "ordered-step-marks"]
    elif key in ("selection-ring", "target-brackets"):
        box = None
        native = ["external-label"]
    else:
        box = [w * .30, h * .31, w * .40, h * .34]
    return {
        "anchor": anchor, "protectedWell": box, "optionalSockets": sockets,
        "native": native, "decorativeExclusion": "Protect native glyph and label ink in the well. Move long or enlarged labels to the external reading plane.",
        "touchMinimumCssPx": 44 if batch in ("core", "tactical", "instruments") else None,
        "fit": "uniform-contain",
    }


def write_json(pathname, data):
    pathname.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


TEXTURE = coupon_texture()
MANUFACTURERS = {"core": core, "tactical": token, "feedback": signal}
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
rows = []
for obj in CATALOG["objects"]:
    key, batch = obj["key"], obj["batch"]
    w, h = obj["width"], obj["height"]
    planes = MANUFACTURERS.get(batch, custom)(obj)
    output = OUT / key
    output.mkdir(exist_ok=True)
    layers = []
    for layer, contents in planes.items():
        name = f"{layer}.svg"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
               f'viewBox="0 0 {w} {h}"><defs>{DEFS}</defs>{contents}</svg>\n')
        (output / name).write_text(svg, encoding="utf-8", newline="\n")
        layers.append({"name": layer, "path": f"assets/{key}/{name}", "sha256": sha256(svg.encode()).hexdigest()})
    rows.append({
        **obj, "variant": key, "status": "candidate", "referenceCssPx": [w, h],
        "registration": registration(obj), "layers": layers,
        "provenance": {
            "recipe": "forge/manufacture.py",
            "registration": "../ui-01/button-registration.md",
            "materialSource": "../ui-01/proof/references/conditioned.png" if "material-b" in planes else None,
            "materialSourceSha256": sha256(COUPON.read_bytes()).hexdigest() if "material-b" in planes else None,
        },
    })

manifest = {
    "$schema": "./asset-manifest.schema.json", "version": "0.4.0",
    "designSystem": CATALOG["designSystem"], "status": "candidate",
    "source": {"catalog": "catalog.json", "recipe": "forge/manufacture.py"},
    "objects": rows,
}
write_json(ROOT / "asset-manifest.json", manifest)
data = {**CATALOG, "objects": rows}
(ROOT / "catalog-data.js").write_text("window.genesisObjects = " + json.dumps(data, ensure_ascii=False) + ";\n",
                                      encoding="utf-8", newline="\n")
