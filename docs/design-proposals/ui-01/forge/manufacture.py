"""Assemble manufacturing manifests and verify registration and alpha for the shipped proof."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops

from render_layers import ROOT, SYSTEM, digest, silhouette


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def file_record(path):
    return {"path": path.relative_to(ROOT).as_posix(), "mime": "image/png", "sha256": digest(path)}


def schema():
    previous = read(ROOT.parent / "ui-00/asset-manifest.schema.json")
    previous["title"] = "Genesis static UI object manifest"
    props = previous["properties"]
    props["schemaVersion"] = {"const": "0.2.0"}
    point = {"type": "number", "minimum": 0}
    variant = {
        "type": "object", "additionalProperties": False,
        "properties": {
            "density": {"enum": [2, 3]}, "widthPx": {"type": "integer", "minimum": 1},
            "heightPx": {"type": "integer", "minimum": 1}, "file": {"$ref": "#/$defs/source"}
        },
        "required": ["density", "widthPx", "heightPx", "file"]
    }
    props["designSystemVersion"] = {"const": "1.0.0"}
    props["geometry"] = {
        "type": "object", "additionalProperties": False,
        "properties": {
            "shape": {"enum": ["keyway", "clipped-aperture"]},
            "outlinePt": {"type": "array", "minItems": 3, "items": {
                "type": "array", "minItems": 2, "maxItems": 2, "items": point
            }},
            "touchOwner": {"enum": ["component", "children"]},
            "safeContentInsetsPt": {"type": "number", "minimum": 4}
        },
        "required": ["shape", "outlinePt", "touchOwner", "safeContentInsetsPt"]
    }
    props["stateOverlays"] = {
        "type": "array", "minItems": 1, "uniqueItems": True,
        "items": {"enum": [item["id"] for item in SYSTEM["states"]]}
    }
    props["candidate"] = {"enum": ["a-procedural", "b-ceramic-detail"]}
    props["materials"]["items"] = {"enum": [material["id"] for material in SYSTEM["materials"]]}
    props["exportConvention"] = {"const": "srgb-straight-alpha"}
    source_path = previous["$defs"]["source"]["properties"]["path"]
    source_path["pattern"] = source_path["pattern"].replace("0-9_.-", "0-9_.@-")
    previous["required"].extend(["designSystemVersion", "geometry", "stateOverlays", "candidate", "exportConvention"])
    layer = previous["$defs"]["layer"]
    layer["properties"]["variants"] = {"type": "array", "minItems": 2, "maxItems": 2, "items": variant}
    layer["allOf"].append({
        "if": {"properties": {"kind": {"const": "raster"}}},
        "then": {"required": ["variants"]}
    })
    return previous


def manifest(kind, candidate):
    spec = SYSTEM["proof"][kind]
    width, height = spec["width"], spec["height"]
    margin = spec["margin"]
    anchors = {name: {"x": position[0], "y": position[1]} for name, position in spec["anchors"].items()}
    anchors["center"] = {"x": .5, "y": .5}
    materials = ["carbon", "graphite-ceramic", "brushed-steel", "oxide-brass", "recessed-glass", "frosted-emitter"]
    defined = next(entry for family in SYSTEM["families"].values() for entry in family if entry["id"] == spec["id"])
    layers = []
    for z, (layer, role, anchor, optional) in enumerate([
        ("shadow", "shadow", "center", True), ("housing-" + candidate, "housing", "center", False),
        ("well", "frame", "center", False), ("rim", "frame", "center", True),
        ("emission", "emission", "emission", True)
    ]):
        variants = []
        for density in (2, 3):
            path = ROOT / "proof" / kind / f"{layer}@{density}x.png"
            variants.append({"density": density, "widthPx": width * density,
                             "heightPx": height * density, "file": file_record(path)})
        record = {"id": layer, "role": role, "kind": "raster", "z": z * 10, "anchor": anchor,
                  "optional": optional, "source": variants[1]["file"], "variants": variants}
        if role == "emission":
            record["maskChannel"] = "alpha"
        layers.append(record)

    content = (("glyph", "glyph"), ("label", "label")) if kind == "cartridge" else (
        ("title", "label"), ("body", "description"), ("dismiss", "glyph"))
    slots = [{"id": anchor, "kind": slot_kind, "anchor": anchor, "dynamic": True}
             for anchor, slot_kind in content + (("status", "state"),)]
    for z, (anchor, _) in enumerate(content, start=5):
        layers.append({"id": anchor, "role": "content", "kind": "native", "z": z * 10,
                       "anchor": anchor, "slot": anchor, "optional": anchor == "glyph"})
    layers.extend([
        {"id": "state", "role": "status", "kind": "native", "z": 90, "anchor": "status", "slot": "status", "optional": True},
        {"id": "bounds", "role": "input", "kind": "native", "z": 100, "anchor": "center", "optional": False}
    ])
    lineage = {"method": "authored" if candidate == "a" else "mixed", "recipeId": "ui-01-static-housing",
               "recipeVersion": "1.0.0", "sourceRefs": ["design-system.json", "forge/render_layers.py"]}
    if candidate == "b":
        record = ROOT / "proof/run-record.json"
        lineage["runRecord"] = {"path": "proof/run-record.json", "mime": "application/json", "sha256": digest(record)}
        lineage["sourceRefs"] += ["forge/graphite_proof.py", "proof/references/conditioned.png"]
    return {
        "schemaVersion": "0.2.0", "designSystemVersion": "1.0.0", "id": spec["id"], "revision": "0.1.0",
        "status": "candidate", "candidate": "a-procedural" if candidate == "a" else "b-ceramic-detail",
        "specRevision": "1.0.0", "materials": ["ui.material." + name for name in materials],
        "bounds": {"widthPt": width, "heightPt": height, "hitWidthPt": spec["touchWidth"],
                   "hitHeightPt": spec["touchHeight"]},
        "geometry": {"shape": "keyway" if kind == "cartridge" else "clipped-aperture",
                     "outlinePt": [list(point) for point in silhouette(kind, width, height, 3)],
                     "touchOwner": "component" if kind == "cartridge" else "children",
                     "safeContentInsetsPt": 14},
        "scaling": {"mode": "nine-slice", "densities": [2, 3],
                    "sliceInsetsPt": {edge: margin for edge in ("top", "right", "bottom", "left")}},
        "anchors": anchors, "layers": layers, "slots": slots, "stateOverlays": defined["states"],
        "exportConvention": "srgb-straight-alpha",
        "fallback": {"mode": "native", "description": "Render the native labels and controls on an opaque recessed plane."},
        "lineage": lineage
    }


def verify(kind, records):
    a, b = records
    for field in ("bounds", "geometry", "scaling", "anchors", "slots", "stateOverlays"):
        assert a[field] == b[field], f"{kind} {field} drifts across finishes"
    results = []
    for record in records:
        orders, ids = set(), set()
        slots = {slot["id"] for slot in record["slots"]}
        for layer in record["layers"]:
            assert layer["id"] not in ids and layer["z"] not in orders
            ids.add(layer["id"])
            orders.add(layer["z"])
            assert layer["anchor"] in record["anchors"]
            assert "slot" not in layer or layer["slot"] in slots
            for variant in layer.get("variants", []):
                target = ROOT / variant["file"]["path"]
                assert digest(target) == variant["file"]["sha256"]
                with Image.open(target) as image:
                    assert image.mode == "RGBA" and image.info.get("srgb") == 0
                    assert image.size == (variant["widthPx"], variant["heightPx"])
                    alpha = image.getchannel("A")
                    assert alpha.getextrema() == (0, 255) or layer["role"] == "shadow"
                    for xy in ((0, 0), (image.width - 1, image.height - 1)):
                        assert alpha.getpixel(xy) == 0, (target, xy)
                    if layer["role"] == "emission":
                        assert all(channel.getextrema() == (255, 255) for channel in image.convert("RGB").split())
    for density in (2, 3):
        def export(part):
            return Image.open(ROOT / "proof" / kind / f"{part}@{density}x.png")
        with export("housing-a") as first, export("housing-b") as second, export("emission") as mask:
            assert not ImageChops.difference(first.getchannel("A"), second.getchannel("A")).getbbox()
            assert ImageChops.difference(first.convert("RGB"), second.convert("RGB")).getbbox()
            assert not ImageChops.subtract(mask.getchannel("A"), first.getchannel("A")).getbbox()
            results.append({
                "density": density, "pixels": first.size, "alphaBounds": first.getchannel("A").getbbox(),
                "maskBounds": mask.getchannel("A").getbbox(),
                "largestLayerBytes": max((ROOT / layer["variants"][density - 2]["file"]["path"]).stat().st_size
                                         for record in records for layer in record["layers"] if "variants" in layer)
            })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate manifests and their schema")
    args = parser.parse_args()
    manifests = ROOT / "manifests"
    manifests.mkdir(exist_ok=True)
    schema_path = ROOT / "asset-manifest.schema.json"
    if args.write:
        write(schema_path, schema())
    else:
        assert read(schema_path) == schema()
    results = {}
    for kind in SYSTEM["proof"]:
        entries = []
        for candidate in ("a", "b"):
            expected = manifest(kind, candidate)
            path = manifests / f"{kind}-{candidate}.json"
            if args.write:
                write(path, expected)
            else:
                assert read(path) == expected, f"Stale manifest {path.name}"
            entries.append(expected)
        results[kind] = verify(kind, entries)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
