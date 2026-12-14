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
# ---- Pose library v0.2 (owner reference sheets 2026-12-13: lightsaber forms I-VII, blaster/rifle sketches, archer,
# staff, dynamic-pose sheet). Arm specs: FK (fwd/out/bend or lo) | {"ik": "W"/"W2"/"V"/"V2"} hand on a weapon grip |
# {"target": (x,y,z)} hand target. Targets/grips are fractions of height in the pelvis frame (origin = pelvis,
# +x character's left, +y up, +z forward). Weapons are drawn only on the review wireframes (they are a separate
# `weapon_main`/`weapon_off` layer); the generation mannequins carry empty gripping hands.
POLE_R, POLE_L = (-1, -0.6, -0.3), (1, -0.6, -0.3)
LEGS_STD = dict(legL=D(fwd=14, out=10, bend=16), legR=D(fwd=-14, out=10, bend=12))
LEGS_WIDE = dict(legL=D(fwd=16, out=17, bend=38), legR=D(fwd=-16, out=17, bend=36))
POSES = {
    "P00_base": dict(label="Base neutral stand", group="base", views=["front", "profileL", "rear", "q34"],
                     armL=D(fwd=0, out=9, bend=6), armR=D(fwd=0, out=9, bend=6),
                     legL=D(fwd=0, out=3.5, bend=0), legR=D(fwd=0, out=3.5, bend=0)),
    # --- movement
    "M01_idle": dict(label="Combat idle", group="movement", lean=6, twist=8,
                     armL=D(fwd=35, out=18, lo=(-0.35, 0.45, 0.85)), armR=D(fwd=25, out=14, lo=(-0.3, 0.5, 0.8)),
                     legL=D(fwd=16, out=9, bend=22), legR=D(fwd=-12, out=9, bend=18)),
    "M02_walk": dict(label="Walk (contact)", group="movement", lean=3,
                     armL=D(fwd=-22, out=7, bend=12), armR=D(fwd=24, out=7, bend=22),
                     legL=D(fwd=26, out=3, bend=4), legR=D(fwd=-22, out=3, bend=14, toe=-25)),
    "M03_run": dict(label="Sprint", group="movement", lean=20, lift=6,
                    armL=D(fwd=-50, out=8, bend=95), armR=D(fwd=60, out=8, bend=100),
                    legL=D(fwd=65, out=3, bend=90), legR=D(fwd=-38, out=3, bend=40, toe=-45)),
    "M04_leap": dict(label="Leap", group="movement", lean=12, lift=45,
                     armL=D(fwd=125, out=30, bend=20), armR=D(fwd=-45, out=30, bend=20),
                     legL=D(fwd=70, out=4, bend=25), legR=D(fwd=-30, out=6, bend=105, toe=-40)),
    "M05_sneak": dict(label="Stealth crouch", group="movement", lean=35, headPitch=-25,
                      armL=D(fwd=70, out=10, bend=40), armR=D(fwd=20, out=15, bend=60),
                      legL=D(fwd=70, out=12, bend=110), legR=D(fwd=10, out=12, bend=120, toe=-50)),
    "M06_kneel_cover": dict(label="Kneel / take cover", group="movement", lean=14, headYaw=-6,
                            armR=D(fwd=42, out=10, bend=62), armL=D(fwd=52, out=-6, bend=74),
                            legL=D(fwd=82, out=8, bend=88, hint="down"), legR=D(fwd=-4, out=8, bend=95, toe=-60)),
    "M07_hit_react": dict(label="Hit reaction / stagger", group="movement", lean=-16, roll=8, headPitch=-16,
                          headYaw=10, armL=D(fwd=30, out=52, bend=30), armR=D(fwd=-22, out=40, bend=24),
                          legL=D(fwd=24, out=10, bend=10), legR=D(fwd=-24, out=10, bend=26)),
    # --- blasters
    "B01_pistol": dict(label="Blaster pistol aim (one hand)", group="blaster", lean=4, twist=18, headYaw=-14,
                       weapon=D(kind="pistol", grip=(-0.06, 0.29, 0.50), dir=(0, 0.04, 1), hands="R"),
                       armR=D(ik="W", pole=POLE_R), armL=D(fwd=8, out=16, bend=35),
                       legL=D(fwd=15, out=10, bend=10), legR=D(fwd=-12, out=10, bend=6)),
    "B02_dual_pistols": dict(label="Dual blaster pistols", group="blaster", lean=6, twist=8, headYaw=-6,
                             weapon=D(kind="pistol", grip=(-0.10, 0.30, 0.50), dir=(0, 0.04, 1), hands="R"),
                             weapon2=D(kind="pistol", grip=(0.48, 0.32, 0.16), dir=(1, 0.05, 0.2), hands="L"),
                             armR=D(ik="W", pole=POLE_R), armL=D(ik="V", pole=(0.2, -1, -0.4)), **LEGS_WIDE),
    "B03_rifle": dict(label="Blaster rifle, shouldered aim", group="blaster", lean=8, twist=30, headYaw=-18,
                      headPitch=8, weapon=D(kind="rifle", grip=(-0.07, 0.24, 0.14), dir=(0.04, 0, 1), hands="RL"),
                      armR=D(ik="W", pole=(-1, -0.3, 0)), armL=D(ik="W2", pole=(0.3, -1, 0)),
                      legL=D(fwd=16, out=9, bend=16), legR=D(fwd=-16, out=11, bend=10)),
    "B04_run_and_shoot": dict(label="Run and shoot (rifle)", group="blaster", lean=14, twist=24, headYaw=-14, lift=2,
                              weapon=D(kind="rifle", grip=(-0.06, 0.20, 0.18), dir=(0.04, 0, 1), hands="RL"),
                              armR=D(ik="W", pole=(-1, -0.3, 0)), armL=D(ik="W2", pole=(0.3, -1, 0)),
                              legL=D(fwd=40, out=4, bend=50), legR=D(fwd=-25, out=4, bend=30, toe=-30)),
    # --- lightsaber forms
    "S1_shii_cho": dict(label="Form I Shii-Cho: high vertical guard", group="lightsaber", headYaw=-5,
                        weapon=D(kind="saber", grip=(-0.08, 0.20, 0.18), dir=(0.05, 1, 0.08), hands="RL"),
                        armR=D(ik="W", pole=POLE_R), armL=D(ik="W2", pole=POLE_L), **LEGS_STD),
    "S2_makashi": dict(label="Form II Makashi: one-hand fencing extension", group="lightsaber", lean=4, twist=40,
                       headYaw=-32, weapon=D(kind="saber", grip=(-0.02, 0.22, 0.44), dir=(0, 0.22, 1), hands="R"),
                       armR=D(ik="W", pole=(-1, -1, 0)), armL=D(target=(0.20, 0.42, -0.24), pole=(1, -0.3, 0)),
                       legR=D(fwd=28, out=5, bend=28), legL=D(fwd=-18, out=14, bend=22)),
    "S3_soresu": dict(label="Form III Soresu: compact defensive guard", group="lightsaber", lean=10,
                      weapon=D(kind="saber", grip=(0.0, 0.12, 0.20), dir=(0.6, 0.75, 0.25), hands="RL"),
                      armR=D(ik="W", pole=(-1, -1, 0)), armL=D(ik="W2", pole=(1, -1, 0)), **LEGS_WIDE),
    "S4_ataru": dict(label="Form IV Ataru: aerial leap strike", group="lightsaber", lean=12, lift=50,
                     weapon=D(kind="saber", grip=(0.0, 0.52, 0.04), dir=(0.0, 0.35, -1), hands="RL"),
                     armR=D(ik="W", pole=(-1, 0, 0.3)), armL=D(ik="W2", pole=(1, 0, 0.3)),
                     legL=D(fwd=85, out=8, bend=115), legR=D(fwd=25, out=10, bend=105, toe=-30)),
    "S5_shien_djem_so": dict(label="Form V Shien / Djem So: high power guard", group="lightsaber", headPitch=-4,
                             weapon=D(kind="saber", grip=(-0.06, 0.52, 0.10), dir=(1, 0.12, 0.2), hands="RL"),
                             armR=D(ik="W", pole=(-1, 0, 0)), armL=D(ik="W2", pole=(1, 0, 0)),
                             legL=D(fwd=12, out=13, bend=16), legR=D(fwd=-12, out=13, bend=12)),
    "S6_niman": dict(label="Form VI Niman: balanced low extension, open off-hand", group="lightsaber", twist=10,
                     weapon=D(kind="saber", grip=(-0.16, 0.06, 0.30), dir=(-0.25, -0.35, 1), hands="R"),
                     armR=D(ik="W", pole=(-1, -1, 0)), armL=D(fwd=35, out=30, bend=25),
                     legL=D(fwd=18, out=10, bend=16), legR=D(fwd=-12, out=10, bend=10)),
    "S7_juyo_vaapad": dict(label="Form VII Juyo / Vaapad: aggressive lunge thrust", group="lightsaber", lean=25,
                           twist=10, headPitch=-15,
                           weapon=D(kind="saber", grip=(-0.02, 0.05, 0.42), dir=(0, 0.15, 1), hands="RL"),
                           armR=D(ik="W", pole=(-1, -1, 0)), armL=D(ik="W2", pole=(1, -1, 0)),
                           legL=D(fwd=55, out=8, bend=80), legR=D(fwd=-40, out=8, bend=8, toe=-30)),
    # --- Force
    "F01_force_push": dict(label="Force push", group="force", lean=12, twist=-18, headYaw=10,
                           armL=D(fwd=90, out=4, bend=0, hint="up"), armR=D(fwd=-18, out=22, bend=40),
                           legL=D(fwd=30, out=10, bend=36), legR=D(fwd=-26, out=10, bend=6)),
    "F02_channel": dict(label="Channel / cast (two hands)", group="force", headPitch=-6,
                        armL=D(fwd=68, out=36, bend=26, hint="up"), armR=D(fwd=68, out=36, bend=26, hint="up"),
                        legL=D(fwd=4, out=12, bend=10), legR=D(fwd=-4, out=12, bend=10)),
    # --- unarmed / other weapons
    "U01_punch": dict(label="Unarmed strike (cross)", group="melee", lean=10, twist=26, headYaw=-14,
                      armR=D(fwd=90, out=-6, bend=0, hint="up"), armL=D(fwd=40, out=10, lo=(-0.3, 0.85, 0.4)),
                      legL=D(fwd=26, out=10, bend=30), legR=D(fwd=-26, out=10, bend=14, toe=-20)),
    "U02_staff_guard": dict(label="Staff guard (two hands, spread grip)", group="melee", lean=6,
                            weapon=D(kind="staff", grip=(-0.17, 0.12, 0.20), dir=(1, 0.35, 0.15), hands="RL"),
                            armR=D(ik="W", pole=(-1, -1, 0)), armL=D(ik="W2", pole=(1, -1, 0)), **LEGS_WIDE),
    "U03_bow_draw": dict(label="Bow full draw", group="ranged", twist=-50, headYaw=42,
                         weapon=D(kind="bow", grip=(0.02, 0.30, 0.52), dir=(0, 1, 0.05), hands="L"),
                         armL=D(ik="W", pole=(1, -0.5, 0)), armR=D(target=(-0.06, 0.36, 0.06), pole=(-1, 0.3, -0.6)),
                         legL=D(fwd=14, out=14, bend=10), legR=D(fwd=-14, out=14, bend=8)),
}
SECOND_HAND = {"saber": -0.075, "rifle": 0.17, "staff": 0.30, "pistol": 0.0, "bow": 0.0}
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
    # weapons (grip points in the pelvis frame, fractions of height)
    for wk, tag in (("weapon", "W"), ("weapon2", "V")):
        if wk in pose:
            w = pose[wk]
            g = J["pelvis"] + pelvis_frame(np.array(w["grip"], float) * Hh)
            d = unit(pelvis_frame(np.array(w["dir"], float)))
            J["_" + tag] = g
            J["_" + tag + "2"] = g + d * SECOND_HAND[w["kind"]] * Hh
            J["_" + tag + "dir"] = d
    # arms
    for side, nm in ((1, "L"), (-1, "R")):
        spec = pose["arm" + nm]
        if "ik" in spec or "target" in spec:
            S = J["sho" + nm]
            T = J["_" + spec["ik"]] if "ik" in spec else J["pelvis"] + pelvis_frame(np.array(spec["target"], float) * Hh)
            a_, b_ = seg["uparm"] * Hh, seg["farm"] * Hh
            v = T - S; dist = min(np.linalg.norm(v), (a_ + b_) * 0.999); u = unit(v)
            pole = unit(pelvis_frame(np.array(spec.get("pole", (side, -0.6, -0.3)), float)))
            pv = unit(pole - np.dot(pole, u) * u)
            cos_a = (a_ * a_ + dist * dist - b_ * b_) / (2 * a_ * dist)
            ang = math.acos(max(-1.0, min(1.0, cos_a)))
            J["elb" + nm] = S + a_ * (math.cos(ang) * u + math.sin(ang) * pv)
            J["wri" + nm] = S + u * dist
            lo = unit(J["wri" + nm] - J["elb" + nm])
        else:
            up, lo = limb_dirs(spec, side, chest_frame, "arm")
            J["elb" + nm] = J["sho" + nm] + up * seg["uparm"] * Hh
            J["wri" + nm] = J["elb" + nm] + lo * seg["farm"] * Hh
        J["hand" + nm] = J["wri" + nm] + lo * seg["hand"] * Hh
    # snap weapon guides to the hand that actually holds them (targets may be out of reach)
    for wk, tag in (("weapon", "W"), ("weapon2", "V")):
        if wk in pose:
            main = pose[wk]["hands"][0]
            off = J["_" + tag + "2"] - J["_" + tag]
            J["_" + tag] = J["hand" + main] - J["_" + tag + "dir"] * 0.0 + (J["wri" + main] - J["hand" + main]) * 0.4
            J["_" + tag + "2"] = J["_" + tag] + off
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
        if not k.startswith("_") or k in ("_W", "_W2", "_V", "_V2"):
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


