"""Genesis paper-doll pose system (owner direction 2026-12-13).

Deterministic 3D joint skeletons, one set of proportions per body type (BT-F, BT-M, BT-L), posed by forward
kinematics from the pose table below, then rendered orthographically from a fixed camera into:
  * a construction-mannequin wireframe (for review and as a generation pose reference),
  * an OpenPose-18 control map (standard colours) on black,
  * poses.json: every joint in 3D (cm) and 2D (px) for every body type / pose / view.

Frame: 1024x1024, floor at y=984, shared scale 3.6 px/cm for every character (heights differ by character).
Character frame: +Y up, +Z = the character's forward, +X = the character's anatomical LEFT.
Views: front (yaw 0), left profile (character faces screen-left), rear, and the sprite view `q34`
(3/4, character turned 55 degrees toward screen-left).

Usage:  python pd_poses.py  -> writes E:/StarWars/visual-forge/paperdoll/poses/...
"""
import json, math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path("E:/StarWars/visual-forge/paperdoll/poses")
W = H = 1024
FLOOR = 984
PX_PER_CM = 3.6
SS = 2  # supersampling

BODY_TYPES = {
    # proportions as fractions of height; widths (half-widths / thickness) as fractions of height
    "BT-F": dict(ref_h=165, sho=0.112, hip=0.062, chest=0.105, waist=0.072, pelvis=0.098,
                 uarm=0.046, farm=0.036, thigh=0.078, shin=0.052, head=0.130, neck=0.032),
    "BT-M": dict(ref_h=180, sho=0.128, hip=0.056, chest=0.118, waist=0.088, pelvis=0.094,
                 uarm=0.052, farm=0.043, thigh=0.074, shin=0.054, head=0.125, neck=0.040),
    "BT-L": dict(ref_h=205, sho=0.150, hip=0.070, chest=0.150, waist=0.120, pelvis=0.115,
                 uarm=0.072, farm=0.064, thigh=0.094, shin=0.072, head=0.118, neck=0.060),
}
CHARACTERS = {"aero": ("BT-M", 178), "varon": ("BT-M", 183), "rassira": ("BT-F", 160),
              "togruta": ("BT-F", 170), "rhowarr": ("BT-L", 205)}

# Segment lengths as fractions of height (shared; BT-L slightly shorter-legged, longer arms)
SEG = dict(thigh=0.245, shin=0.245, ankle=0.04, foot=0.15, uparm=0.19, farm=0.15, hand=0.095,
           spine=0.315, neck=0.035)
SEG_L = dict(SEG, thigh=0.235, shin=0.235, uparm=0.20, farm=0.16, hand=0.10, spine=0.335)

