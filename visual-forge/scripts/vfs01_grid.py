"""Contact grid for VF-STYLE-01 review: candidates beside the two approved avatars at the same display size."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
VF = Path("E:/StarWars/visual-forge"); C = VF / "style-lock/vfs01/candidates"
jobs = sys.argv[2:]; out = sys.argv[1]
items = [("Aero (approved)", VF / "refs/aero/aero-avatar.webp"), ("Varon (approved)", VF / "refs/varon/varon-avatar.webp")]
items += [(j.replace("vfs01_", ""), next(C.glob(j + "_*.png"))) for j in jobs]
T = 480; cols = 4; rows = (len(items) + cols - 1) // cols
try: F = ImageFont.truetype("arial.ttf", 18)
except Exception: F = ImageFont.load_default()
s = Image.new("RGB", (cols * (T + 8) + 8, rows * (T + 30) + 8), (30, 30, 30)); d = ImageDraw.Draw(s)
for i, (lab, p) in enumerate(items):
    x, y = 8 + (i % cols) * (T + 8), 8 + (i // cols) * (T + 30)
    s.paste(Image.open(p).convert("RGB").resize((T, T), Image.LANCZOS), (x, y + 24)); d.text((x, y + 2), lab, fill=(230, 230, 230), font=F)
s.save(out); print(out)