def draw_mannequin(J, bt, height, yaw, label=None, sub=None, pose=None):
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
    if pose is not None:
        draw_weapons(dr, J, pose, height, yaw)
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


def draw_weapons(dr, J, pose, Hh, yaw):
    """Weapon guides for the review wireframe only (weapons are their own layer)."""
    s = SS
    def pj(v):
        r = rotY(v, yaw)
        return (W / 2 + r[0] * PX_PER_CM) * s, (FLOOR - r[1] * PX_PER_CM) * s
    for wk, tag in (("weapon", "W"), ("weapon2", "V")):
        if wk not in pose:
            continue
        kind = pose[wk]["kind"]; g = J["_" + tag]; d = J["_" + tag + "dir"]
        def bar(a, b, col, wd):
            dr.line([pj(a), pj(b)], fill=col, width=int(wd * s))
        if kind == "saber":
            bar(g - d * 0.12 * Hh, g + d * 0.03 * Hh, (60, 60, 66), 7)
            bar(g + d * 0.03 * Hh, g + d * 0.58 * Hh, (120, 200, 255), 9)
            bar(g + d * 0.03 * Hh, g + d * 0.58 * Hh, (235, 250, 255), 3)
        elif kind == "pistol":
            bar(g - d * 0.02 * Hh, g + d * 0.16 * Hh, (50, 50, 56), 9)
            bar(g, g + np.array([0, -0.06 * Hh, 0]) - d * 0.02 * Hh, (50, 50, 56), 6)
        elif kind == "rifle":
            bar(g - d * 0.22 * Hh, g + d * 0.46 * Hh, (50, 50, 56), 9)
        elif kind == "staff":
            bar(g - d * 0.40 * Hh, g + d * 0.72 * Hh, (110, 80, 50), 7)
        elif kind == "bow":
            fwd = unit(J["_" + tag + "dir"])
            back = unit(J["handR"] - g)
            pts = []
            for t in np.linspace(-1, 1, 15):
                pts.append(pj(g + d * t * 0.36 * Hh + back * (1 - t * t) * -0.05 * Hh))
            dr.line(pts, fill=(90, 60, 40), width=int(6 * s))
            for end in (pts[0], pts[-1]):
                dr.line([end, pj(J["handR"])], fill=(120, 120, 120), width=int(1.5 * s))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = {"canvas": [W, H], "floorY": FLOOR, "pxPerCm": PX_PER_CM, "views": VIEWS,
            "axes": "+Y up, +Z character forward, +X character's anatomical left",
            "openposeOrder": OP_ORDER, "bodyTypes": BODY_TYPES, "characters": CHARACTERS, "poses": {}, "version": "0.2"}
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
                               f"{bt} (ref {bp['ref_h']} cm)  view: {vw}", pose=pose).save(d / f"{pid}_{bt}_{vw}_wire.png")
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
