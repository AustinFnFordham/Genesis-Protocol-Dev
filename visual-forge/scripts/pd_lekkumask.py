"""Togruta anatomy occluder: Qwen paints montrals + lekku flat blue; mask = anatomy that stays IN FRONT of garments."""
import sys, json
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); import pd_gen as G  # noqa
R = Path("E:/StarWars/visual-forge/paperdoll")
base = R / "bases" / "pd_bases_togruta_s77001_00.png"
P = ("Edit image 1: recolor her two montrals (the horn-like head growths) and all of her striped head-tails (lekku), "
     "including the parts hanging over her chest and back, as perfectly flat solid pure blue (#0000FF) with no shading "
     "and no stripes, in all three views. Her face, skin, body, underwear and the background stay exactly identical. No text.")
png = G.run("occluders", "lekku_togruta", P, [base], 83002, resolution=0, extra={"character": "togruta", "base": str(base)})
a = np.asarray(Image.open(png).convert("RGB").resize((1536, 960))).astype(int)
m = ((a[..., 2] > 170) & (a[..., 0] < 90) & (a[..., 1] < 90)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
Image.fromarray(m * 255).save(R / "occluders" / "lekku_togruta_panel_mask.png"); print(m.sum())
