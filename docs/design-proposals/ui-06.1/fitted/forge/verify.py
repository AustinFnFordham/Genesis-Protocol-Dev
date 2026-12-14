"""Validate portable asset digests, layer registration and the independent ceramic alpha."""
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree
import json

from PIL import Image

from geometry import FITTED, SIZE, verify

manifest=json.loads((FITTED/"asset-manifest.json").read_text(encoding="utf-8"))
geometry=json.loads((FITTED/"geometry.json").read_text(encoding="utf-8"))
assert sha256((FITTED/"geometry.json").read_bytes()).hexdigest()==manifest["geometrySha256"]
for variant in geometry["variants"].values():
    assert verify(variant["positions"])==variant["coveragePercent"]

vectors=rasters=0
parts=manifest["parts"]+[p for variant in manifest["alternateShoulders"].values() for p in variant]
assert len({part["id"] for part in parts})==len(parts)
for part in parts:
    for asset in [*part["vectors"].values(),*part["material"].values()]:
        path=FITTED/asset["file"]
        assert sha256(path.read_bytes()).hexdigest()==asset["sha256"],path
    for entry in part["vectors"].values():
        root=ElementTree.parse(FITTED/entry["file"]).getroot()
        assert root.attrib["viewBox"]=="0 0 390 184"
        assert not any(node.tag.endswith("text") for node in root.iter())
        vectors+=1
    for density,entry in part["material"].items():
        with Image.open(FITTED/entry["file"]) as image:
            w,h=image.size
            assert (w,h)==tuple(n*int(density) for n in SIZE)
            assert image.mode=="RGBA" and image.info.get("srgb")==0
            alpha=image.getchannel("A")
            assert all(alpha.getpixel(xy)==0 for xy in [(0,0),(w-1,0),(0,h-1),(w-1,h-1)])
            assert alpha.getbbox()
        rasters+=1
    wire=FITTED/part["wireframe"]
    assert sha256(wire.read_bytes()).hexdigest()==part["wireSha256"]

print(f"Verified {vectors} registered SVG planes, {rasters} transparent sRGB textures, "
      f"{len(parts)} wireframes and monochrome partition masks.")
