"""Appearance channels v0 (owner review section 3): deterministic colour-rule extraction from the SELECTED GW1 bases.
Channels: markings (permanent tattoos / cultural marks), emissive (glow), pigmentation (species colouration).
These are extraction maps for continuity checking, not repaintings; thresholds recorded in channels.json."""
import json
from pathlib import Path
import numpy as np, cv2
from PIL import Image
R = Path("E:/StarWars/visual-forge/paperdoll"); S = R / "selected"; OUT = R / "channels"; OUT.mkdir(exist_ok=True)
RULES = {
    "rassira": {"markings": "HSV V<60 and S<120 (near-black), excluding the charcoal underwear band (V 45-95, S<40 large regions)"},
    "rhowarr": {"markings": "V<55 (black tribal)", "emissive": "H 5-30 (OpenCV 0-180), S>150, V>170 (glowing orange)"},
    "varon": {"markings": "face region only, V<70 dark strokes on blue skin"},
    "togruta": {"pigmentation": "ivory facial/appendage marks: S<70, V>170; petrol stripes: H 95-115, V<120"},
}
def load(ch, s, vw):
    im = np.asarray(Image.open(S / f"{ch}_s{s}_{vw}_GW1.png")); return im[..., :3], im[..., 3]
def save(mask, rgb, alpha, name, tint=None):
    m = (mask & (alpha > 128)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    out = np.zeros((*m.shape, 4), np.uint8); out[..., :3] = rgb; out[..., 3] = m * 255
    Image.fromarray(out, "RGBA").save(OUT / name); return int(m.sum())
stats = {}
SEL = {"rassira": 77002, "rhowarr": 77001, "varon": 77002, "togruta": 77001}
for ch, s in SEL.items():
    for vw in ("front", "profileL", "rear"):
        rgb, a = load(ch, s, vw); hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV); H, Sat, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        if ch == "rassira":
            dark = (V < 60)
            under = ((V >= 30) & (V < 100) & (Sat < 45)).astype(np.uint8)
            under = cv2.morphologyEx(under, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)).astype(bool)
            stats[f"{ch}_{vw}_markings"] = save(dark & ~under, rgb, a, f"{ch}_{vw}_markings.png")
        elif ch == "rhowarr":
            stats[f"{ch}_{vw}_markings"] = save(V < 55, rgb, a, f"{ch}_{vw}_markings.png")
            stats[f"{ch}_{vw}_emissive"] = save((H >= 5) & (H <= 30) & (Sat > 150) & (V > 170), rgb, a, f"{ch}_{vw}_emissive.png")
        elif ch == "varon":
            ys, xs = np.where(a > 128); top = ys.min(); face = np.zeros_like(a, bool); face[top:top + 95] = True
            stats[f"{ch}_{vw}_markings"] = save((V < 70) & face & (H > 90), rgb, a, f"{ch}_{vw}_markings.png")
        elif ch == "togruta":
            iv = (Sat < 70) & (V > 170); pt = (H >= 95) & (H <= 115) & (V < 120)
            stats[f"{ch}_{vw}_pigmentation"] = save(iv | pt, rgb, a, f"{ch}_{vw}_pigmentation.png")
(OUT / "channels.json").write_text(json.dumps({"version": 0, "rules": RULES, "pixelCounts": stats,
    "status": "extraction maps for continuity review; not approved art"}, indent=1), encoding="utf-8")
# review sheet: base | channel over grey, per view
rows = []
for ch, s in SEL.items():
    for kind in ("markings", "emissive", "pigmentation"):
        if not (OUT / f"{ch}_front_{kind}.png").exists(): continue
        row = Image.new("RGB", (6 * 300, 330), (255, 255, 255))
        for i, vw in enumerate(("front", "profileL", "rear")):
            base = Image.open(S / f"{ch}_s{s}_{vw}_GW1.png"); bg = Image.new("RGBA", base.size, (128, 128, 128, 255)); bg.alpha_composite(base)
            ch_img = Image.open(OUT / f"{ch}_{vw}_{kind}.png"); bg2 = Image.new("RGBA", base.size, (235, 235, 230, 255)); bg2.alpha_composite(ch_img)
            ys, xs = np.where(np.asarray(base)[..., 3] > 0); box = (xs.min() - 20, ys.min() - 20, xs.max() + 20, ys.max() + 20)
            for j, im in enumerate((bg, bg2)):
                t = im.crop(box); t.thumbnail((290, 320)); row.paste(t.convert("RGB"), ((i * 2 + j) * 300 + 5, 5))
        from PIL import ImageDraw; ImageDraw.Draw(row).text((8, 312), f"{ch} - {kind} channel (front | profile | rear: base, extracted)", fill=(0, 0, 0))
        rows.append(row)
sheet = Image.new("RGB", (1800, 330 * len(rows)), "white")
for i, r in enumerate(rows): sheet.paste(r, (0, i * 330))
(R / "sheets").mkdir(exist_ok=True); sheet.save(R / "sheets" / "PE1_appearance_channels.jpg", quality=88)
print(stats)
