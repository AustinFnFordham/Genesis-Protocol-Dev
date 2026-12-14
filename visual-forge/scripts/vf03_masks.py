"""VF-03 garment fitting masks (512x960 working frame) for the short-sleeve shirt.
White = garment may be generated. Protected (always black): head/face/hair above the collar line,
forearms and hands below the sleeve hem, everything below the shirt hem.
front/rear: silhouette rows [collar..hem] for the central torso run, arm runs only down to the
sleeve hem, dilated for garment thickness. profile: silhouette rows [collar..hem] minus the
forearm/hand polygon (the arm overlaps the torso in profile).
Writes vf03/fitting/masks/<char>_<view>_shirt_mask.png + _overlay.png."""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

VF = Path("E:/StarWars/visual-forge")
OUT = VF / "vf03/fitting/masks"
OUT.mkdir(parents=True, exist_ok=True)
BASES = {
    ("aero", "front"): "aero/selected/aero_front_lowerbody_v02.png",
    ("aero", "profile"): "aero/selected/aero_profile_lowerbody_v02.png",
    ("aero", "rear"): "aero/selected/aero_rear_lowerbody_v02.png",
    ("varon", "front"): "refs/varon/prepped/varon-front-ref-512x960.png",
    ("varon", "profile"): "varon/selected/varon_profile_shoulders_v01.png",
    ("varon", "rear"): "refs/varon/prepped/varon-rear-ref-512x960.png",
}
COLLAR_Y, SLEEVE_Y, HEM_Y = 182, 340, 458
# profile forearm+hand exclusion (screen-left facing), traced from the silhouettes
FOREARM = {
    "aero": [(236, 330), (300, 330), (304, 420), (296, 600), (220, 600), (226, 420)],
    "varon": [(232, 326), (306, 326), (308, 420), (298, 600), (214, 600), (222, 420)],
}


def silhouette(img):
    a = np.asarray(img.convert("RGB")).astype(int)
    return a.min(axis=2) < 235


def build(char, view):
    img = Image.open(VF / BASES[(char, view)]).convert("RGB")
    sil = silhouette(img)
    m = np.zeros_like(sil, dtype=np.uint8)
    for y in range(COLLAR_Y, HEM_Y + 1):
        xs = np.nonzero(sil[y])[0]
        if len(xs) == 0:
            continue
        runs = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
        for r in runs:
            central = r[0] <= 256 <= r[-1]
            if view == "profile" or central or y <= SLEEVE_Y:
                m[y, r[0]:r[-1] + 1] = 255
    m = cv2.dilate(m, np.ones((15, 15), np.uint8))          # ~7px garment thickness
    pm = Image.fromarray(m)
    d = ImageDraw.Draw(pm)
    d.rectangle([0, 0, 511, COLLAR_Y - 4], fill=0)          # head/face/hair protected
    d.rectangle([0, HEM_Y + 8, 511, 959], fill=0)           # legs protected
    if view == "profile":
        d.polygon(FOREARM[char], fill=0)
    else:  # forearms/hands below the sleeve hem, outside the torso run
        a = np.asarray(pm).copy()
        for y in range(SLEEVE_Y + 8, 960):
            xs = np.nonzero(sil[y])[0]
            if len(xs) == 0:
                continue
            runs = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
            for r in runs:
                if not (r[0] <= 256 <= r[-1]):
                    a[y, max(r[0] - 6, 0):min(r[-1] + 7, 512)] = 0
        pm = Image.fromarray(a)
    pm = pm.filter(ImageFilter.GaussianBlur(2.5))
    pm.save(OUT / f"{char}_{view}_shirt_mask.png")
    ov = Image.composite(Image.blend(img, Image.new("RGB", img.size, (255, 0, 0)), 0.45), img, pm)
    ov.save(OUT / f"{char}_{view}_shirt_mask_overlay.png")
    return OUT / f"{char}_{view}_shirt_mask.png"


if __name__ == "__main__":
    for k in BASES:
        print(build(*k))
