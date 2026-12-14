"""VF-03: profile FULL-TORSO shirt masks (fix). The stage-C profile mask subtracted a wide forearm
polygon that also removed the front abdomen beside the arm (x~226-258), which anchored the crop-top
results. Here: silhouette rows [collar..hem] with NO forearm cut, dilated for thickness; head and legs
protected. The forearm is restored afterwards from the base with the tight ARM polygon (vf03_c2)."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from vf03_masks import BASES, COLLAR_Y, HEM_Y, VF, silhouette
from vf03_c2_fit_profile import ARM, ARM_Y0

WF = VF / "vf03/fitting/workflows"
for ch in ("aero", "varon"):
    img = Image.open(VF / BASES[(ch, "profile")]).convert("RGB")
    sil = silhouette(img)
    m = np.zeros_like(sil, dtype=np.uint8)
    for y in range(COLLAR_Y, HEM_Y + 1):
        xs = np.nonzero(sil[y])[0]
        if len(xs):
            m[y, xs.min():xs.max() + 1] = 255
    m = cv2.dilate(m, np.ones((15, 15), np.uint8))
    pm = Image.fromarray(m); d = ImageDraw.Draw(pm)
    d.rectangle([0, 0, 511, COLLAR_Y - 4], fill=0)
    d.rectangle([0, HEM_Y + 8, 511, 959], fill=0)
    pm = pm.filter(ImageFilter.GaussianBlur(1.5))
    pm.save(WF / f"vf03_fit2_{ch}_profile_fulltorso_mask.png")
    armp = Image.new("L", img.size, 0); ImageDraw.Draw(armp).polygon(ARM[ch], fill=255)
    keep = np.asarray(armp).copy(); keep[:ARM_Y0] = 0
    keep = Image.fromarray(keep).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
    keep.save(WF / f"vf03_fit2_{ch}_profile_arm_restore.png")
    ov = Image.composite(Image.blend(img, Image.new("RGB", img.size, (255, 0, 0)), 0.45), img, pm)
    ov = Image.composite(Image.blend(img, Image.new("RGB", img.size, (0, 120, 255)), 0.5), ov, keep)
    ov.save(WF / f"vf03_fit2_{ch}_profile_fulltorso_overlay.png")
    print(ch, "ok")