D = lambda **k: k
POSES = {
    "P00_base": dict(label="Base neutral stand", views=["front", "profileL", "rear", "q34"],
                     armL=D(fwd=0, out=9, bend=6), armR=D(fwd=0, out=9, bend=6),
                     legL=D(fwd=0, out=3.5, bend=0), legR=D(fwd=0, out=3.5, bend=0)),
    "P01_idle": dict(label="Combat idle", lean=6, twist=8,
                     armL=D(fwd=35, out=18, lo=(-0.35, 0.45, 0.85)), armR=D(fwd=25, out=14, lo=(-0.3, 0.5, 0.8)),
                     legL=D(fwd=16, out=9, bend=22), legR=D(fwd=-12, out=9, bend=18)),
    "P02_walk": dict(label="Walk (contact)", lean=3,
                     armL=D(fwd=-22, out=7, bend=12), armR=D(fwd=24, out=7, bend=22),
                     legL=D(fwd=26, out=3, bend=4), legR=D(fwd=-22, out=3, bend=14, toe=-25)),
    "P03_run": dict(label="Run", lean=16, lift=4,
                    armL=D(fwd=-45, out=8, bend=95), armR=D(fwd=55, out=8, bend=95),
                    legL=D(fwd=58, out=3, bend=80), legR=D(fwd=-32, out=3, bend=35, toe=-40)),
    "P04_pistol": dict(label="Pistol aim (one hand)", lean=4, twist=18, headYaw=-14,
                       armR=D(fwd=88, out=-6, bend=0, hint="up"), armL=D(fwd=8, out=16, bend=35),
                       legL=D(fwd=15, out=10, bend=10), legR=D(fwd=-12, out=10, bend=6)),
    "P05_rifle": dict(label="Rifle aim (shouldered)", lean=8, twist=28, headYaw=-20, headPitch=8,
                      armR=D(fwd=45, out=55, lo=(-0.6, 0.15, 0.8)), armL=D(fwd=75, out=-5, lo=(0.1, 0.1, 1.0)),
                      legL=D(fwd=16, out=9, bend=16), legR=D(fwd=-16, out=11, bend=10)),
    "P06_saber_guard": dict(label="Lightsaber two-hand guard", lean=6, twist=12, headYaw=-8,
                            armR=D(fwd=35, out=-10, lo=(-0.45, 0.25, 0.85)), armL=D(fwd=30, out=-15, lo=(-0.5, 0.3, 0.8)),
                            legL=D(fwd=22, out=13, bend=32), legR=D(fwd=-17, out=13, bend=26)),
    "P07_saber_overhead": dict(label="Lightsaber overhead strike", lean=-4, twist=6, headPitch=-6,
                               armR=D(fwd=150, out=-5, lo=(-0.3, 0.9, -0.3)), armL=D(fwd=145, out=-8, lo=(-0.35, 0.88, -0.3)),
                               legL=D(fwd=34, out=8, bend=42), legR=D(fwd=-30, out=8, bend=10)),
    "P08_force_push": dict(label="Force push", lean=12, twist=-18, headYaw=10,
                           armL=D(fwd=90, out=4, bend=0, hint="up"), armR=D(fwd=-18, out=22, bend=40),
                           legL=D(fwd=30, out=10, bend=36), legR=D(fwd=-26, out=10, bend=6)),
    "P09_punch": dict(label="Unarmed strike (cross)", lean=10, twist=26, headYaw=-14,
                      armR=D(fwd=90, out=-6, bend=0, hint="up"), armL=D(fwd=40, out=10, lo=(-0.3, 0.85, 0.4)),
                      legL=D(fwd=26, out=10, bend=30), legR=D(fwd=-26, out=10, bend=14, toe=-20)),
    "P10_kneel_cover": dict(label="Kneel / take cover", lean=14, headYaw=-6,
                            armR=D(fwd=42, out=10, bend=62), armL=D(fwd=52, out=-6, bend=74),
                            legL=D(fwd=82, out=8, bend=88, hint="down"), legR=D(fwd=-4, out=8, bend=95, toe=-60)),
    "P11_hit_react": dict(label="Hit reaction / stagger", lean=-16, roll=8, headPitch=-16, headYaw=10,
                          armL=D(fwd=30, out=52, bend=30), armR=D(fwd=-22, out=40, bend=24),
                          legL=D(fwd=24, out=10, bend=10), legR=D(fwd=-24, out=10, bend=26)),
    "P12_channel": dict(label="Channel / cast (two hands)", lean=0, headPitch=-6,
                        armL=D(fwd=68, out=36, bend=26, hint="up"), armR=D(fwd=68, out=36, bend=26, hint="up"),
                        legL=D(fwd=4, out=12, bend=10), legR=D(fwd=-4, out=12, bend=10)),
}
VIEWS = {"front": 0.0, "profileL": -90.0, "rear": 180.0, "q34": -55.0}


