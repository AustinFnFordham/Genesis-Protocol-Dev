"""Manufacture the UI-02 static review pack using the existing UI-01 renderer."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, PngImagePlugin

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT.parent
UI01 = DESIGN / "ui-01"
sys.path.insert(0, str(UI01 / "forge"))
from render_layers import SCALE, covered, material_detail, rgba_mask, silhouette, tones

CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
SAMPLE = UI01 / "proof/references/conditioned.png"
PARTS = ("shadow", "housing", "well", "trim", "emission")
TONES = {
    "secondary": ("#526269", "#243239", "#34454a"),
    "tertiary": ("#2b3b41", "#141e23", "#202d33"),
    "icon": ("#53676d", "#27343a", "#3c535a"),
    "close": ("#4d6064", "#2a383e", "#34474d"),
    "expand": ("#52656b", "#28353a", "#3b4d53"),
    "toggle": ("#4d6267", "#222f35", "#384b51"),
    "modal": ("#677573", "#222e33", "#38474c"),
    "confirmation": ("#6f6959", "#272c2f", "#47483f"),
    "tooltip": ("#46595e", "#202d31", "#30434a"),
    "notification": ("#576a6b", "#222f34", "#39484a"),
    "status": ("#4c646a", "#1f2c32", "#33494f"),
}


def ordered_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def source_record(path, mime="image/png"):
    return {"path": path.relative_to(DESIGN).as_posix(), "mime": mime,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def outline(component, inset):
    width, height = component["width"], component["height"]
    key = component["key"]
    if component.get("reuse"):
        return silhouette(component["reuse"], width, height, inset)

    l, t, r, b = inset, inset, width - inset, height - inset - 3
    cut = 12 if component["kind"] == "overlay" else 8
    if key == "secondary":
        return [(l,t+cut),(l+cut,t),(r-3,t),(r,t+3),(r,b-cut),(r-cut,b),(l,b)]
    if key == "tertiary":
        return [(l,t+8),(l+8,t),(r,t),(r,b-4),(r-4,b),(l,b)]
    if key == "close":
        return [(l,t+9),(l+9,t),(r,t),(r,b-9),(r-9,b),(l,b)]
    if key == "expand":
        return [(l,t),(r,t),(r,b-8),(r-8,b),(l+8,b),(l,b-8)]
    if key == "toggle":
        return [(l,t+8),(l+8,t),(r-12,t),(r,t+12),(r,b-12),(r-12,b),(l+8,b),(l,b-8)]
    if key == "modal":
        return [(l,t+12),(l+12,t),(r-12,t),(r,t+12),(r,b-9),(r-9,b),
                (l+9,b),(l,b-9)]
    if key == "confirmation":
        return [(l,t+12),(l+12,t),(r-6,t),(r,t+6),(r,b-6),(r-6,b),
                (l+12,b),(l,b-12)]
    if key == "tooltip":
        heel = min(32 + inset, width / 3)
        foot = height - inset - 9
        return [(l,t+6),(l+6,t),(r-6,t),(r,t+6),(r,foot-6),(r-6,foot),
                (heel+7,foot),(heel,foot+6),(heel-3,foot),(l,foot),(l,t+6)]
    if key == "notification":
        return [(l,t+12),(l+12,t),(r,t),(r,b-8),(r-8,b),(l,b)]
    if key == "status":
        return [(l,t+8),(l+8,t),(r-12,t),(r,t+12),(r,b-4),(r-4,b),(l,b)]
    return [(l,t+cut),(l+cut,t),(r-cut,t),(r,t+cut),(r,b-cut),(r-cut,b),(l+cut,b),(l,b-cut)]


def line(draw, points, color, width=1):
    draw.line([(round(x*SCALE),round(y*SCALE)) for x,y in points], fill=color, width=round(width*SCALE))


def alpha_layer(size, polygon):
    return rgba_mask(size, polygon)


def candidate_layers(component):
    width, height = component["width"], component["height"]
    key = component["key"]
    size = width * SCALE, height * SCALE
    small = component["layout"] == "icon"
    outer = alpha_layer(size, outline(component, 3))
    bevel = alpha_layer(size, outline(component, 4.25))
    inset = 9 if component["kind"] == "overlay" else 6.5
    recess = alpha_layer(size, outline(component, inset))
    inner = alpha_layer(size, outline(component, inset + 1.25))
    if key == "icon":
        inner = Image.new("L", size)
        ImageDraw.Draw(inner).ellipse((10*SCALE,7*SCALE,(width-10)*SCALE,(height-10)*SCALE),fill=255)

    shifted = Image.new("L", size)
    shifted.paste(outer, (0,2*SCALE))
    shadow_strength = .25 if key in {"tertiary","tooltip","status"} else .67
    shadow = covered("#05090b", shifted.filter(ImageFilter.GaussianBlur(SCALE)).point(lambda n: round(n*shadow_strength)))

    graphite = tones(size, TONES[key])
    if component["finish"] == "B":
        detail = material_detail(SAMPLE, size)
        texture = Image.merge("RGB", tuple(ImageChops.add(channel, detail, offset=-128) for channel in graphite.split()))
        graphite = Image.composite(texture, graphite, ImageChops.subtract(outer, inner))
    housing = graphite.convert("RGBA")
    housing.putalpha(outer)

    read = ("#293b41", "#121d22", "#1d2a30") if not small else ("#32454b", "#172328", "#263a42")
    well = tones(size, read).convert("RGBA")
    well.putalpha(inner)

    trim = Image.new("RGBA", size)
    treatment = (.38 if key == "tertiary" else .65)
    trim.alpha_composite(covered("#a9b1a5", ImageChops.subtract(outer, bevel).point(lambda n: round(n*treatment))))
    if key not in {"tertiary","tooltip"}:
        trim.alpha_composite(covered("#71898b", ImageChops.subtract(recess, inner).point(lambda n: round(n*.64))))
    d = ImageDraw.Draw(trim)
    if key == "modal":
        line(d, [(26,7),(width-31,7),(width-25,10)], "#9b8e73")
        line(d, [(24,height-12),(63,height-12)], "#89785e")
    elif key == "confirmation":
        line(d, [(8,25),(8,51)], "#987957", 2)
        line(d, [(23,8),(51,8)], "#aa9573")
    elif key == "notification":
        line(d, [(15,16),(15,height-16)], "#80735f")
    elif key == "expand":
        line(d, [(20,height-8),(33,height-8)], "#789194")
    elif key in {"tertiary","status"}:
        line(d, [(14,height-10),(49,height-10)], "#71898b")
    elif key == "close":
        line(d, [(width-8,12),(width-8,26)], "#7c9193")
    elif key == "icon":
        line(d, [(17,height-9),(31,height-9)], "#667d80")

    mask = Image.new("L", size)
    emitter_y = height - (15 if key == "tooltip" else 9 if small else 10)
    if key == "confirmation":
        points = [(14,23),(14,48),(12,52)]
    elif small:
        points = [(width-21,emitter_y),(width-14,emitter_y)]
    else:
        points = [(width-58,emitter_y),(width-25,emitter_y),(width-20,emitter_y-3)]
    line(ImageDraw.Draw(mask), points, 255, 1.2)
    return {"shadow": shadow,"housing": housing,"well": well,"trim": trim,"emission": covered("white", mask)}


def export(component):
    target = ROOT / "assets" / component["key"]
    target.mkdir(parents=True, exist_ok=True)
    for part, image in candidate_layers(component).items():
        for density in (2,3):
            size = component["width"]*density, component["height"]*density
            rendered = image.resize(size, Image.Resampling.LANCZOS)
            if part == "emission":
                rendered = covered("white", image.getchannel("A").resize(size, Image.Resampling.LANCZOS))
            metadata = PngImagePlugin.PngInfo()
            metadata.add(b"sRGB", bytes([0]))
            rendered.save(target / f"{part}@{density}x.png", optimize=True, pnginfo=metadata)


def art_path(component, part, density):
    inherited = component.get("reuse")
    if inherited:
        actual = {"housing":"housing-b","trim":"rim"}.get(part, part)
        return UI01 / "proof" / inherited / f"{actual}@{density}x.png"
    return ROOT / "assets" / component["key"] / f"{part}@{density}x.png"


def make_schema():
    schema = json.loads((UI01 / "asset-manifest.schema.json").read_text(encoding="utf-8"))
    schema["title"] = "Genesis UI-02 static collection manifest"
    props = schema["properties"]
    props["schemaVersion"] = {"const":"0.3.0"}
    props["geometry"]["properties"]["shape"] = {"enum":[item["shape"].lower().replace(" ","-") for item in CATALOG["components"]]}
    props["batch"] = {"enum":["A","B","C","D"]}
    props["illumination"] = {"type":"object","additionalProperties":False,"properties":{
        "defaultTreatment":{"enum":[item["id"] for item in CATALOG["illumination"]["treatments"]]},
        "budget":{"const":"one-focal-cue"},"maskLayer":{"const":"emission"}},
        "required":["defaultTreatment","budget","maskLayer"]}
    props["readingInsetsPt"] = {"type":"array","minItems":4,"maxItems":4,"items":{"type":"number","minimum":0}}
    props["registrationRevision"] = {"const":"UI-01.1"}
    schema["required"].extend(["batch","illumination","readingInsetsPt","registrationRevision"])
    return schema


def make_manifest(component):
    key = component["key"]
    w, h = component["width"], component["height"]
    button = component["kind"] == "control"
    top, right, bottom, left = component["slices"]
    layers = []
    for index, part in enumerate(PARTS):
        variants = [{"density":d,"widthPx":w*d,"heightPx":h*d,"file":source_record(art_path(component,part,d))} for d in (2,3)]
        record = {
            "id":part,"role":{"trim":"frame","well":"frame"}.get(part,part),
            "kind":"raster","z":index*10,"anchor":"center","optional":part in {"shadow","emission"},
            "source":variants[-1]["file"],"variants":variants
        }
        if part == "emission":
            record["maskChannel"] = "alpha"
        layers.append(record)
    anchors = {"center":{"x":.5,"y":.5},"label":{"x":.5,"y":.44},"identity":{"x":.20,"y":.44},
               "status":{"x":.74,"y":.50},"detail":{"x":.26,"y":.60},"dismiss":{"x":.85,"y":.22}}
    pairs = [("identity","glyph"),("label","label"),("status","state")]
    if not button:
        pairs += [("detail","description")]
    if component["layout"] in {"inspection","dialog","confirmation"}:
        pairs += [("dismiss","glyph")]
    for index,(name,_) in enumerate(pairs):
        layers.append({"id":name,"role":"content","kind":"native","z":55+index*5,"anchor":name,
                       "optional":name!="label","slot":name})
    layers += [
        {"id":"state-frame","role":"status","kind":"native","z":90,"anchor":"status","optional":True,"slot":"status"},
        {"id":"hit-plane","role":"input","kind":"native","z":100,"anchor":"center","optional":not button}
    ]
    lineage = {
        "method":"mixed" if component["finish"] == "B" else "authored","recipeId":"ui-02-static-collection",
        "recipeVersion":"1.0.0","sourceRefs":["ui-02/catalog.json","ui-02/forge/manufacture.py","ui-01/forge/render_layers.py"]
    }
    if component["finish"] == "B":
        lineage["runRecord"] = source_record(UI01 / "proof/run-record.json","application/json")
        lineage["sourceRefs"].append("ui-01/proof/references/conditioned.png")
    if component.get("reuse"):
        lineage["sourceRefs"].append("ui-01/manifests/"+component["reuse"]+"-b.json")
        if key == "primary":
            lineage["sourceRefs"] += ["ui-01/refinement/plain-rim@2x.png","ui-01/refinement/plain-rim@3x.png"]
    return {
        "schemaVersion":"0.3.0","id":component["id"],"revision":"0.2.0","status":"candidate",
        "designSystemVersion":CATALOG["designSystem"],"specRevision":"1.0.0","registrationRevision":CATALOG["priorRegistration"],
        "batch":component["batch"],"candidate":"b-ceramic-detail" if component["finish"]=="B" else "a-procedural",
        "materials":["ui.material."+material for material in component["materials"]],
        "bounds":{"widthPt":w,"heightPt":h,"hitWidthPt":w if button else 0,"hitHeightPt":h if button else 0},
        "geometry":{"shape":component["shape"].lower().replace(" ","-"),"outlinePt":[list(point) for point in outline(component,3)],
                    "touchOwner":"component" if button else "children","safeContentInsetsPt":min(component["insets"])},
        "readingInsetsPt":component["insets"],
        "scaling":{"mode":"nine-slice","densities":[2,3],"sliceInsetsPt":dict(top=top,right=right,bottom=bottom,left=left)},
        "anchors":anchors,"layers":layers,"slots":[{"id":name,"kind":kind,"anchor":name,"dynamic":True} for name,kind in pairs],
        "stateOverlays":["default","pressed","focused","selected","disabled","pending","confirmed","warning","destructive"] if button
        else ["default","focused","pending","confirmed","warning"] + (["destructive"] if key=="confirmation" else []),
        "illumination":{"defaultTreatment":component["treatment"],"budget":"one-focal-cue","maskLayer":"emission"},
        "exportConvention":"srgb-straight-alpha","fallback":{"mode":"native","description":"Use the same native slots and target over a full opaque reading surface."},
        "lineage":lineage
    }


def verify(component, record):
    w,h = component["width"],component["height"]
    t,r,b,l = component["slices"]
    assert t+b < h and r+l < w
    if component["kind"] == "control":
        assert min(w,h) >= 44
    layer_ids = {layer["id"] for layer in record["layers"]}
    assert len(layer_ids) == len(record["layers"])
    assert len({layer["z"] for layer in record["layers"]}) == len(layer_ids)
    slots = {slot["id"] for slot in record["slots"]}
    assert all(layer["anchor"] in record["anchors"] and ("slot" not in layer or layer["slot"] in slots) for layer in record["layers"])
    for d in (2,3):
        for part in PARTS:
            with Image.open(art_path(component,part,d)) as image:
                assert image.size == (w*d,h*d), (component["key"],part,image.size)
                assert image.mode == "RGBA" and image.info.get("srgb") == 0
                alpha = image.getchannel("A")
                assert alpha.getextrema()[0] == 0 and alpha.getbbox()
                assert all(alpha.getpixel(point)==0 for point in ((0,0),(image.width-1,0),(0,image.height-1),(image.width-1,image.height-1)))
                if part == "emission":
                    assert all(channel.getextrema()==(255,255) for channel in image.convert("RGB").split())
                    with Image.open(art_path(component,"housing",d)) as housing:
                        assert not ImageChops.subtract(alpha,housing.getchannel("A")).getbbox()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="Export new layers and write candidate manifests")
    args = parser.parse_args()
    manifests = ROOT / "manifests"
    manifests.mkdir(exist_ok=True)
    schema = make_schema()
    schema_path = ROOT / "asset-manifest.schema.json"
    data_path = ROOT / "catalog-data.js"
    data = ("/* Generated from catalog.json by forge/manufacture.py. */\nwindow.GenesisCollection = "
            + json.dumps(CATALOG,indent=2,ensure_ascii=False) + ";\n")
    if args.write:
        ordered_json(schema_path,schema)
        data_path.write_text(data,encoding="utf-8")
    else:
        assert json.loads(schema_path.read_text(encoding="utf-8")) == schema
        assert data_path.read_text(encoding="utf-8") == data
    for component in CATALOG["components"]:
        if args.write and "reuse" not in component:
            export(component)
        record = make_manifest(component)
        verify(component,record)
        file = manifests / (component["key"]+".json")
        if args.write:
            ordered_json(file,record)
        else:
            assert json.loads(file.read_text(encoding="utf-8")) == record, file
    print("Verified 13 candidate manifests and 130 layered 2×/3× checks (110 new exports, 20 inherited).")


if __name__ == "__main__":
    main()
