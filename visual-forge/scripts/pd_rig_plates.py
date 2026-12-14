"""Occlusion-fill plates for the 2D rig: Aero turnaround with arms removed (bare, and wearing tunic s82001).
Used ONLY where a moving limb uncovers torso pixels; everywhere else the original pixels are used."""
import sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); import pd_gen as G  # noqa
R = Path("E:/StarWars/visual-forge/paperdoll"); RIG = R / "rig"
base = R / "bases" / "pd_bases_aero_s77003_00.png"
tun = Image.open(base).convert("RGBA"); lay = Image.open(R / "equipment/layers/tunic_aero_s82001_panel.png").convert("RGBA")
dressed = RIG / "aero_s77003_tunic82001_turnaround.png"
Image.alpha_composite(tun, lay.resize(tun.size)).convert("RGB").save(dressed)
P = ("Edit image 1: remove both of the person's arms completely, from the shoulders down including the hands{x}, in all "
     "three views, and fill in the torso, waist and hips that were behind the arms with matching continuous {m}. Keep "
     "everything else exactly identical: head, face, shoulders' outline, torso shape, legs, underwear, background, "
     "framing. No text.")
for name, src, x, m in (("armless_bare", base, "", "skin and anatomy"),
                        ("armless_tunic82001", dressed, " and both sleeves", "tunic fabric (same colours, folds and seams)")):
    print(G.run("rig", f"aero_{name}", P.format(x=x, m=m), [src], 85001, resolution=0, extra={"purpose": "occlusion fill plate", "src": str(src)}))