def rotX(v, a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    x, y, z = v
    return np.array([x, y * c - z * s, y * s + z * c])


def rotY(v, a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    x, y, z = v
    return np.array([x * c + z * s, y, -x * s + z * c])


def rotZ(v, a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    x, y, z = v
    return np.array([x * c - y * s, x * s + y * c, z])


def unit(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


def limb_dirs(spec, side, frame, kind):
    """Upper and lower segment directions (world) for a limb."""
    fwd, out, bend = spec.get("fwd", 0), spec.get("out", 0), spec.get("bend", 0)
    d = np.array([0.0, -1.0, 0.0])
    d = rotZ(d, side * out)          # abduct away from body (side=+1 left -> +x)
    d = rotX(d, -fwd)                # flex forward toward +Z
    up = frame(d)
    hint = spec.get("hint", "fwd" if kind == "arm" else "back")
    hv = {"fwd": [0, 0, 1], "back": [0, 0, -1], "up": [0, 1, 0], "down": [0, -1, 0]}[hint]
    hv = frame(np.array(hv, float))
    if "lo" in spec:  # explicit lower-segment direction in the torso frame (x mirrored for the right side)
        lx, ly, lz = spec["lo"]
        return up, unit(frame(np.array([side * lx, ly, lz], float)))
    perp = unit(hv - np.dot(hv, up) * up)
    b = math.radians(bend)
    lo = unit(up * math.cos(b) + perp * math.sin(b))
    return up, lo


def build(bt, height, pose):
    p = BODY_TYPES[bt]; seg = SEG_L if bt == "BT-L" else SEG
    Hh = height
    lean, twist, roll = pose.get("lean", 0), pose.get("twist", 0), pose.get("roll", 0)

    def pelvis_frame(v):
        return rotY(rotZ(v, -roll * 0.4), twist * 0.35)

    def chest_frame(v):
        return rotY(rotX(rotZ(v, -roll), -lean), twist)

    J = {}
    J["pelvis"] = np.array([0.0, 0.0, 0.0])
    for side, nm in ((1, "L"), (-1, "R")):
        J["hip" + nm] = pelvis_frame(np.array([side * p["hip"] * Hh, 0, 0]))
    spine_dir = chest_frame(np.array([0.0, 1.0, 0.0]))
    J["neck"] = J["pelvis"] + spine_dir * seg["spine"] * Hh
    J["midspine"] = J["pelvis"] + spine_dir * seg["spine"] * Hh * 0.5
    for side, nm in ((1, "L"), (-1, "R")):
        J["sho" + nm] = J["neck"] + chest_frame(np.array([side * p["sho"] * Hh, -0.02 * Hh, 0]))
        J["waist" + nm] = J["midspine"] + chest_frame(np.array([side * p["waist"] * Hh, 0, 0]))
    # head
    hy, hp = pose.get("headYaw", 0), pose.get("headPitch", 0)
    def head_frame(v):
        return chest_frame(rotY(rotX(v, -hp), hy))
    J["chin"] = J["neck"] + head_frame(np.array([0, seg["neck"] * Hh + 0.01 * Hh, 0.03 * Hh]))
    hc = J["neck"] + head_frame(np.array([0, (seg["neck"] + p["head"] * 0.55) * Hh, 0.01 * Hh]))
    J["headc"] = hc
    J["headtop"] = hc + head_frame(np.array([0, p["head"] * 0.5 * Hh, 0]))
    J["nose"] = hc + head_frame(np.array([0, -0.01 * Hh, 0.052 * Hh]))
    for side, nm in ((1, "L"), (-1, "R")):
        J["eye" + nm] = hc + head_frame(np.array([side * 0.018 * Hh, 0.012 * Hh, 0.044 * Hh]))
        J["ear" + nm] = hc + head_frame(np.array([side * 0.044 * Hh, 0.004 * Hh, -0.004 * Hh]))
    J["_headfwd"] = head_frame(np.array([0, 0, 1.0]))
    J["_headup"] = head_frame(np.array([0, 1.0, 0]))
    # arms
    for side, nm in ((1, "L"), (-1, "R")):
        up, lo = limb_dirs(pose["arm" + nm], side, chest_frame, "arm")
        J["elb" + nm] = J["sho" + nm] + up * seg["uparm"] * Hh
        J["wri" + nm] = J["elb" + nm] + lo * seg["farm"] * Hh
        J["hand" + nm] = J["wri" + nm] + lo * seg["hand"] * Hh
    # legs
    for side, nm in ((1, "L"), (-1, "R")):
        spec = pose["leg" + nm]
        up, lo = limb_dirs(spec, side, pelvis_frame, "leg")
        J["knee" + nm] = J["hip" + nm] + up * seg["thigh"] * Hh
        J["ank" + nm] = J["knee" + nm] + lo * seg["shin"] * Hh
        fdir = pelvis_frame(np.array([side * 0.12, 0, 1.0]))
        fdir = unit(np.array([fdir[0], 0, fdir[2]]))
        toe_pitch = spec.get("toe", 0)
        # foot: ankle down to heel-ish ground point, toe forward; pitch rotates toe down (push-off)
        fd = unit(fdir * math.cos(math.radians(toe_pitch)) + np.array([0, math.sin(math.radians(toe_pitch)), 0]))
        J["heel" + nm] = J["ank" + nm] + np.array([0, -seg["ankle"] * Hh, 0]) - fd * 0.03 * Hh
        J["toe" + nm] = J["ank" + nm] + np.array([0, -seg["ankle"] * Hh, 0]) + fd * (seg["foot"] - 0.03) * Hh
    # ground: lowest of heels/toes/knees at y=0
    ground_pts = [J[k][1] for k in ("heelL", "heelR", "toeL", "toeR", "kneeL", "kneeR")]
    shift = -min(ground_pts) + pose.get("lift", 0)
    for k in J:
        if not k.startswith("_"):
            J[k] = J[k] + np.array([0, shift, 0])
    return J


def project(J, yaw):
    P = {}
    for k, v in J.items():
        if k.startswith("_"):
            continue
        r = rotY(v, yaw)
        P[k] = (W / 2 + r[0] * PX_PER_CM, FLOOR - r[1] * PX_PER_CM, r[2])
    return P


def facing(J, yaw):
    return rotY(J["_headfwd"], yaw)


OP_ORDER = ["nose", "neck", "shoR", "elbR", "wriR", "shoL", "elbL", "wriL", "hipR", "kneeR", "ankR",
            "hipL", "kneeL", "ankL", "eyeR", "eyeL", "earR", "earL"]
OP_LIMBS = [(1, 2), (1, 5), (2, 3), (3, 4), (5, 6), (6, 7), (1, 8), (8, 9), (9, 10), (1, 11), (11, 12), (12, 13),
            (1, 0), (0, 14), (14, 16), (0, 15), (15, 17)]
OP_COLORS = [(255, 0, 0), (255, 85, 0), (255, 170, 0), (255, 255, 0), (170, 255, 0), (85, 255, 0), (0, 255, 0),
             (0, 255, 85), (0, 255, 170), (0, 255, 255), (0, 170, 255), (0, 85, 255), (0, 0, 255), (85, 0, 255),
             (170, 0, 255), (255, 0, 255), (255, 0, 170), (255, 0, 85)]


def visible_face(J, yaw):
    """Which face keypoints a camera sees (OpenPose omits hidden eyes/ears)."""
    f = facing(J, yaw)
    vis = {k: True for k in OP_ORDER}
    if f[2] < -0.2:  # facing away: hide nose/eyes
        vis["nose"] = vis["eyeL"] = vis["eyeR"] = False
    # hide the far eye/ear in profile-ish views
    for nm in ("L", "R"):
        side = 1 if nm == "L" else -1
        lat = rotY(J["_headfwd"], yaw)
        ear_dir = rotY(np.cross(J["_headup"], J["_headfwd"]) * -side, yaw)  # roughly lateral
        if ear_dir[2] < -0.55:
            vis["eye" + nm] = False
            vis["ear" + nm] = False
    return vis


def draw_openpose(J, yaw, size=(W, H)):
    P = project(J, yaw)
    vis = visible_face(J, yaw)
    img = Image.new("RGB", (size[0] * SS, size[1] * SS), (0, 0, 0))
    dr = ImageDraw.Draw(img)
    s = SS
    for i, (a, b) in enumerate(OP_LIMBS):
        ka, kb = OP_ORDER[a], OP_ORDER[b]
        if not (vis[ka] and vis[kb]):
            continue
        xa, ya, _ = P[ka]; xb, yb, _ = P[kb]
        col = tuple(int(c * 0.6) for c in OP_COLORS[i])
        dr.line([(xa * s, ya * s), (xb * s, yb * s)], fill=col, width=int(8 * s))
    for i, k in enumerate(OP_ORDER):
        if not vis[k]:
            continue
        x, y, _ = P[k]
        r = 5 * s
        dr.ellipse([x * s - r, y * s - r, x * s + r, y * s + r], fill=OP_COLORS[i])
    return img.resize(size, Image.LANCZOS)


def capsule_poly(a, b, ra, rb, n=10):
    a, b = np.array(a[:2]), np.array(b[:2])
    d = b - a
    L = np.linalg.norm(d)
    if L < 1e-6:
        d = np.array([0, 1.0]); L = 1e-6
    u = d / L; nrm = np.array([-u[1], u[0]])
    pts = []
    for t in np.linspace(-math.pi / 2, math.pi / 2, n):
        pts.append(b + rb * (u * math.cos(t) + nrm * math.sin(t)))
    for t in np.linspace(math.pi / 2, 3 * math.pi / 2, n):
        pts.append(a + ra * (u * math.cos(t) + nrm * math.sin(t)))
    return [tuple(p) for p in pts]


def draw_mannequin(J, bt, height, yaw, label=None, sub=None):
    p = BODY_TYPES[bt]; k = PX_PER_CM * height
    P = project(J, yaw)
    img = Image.new("RGB", (W * SS, H * SS), (236, 236, 232))
    dr = ImageDraw.Draw(img)
    s = SS
    sc = lambda pt: (pt[0] * s, pt[1] * s)
    # floor line + centre plumb
    dr.line([(40 * s, FLOOR * s), ((W - 40) * s, FLOOR * s)], fill=(150, 150, 146), width=2 * s)
    for gy in range(FLOOR, 0, -int(25 * PX_PER_CM)):
        dr.line([(40 * s, gy * s), (60 * s, gy * s)], fill=(180, 180, 176), width=1 * s)
    items = []  # (depth, kind, data)
    def seg(a, b, ra, rb, name):
        za = (P[a][2] + P[b][2]) / 2
        items.append((za, "cap", (P[a], P[b], ra * k * s, rb * k * s, name)))
    for nm in ("L", "R"):
        seg("hip" + nm, "knee" + nm, p["thigh"] * 0.5, p["shin"] * 0.55, "thigh")
        seg("knee" + nm, "ank" + nm, p["shin"] * 0.5, p["shin"] * 0.32, "shin")
        seg("heel" + nm, "toe" + nm, p["shin"] * 0.28, p["shin"] * 0.22, "foot")
        seg("sho" + nm, "elb" + nm, p["uarm"] * 0.5, p["farm"] * 0.5, "uarm")
        seg("elb" + nm, "wri" + nm, p["farm"] * 0.5, p["farm"] * 0.36, "farm")
        seg("wri" + nm, "hand" + nm, p["farm"] * 0.34, p["farm"] * 0.28, "hand")
    # torso polygon(s): chest and pelvis blocks
    tz = P["midspine"][2]
    items.append((tz, "poly", [P["shoL"], P["waistL"], P["hipL"], P["hipR"], P["waistR"], P["shoR"]]))
    seg("neck", "chin", p["neck"] * 0.5, p["neck"] * 0.5, "neck")
    items.append((P["headc"][2] + 1e-3, "head", None))
    items.sort(key=lambda t: t[0])
    zs = [t[0] for t in items]; zmin, zmax = min(zs), max(zs)
    for z, kind, data in items:
        t = (z - zmin) / (zmax - zmin + 1e-9)
        shade = int(150 + 70 * t)
        fill = (shade, shade, shade - 4); line = (40, 44, 52)
        if kind == "cap":
            a, b, ra, rb, name = data
            poly = capsule_poly(sc(a), sc(b), ra, rb)
            dr.polygon(poly, fill=fill, outline=line, width=int(2.2 * s))
            dr.line([sc(a)[:2], sc(b)[:2]], fill=(200, 60, 40), width=int(1.4 * s))
        elif kind == "poly":
            pts = [sc(q) for q in data]
            # pad outward a little so the torso has volume
            cx = sum(q[0] for q in pts) / len(pts); cy = sum(q[1] for q in pts) / len(pts)
            pts = [(cx + (q[0] - cx) * 1.12, cy + (q[1] - cy) * 1.04) for q in pts]
            dr.polygon(pts, fill=fill, outline=line, width=int(2.4 * s))
            dr.line([sc(P["neck"]), sc(P["midspine"]), sc(P["pelvis"])], fill=(200, 60, 40), width=int(1.4 * s))
            dr.line([sc(P["shoL"]), sc(P["shoR"])], fill=(200, 60, 40), width=int(1.2 * s))
            dr.line([sc(P["hipL"]), sc(P["hipR"])], fill=(200, 60, 40), width=int(1.2 * s))
        elif kind == "head":
            hc = P["headc"]; r = p["head"] * 0.5 * k * s
            cx, cy = hc[0] * s, hc[1] * s
            dr.ellipse([cx - r * 0.78, cy - r, cx + r * 0.78, cy + r * 0.92], fill=(shade, shade, shade - 4),
                       outline=line, width=int(2.4 * s))
            f = facing(J, yaw)
            if f[2] > -0.2:
                # facing cross: vertical centre + eye line, shifted by facing direction
                ox = f[0] * r * 0.62
                dr.line([(cx + ox, cy - r * 0.9), (cx + ox, cy + r * 0.85)], fill=(40, 90, 200), width=int(1.6 * s))
                dr.line([(cx - r * 0.75 + ox * 0.4, cy + r * 0.05), (cx + r * 0.75 + ox * 0.4, cy + r * 0.05)],
                        fill=(40, 90, 200), width=int(1.6 * s))
            # nose direction tick
            nx, ny = P["nose"][0] * s, P["nose"][1] * s
            dr.line([(cx, cy), (nx, ny)], fill=(40, 90, 200), width=int(2 * s))
    for kk in ("shoL", "shoR", "elbL", "elbR", "wriL", "wriR", "hipL", "hipR", "kneeL", "kneeR", "ankL", "ankR"):
        x, y, _ = P[kk]; r = 4.2 * s
        col = (30, 140, 80) if kk.endswith("L") else (180, 60, 160)
        dr.ellipse([x * s - r, y * s - r, x * s + r, y * s + r], fill=col)
    img = img.resize((W, H), Image.LANCZOS)
    if label:
        d2 = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("arial.ttf", 22); font2 = ImageFont.truetype("arial.ttf", 16)
        except OSError:
            font = font2 = ImageFont.load_default()
        d2.text((20, 16), label, fill=(20, 20, 20), font=font)
        if sub:
            d2.text((20, 44), sub, fill=(70, 70, 70), font=font2)
        d2.text((20, H - 30), "green = character's LEFT   magenta = RIGHT   blue = face direction   floor y=984, 3.6 px/cm",
                fill=(90, 90, 90), font=font2)
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = {"canvas": [W, H], "floorY": FLOOR, "pxPerCm": PX_PER_CM, "views": VIEWS,
            "axes": "+Y up, +Z character forward, +X character's anatomical left",
            "openposeOrder": OP_ORDER, "bodyTypes": BODY_TYPES, "characters": CHARACTERS, "poses": {}}
    for pid, pose in POSES.items():
        views = pose.get("views", ["q34"])
        data["poses"][pid] = {"label": pose["label"], "params": {k: v for k, v in pose.items() if k != "views"},
                              "views": views, "bodyTypes": {}}
        for bt, bp in BODY_TYPES.items():
            J = build(bt, bp["ref_h"], pose)
            entry = {"joints3d_cm": {k: [round(float(c), 2) for c in v] for k, v in J.items() if not k.startswith("_")},
                     "views": {}}
            for vw in views:
                yaw = VIEWS[vw]
                P = project(J, yaw)
                entry["views"][vw] = {kk: [round(P[kk][0], 1), round(P[kk][1], 1)] for kk in P}
                d = OUT / bt / vw; d.mkdir(parents=True, exist_ok=True)
                draw_mannequin(J, bt, bp["ref_h"], yaw, f"{pid}  {pose['label']}",
                               f"{bt} (ref {bp['ref_h']} cm)  view: {vw}").save(d / f"{pid}_{bt}_{vw}_wire.png")
                draw_mannequin(J, bt, bp["ref_h"], yaw).save(d / f"{pid}_{bt}_{vw}_mannequin.png")
                draw_openpose(J, yaw).save(d / f"{pid}_{bt}_{vw}_openpose.png")
            data["poses"][pid]["bodyTypes"][bt] = entry
    (OUT / "poses.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    # character-specific mannequins for the base pose (true heights, shared scale)
    cd = OUT / "characters"; cd.mkdir(exist_ok=True)
    for ch, (bt, hgt) in CHARACTERS.items():
        for pid in ("P00_base",):
            J = build(bt, hgt, POSES[pid])
            for vw in POSES[pid]["views"]:
                draw_mannequin(J, bt, hgt, VIEWS[vw]).save(cd / f"{pid}_{ch}_{vw}_mannequin.png")
                draw_openpose(J, VIEWS[vw]).save(cd / f"{pid}_{ch}_{vw}_openpose.png")
    print("ok")


if __name__ == "__main__":
    main()
