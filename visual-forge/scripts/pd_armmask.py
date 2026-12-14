"""Occluder masks: Qwen edit paints both arms flat red on each selected base turnaround; red pixels -> arm mask.
Used only as fitting geometry (occlusion zone) for programmatic attachments (belt/holster). Bases are never modified."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa
R = Path("E:/StarWars/visual-forge/paperdoll")
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
P = ("Edit image 1: recolor both of the person's arms, from the shoulder joint down to the fingertips including the "
     "hands, as perfectly flat solid pure red (#FF0000) with no shading and no outline, in all three views. Everything "
     "else (head, torso, hips, legs, underwear, background, framing) stays exactly identical. No text.")
def mask(ch, seed=83001):
    base = R / "bases" / f"pd_bases_{ch}_s{REG['characters'][ch]['seed']}_00.png"
    png = G.run("occluders", f"arms_{ch}", P, [base], seed, resolution=0, extra={"character": ch, "base": str(base)})
    import cv2
    a = np.asarray(Image.open(png).convert("RGB").resize((1536, 960))).astype(int)
    b = np.asarray(Image.open(base).convert("RGB").resize((1536, 960))).astype(int)
    red = (a[..., 0] > 170) & (a[..., 1] < 90) & (a[..., 2] < 90)
    m = (red & (np.abs(a - b).sum(-1) > 45)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] > 1500 and st[k, cv2.CC_STAT_HEIGHT] > 60: keep[lab == k] = 1
    cnts, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    m = np.zeros_like(keep); cv2.drawContours(m, cnts, -1, 1, -1); m = m.astype(bool)
    out = R / "occluders" / f"arms_{ch}_panel_mask.png"
    Image.fromarray((m * 255).astype(np.uint8)).save(out)
    return out, int(m.sum())
if __name__ == "__main__":
    for ch in (sys.argv[1:] or REG["characters"]):
        print(ch, mask(ch))
