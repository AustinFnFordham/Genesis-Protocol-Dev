"""Rigid shoulder armour (one pauldron, character's LEFT shoulder): programmatic attachment.

Artwork: one image per view, cut from the Aero character-conditioned fit (pd_equip_fit 'pauldron'), stored as rigid art.
Fitting: rigid = translate to the target's left-shoulder anchor + discrete size variant (S/M/L); no deformation.
Anchor: top of the character's left-arm occluder component (Qwen-painted arm mask) in GW1 space, per view.
"""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
R = Path("E:/StarWars/visual-forge/paperdoll")
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
EQ = R / "equipment"; OUT = EQ / "pauldron"; (OUT / "art").mkdir(parents=True, exist_ok=True); (OUT / "fit").mkdir(exist_ok=True)
VIEWS = ("front", "profileL", "rear")
SRC_SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 82001
VARIANT_SCALE = {"S": 0.86, "M": 1.0, "L": 1.5}
SHOULDER_FRAC = 0.81


def gw1_mask(ch, view, name="arms"):
    p = R / "occluders" / f"{name}_{ch}_panel_mask.png"
    if not p.exists(): return np.zeros((1024, 1024), bool)
    pm = Image.open(p).convert("L"); i = VIEWS.index(view)
    t = REG["characters"][ch]["views"][view]["panelToGW1"]; s = t["scale"]
    sl = pm.crop((i * 512, 0, (i + 1) * 512, 960)).resize((round(512 * s), round(960 * s)), Image.BILINEAR)
    cv_ = Image.new("L", (1024, 1024), 0); cv_.paste(sl, (t["dx"], t["dy"]))
    return np.asarray(cv_) > 127


def left_shoulder(ch, view):
    m = gw1_mask(ch, view).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    comps = [k for k in range(1, n) if st[k, cv2.CC_STAT_AREA] > 300]
    if not comps: return None
    if view == "front": k = max(comps, key=lambda k: cen[k][0])        # character's left = screen right
    elif view == "rear": k = min(comps, key=lambda k: cen[k][0])       # character's left = screen left
    else: k = max(comps, key=lambda k: st[k, cv2.CC_STAT_AREA])        # near (left) arm
    ys, xs = np.where(lab == k); top = ys.min()
    band = xs[ys < top + 12]
    # y: anatomical shoulder (acromion) height = 0.81 x cranial height above the floor (arm masks can miss the upper arm)
    y = REG["floorY"] - SHOULDER_FRAC * REG["characters"][ch]["heightCm"] * REG["pxPerCm"]
    x = float(band.mean())
    if view in ("front", "rear"):   # x: outer shoulder silhouette edge just below acromion height
        seed = REG["characters"][ch]["seed"]
        al = np.asarray(Image.open(R / "selected" / f"{ch}_s{seed}_{view}_GW1.png"))[..., 3]
        rows = al[int(y) + 4:int(y) + 16] > 128
        cols = np.where(rows.any(0))[0]
        x = float(cols.max() if view == "front" else cols.min())
    return x, float(y), st[k, cv2.CC_STAT_WIDTH]


def shoulder_breadth(ch):
    m = gw1_mask(ch, "front").astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    comps = sorted([k for k in range(1, n) if st[k, cv2.CC_STAT_AREA] > 300], key=lambda k: cen[k][0])
    return (cen[comps[-1]][0] - cen[comps[0]][0]) / REG["pxPerCm"]


def build_art():
    art = {}
    for v in VIEWS:
        L = np.asarray(Image.open(EQ / "layers" / f"pauldron_aero_s{SRC_SEED}_{v}_GW1.png").convert("RGBA")).copy()
        hsv = cv2.cvtColor(np.ascontiguousarray(L[..., :3]), cv2.COLOR_RGB2HSV).astype(int)
        skin = (hsv[..., 0] >= 4) & (hsv[..., 0] <= 22) & (hsv[..., 1] >= 35) & (hsv[..., 1] <= 120) & (hsv[..., 2] > 175)
        skin = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        L[..., 3][skin] = 0                                            # source character's skin never travels with the armour
        holes = (L[..., 3] < 20).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(holes, 4)
        for k in range(1, n):                                          # refill small enclosed holes (rivets, highlights)
            if st[k, cv2.CC_STAT_AREA] < 80: L[..., 3][lab == k] = 255
        ys, xs = np.where(L[..., 3] > 20)
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        Image.fromarray(L[y0:y1, x0:x1], "RGBA").save(OUT / "art" / f"pauldron_{v}.png")
        ax, ay, _ = left_shoulder("aero", v)
        art[v] = {"file": f"art/pauldron_{v}.png", "bbox_in_source": [int(x0), int(y0), int(x1), int(y1)],
                  "offset_from_anchor": [float(x0 - ax), float(y0 - ay)]}
    return art


def attach(ch, art, variant):
    s = VARIANT_SCALE[variant]; res = {}
    for v in VIEWS:
        a = left_shoulder(ch, v)
        img = Image.open(OUT / art[v]["file"]).convert("RGBA")
        img = img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)
        ox, oy = art[v]["offset_from_anchor"]
        pos = (round(a[0] + ox * s), round(a[1] + oy * s))
        lay = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); lay.paste(img, pos, img)
        L = np.asarray(lay).copy()
        L[..., 3][gw1_mask(ch, v, "lekku")] = 0            # Togruta montrals/lekku stay in front
        Image.fromarray(L, "RGBA").save(OUT / "fit" / f"{ch}_{v}_pauldron_{variant}.png")
        res[v] = {"anchor": [round(a[0], 1), round(a[1], 1)], "pos": pos}
    return res


if __name__ == "__main__":
    art = build_art()
    ref = shoulder_breadth("aero"); meta = {"item": "pauldron_rigid_01", "slot": "over_armor.shoulder_L",
        "material": "rigid metal plate + leather strap", "behaviour": "rigid: translate to anchor + discrete size variant; no deformation",
        "sourceFit": f"equipment_fitted/pd_equipment_fitted_pauldron_aero_s{SRC_SEED}_00.png", "art": art,
        "variants": VARIANT_SCALE, "anchor": "x: left-arm occluder component top (occluders/arms_*); y: 0.81 x cranial height above floor (acromion), per view", "fits": {}}
    for ch in REG["characters"]:
        r = shoulder_breadth(ch) / ref
        variant = "L" if r > 1.18 else "S" if r < 0.93 else "M"
        meta["fits"][ch] = {"shoulderBreadthRatio": round(r, 3), "variant": variant, "views": attach(ch, art, variant)}
        print(ch, round(r, 3), variant)
    json.dump(meta, open(OUT / "pauldron_item.json", "w"), indent=1)
