"""Review sheet: per character, each pose = review wireframe (with weapon guide) above the generated figure."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import pd_poses as P
ch, out = sys.argv[1], sys.argv[2]
stage = sys.argv[3] if len(sys.argv) > 3 else "actions_v3"
tile = 240; cols = 8
bt = P.CHARACTERS[ch][0]
poses = [p for p in P.POSES if p != "P00_base"]
rows = (len(poses) + cols - 1) // cols
c = Image.new("RGB", (cols * tile, rows * 2 * tile + 40), "white")
d = ImageDraw.Draw(c)
try:
    f = ImageFont.truetype("arial.ttf", 13); fb = ImageFont.truetype("arialbd.ttf", 22)
except OSError:
    f = fb = ImageFont.load_default()
d.text((8, 8), f"{ch}  ({bt})  -  pose library v0.2, 3/4 sprite view. Top: wireframe (weapon guide = separate layer). "
       "Bottom: generated base in pose (bald, underwear only)" + (" + eye-fix pass" if ch == "rassira" else "") + ".", fill=(0, 0, 0), font=f)
for i, pid in enumerate(poses):
    col, row = i % cols, (i // cols) * 2
    y0 = 40 + row * tile
    wire = Image.open(f"E:/StarWars/visual-forge/paperdoll/poses/{bt}/q34/{pid}_{bt}_q34_wire.png").convert("RGB")
    c.paste(wire.crop((112, 60, 912, 1000)).resize((tile, tile)), (col * tile, y0))
    g = Path(f"E:/StarWars/visual-forge/paperdoll/{stage}/pd_{stage}_{ch}_{pid}_s78001_00.png")
    if ch == "rassira":  # eyeless rule: use the eye-fixed frames
        g = Path(f"E:/StarWars/visual-forge/paperdoll/eyefix/pd_eyefix_actions_v3_rassira_{pid}_s79101_00.png")
    if g.exists():
        c.paste(Image.open(g).convert("RGB").resize((tile, tile)), (col * tile, y0 + tile))
    d.rectangle([col * tile, y0, col * tile + tile - 1, y0 + 2 * tile - 1], outline=(180, 180, 180))
    d.rectangle([col * tile, y0, col * tile + tile - 1, y0 + 18], fill=(255, 255, 255))
    d.text((col * tile + 4, y0 + 3), pid, fill=(0, 0, 0), font=f)
c.save(out, quality=90)
