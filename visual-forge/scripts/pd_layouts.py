"""Build 1536x960 turnaround layout guides (front | left profile | rear) from the pd_poses P00 character mannequins."""
from pathlib import Path
from PIL import Image
SRC = Path("E:/StarWars/visual-forge/paperdoll/poses/characters")
OUT = Path("E:/StarWars/visual-forge/paperdoll/layouts")
OUT.mkdir(parents=True, exist_ok=True)
for ch in ("aero", "varon", "rassira", "togruta", "rhowarr"):
    for kind in ("mannequin", "openpose"):
        c = Image.new("RGB", (1536, 960), (236, 236, 232) if kind == "mannequin" else (0, 0, 0))
        for i, vw in enumerate(("front", "profileL", "rear")):
            im = Image.open(SRC / f"P00_base_{ch}_{vw}_mannequin.png" if kind == "mannequin" else SRC / f"P00_base_{ch}_{vw}_openpose.png")
            c.paste(im.crop((256, 44, 768, 1004)), (512 * i, 0))   # floor 984 -> y=940 in panel
        c.save(OUT / f"P00_layout_{ch}_{kind}.png")
print("ok")
