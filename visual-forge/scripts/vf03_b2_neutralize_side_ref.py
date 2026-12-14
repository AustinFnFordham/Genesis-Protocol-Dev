"""VF-03 stage B2: the master's side view (s31004, mirrored) carries a strong peach key-light band over
the chest/front that FLUX Fill reads as SKIN (profile fits came out as crop tops). Derivative reference:
large warm high-chroma regions are re-toned to the master's ash-grey chroma at their own lightness; thin
bronze piping (< 7 px wide) is preserved. Design shapes, seams and values are unchanged."""
import json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from vf03_f_extract import to_lab

SEL = Path("E:/StarWars/visual-forge/vf03/garment-master/selected")
src = SEL / "vf03_shirt_master_left_profile_mirrored.png"
front = np.asarray(Image.open(SEL / "vf03_shirt_master_front.png").convert("RGB")).astype(float)
img = np.asarray(Image.open(src).convert("RGB")).astype(float)
lab, labf = to_lab(img), to_lab(front)
hf, cf = np.hypot(labf[..., 1], labf[..., 2]), labf[..., 0]
body = (cf > 40) & (cf < 65) & (hf < 8)                       # ash-grey body pixels of the front view
ab_target = np.median(labf[body][:, 1:], axis=0)
hue = (np.degrees(np.arctan2(lab[..., 2], lab[..., 1])) + 360) % 360
chroma = np.hypot(lab[..., 1], lab[..., 2])
warm = (hue > 30) & (hue < 90) & (chroma > 9) & (lab[..., 0] > 35)
big = ndi.binary_opening(warm, structure=np.ones((7, 7)))
big = ndi.binary_dilation(big, iterations=2) & warm
# blend weight by how warm the pixel is, so edges of the band stay smooth
w = np.clip((chroma - 6) / 10.0, 0, 1) * big
new = lab.copy()
new[..., 1] = lab[..., 1] * (1 - w) + ab_target[0] * w
new[..., 2] = lab[..., 2] * (1 - w) + ab_target[1] * w
# Lab -> sRGB
L, a, b = new[..., 0], new[..., 1], new[..., 2]
fy = (L + 16) / 116; fx = fy + a / 500; fz = fy - b / 200
def finv(t): return np.where(t ** 3 > 0.008856, t ** 3, (t - 16 / 116) / 7.787)
xyz = np.stack([finv(fx) * 0.9505, finv(fy), finv(fz) * 1.089], -1)
M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
rgb = xyz @ M.T
rgb = np.where(rgb > 0.0031308, 1.055 * np.clip(rgb, 0, None) ** (1 / 2.4) - 0.055, 12.92 * rgb)
out = (np.clip(rgb, 0, 1) * 255).round().astype(np.uint8)
dst = SEL / "vf03_shirt_master_left_profile_neutralized.png"
Image.fromarray(out).save(dst)
info = {"source": src.name, "derivative": dst.name, "retoned_px": int((w > 0.05).sum()),
        "ab_target": ab_target.tolist(), "sha256": hashlib.sha256(dst.read_bytes()).hexdigest()}
(SEL / "vf03_shirt_master_left_profile_neutralized.json").write_text(json.dumps(info, indent=2))
print(info)
