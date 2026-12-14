"""Thin-slice motion test: Aero 8-frame in-place walk (profileL, facing screen-left) on the fixed bind rig, with
modular gear riding the same skeleton:
  * body: layered 2D linear-blend skinning (far arm, far leg, torso, near leg, near arm) of the approved base pixels.
    Torso pixels uncovered by a swinging arm come from an "armless" Qwen fill plate (used ONLY inside the arm region).
  * tunic s82001: its own layer, skinned with the same bones (bodice = pelvis/spine, skirt = blend of pelvis + both
    thighs so the cloth flexes).
  * belt: strap rigid to the pelvis; hardware re-placed every frame at its transformed socket at fixed pixel size;
    the holster may rotate rigidly about its socket. Nothing rigid is ever scaled or bent.
Frame 0 is the bind (standing) pose, i.e. zero deltas, reproducing the base. Frames 1-8 are the walk.
Outputs in paperdoll/rig/walk_aero/: frames, sprite sheets (PNG), looping animated WebP, per-frame anchors JSON."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_pauldron as P
import pd_rig as RG

R = P.R; REG = P.REG; FLOOR = REG["floorY"]; PX = REG["pxPerCm"]
CH, VIEW = "aero", "profileL"
import os
OUT = R / "rig" / os.environ.get("WALK_OUT", "walk_aero"); (OUT / "frames").mkdir(parents=True, exist_ok=True)
RIG = json.load(open(R / "rig" / f"rig_{CH}.json"))["views"][VIEW]
J0 = {k: np.array(v, float) for k, v in RIG["joints"].items()}
H = REG["characters"][CH]["heightCm"] * PX

# ---------------------------------------------------------------- cycle (degrees; + = swing toward facing = screen-left)
THIGH = [20, 14, 2, -10, -18, -12, 8, 18]
KNEE = [3, 15, 8, 14, 15, 40, 55, 20]          # flexion; v2: terminal-stance 5->14 evens the pelvis bob (owner saw a slight limp in v1)
FOOT = [12, 0, 0, -6, -20, -18, -4, 6]         # absolute foot pitch: + = toe up
LEAN = 2.5                                     # forward trunk lean during the walk


def pose(f):
    """f = None -> bind; else 0..7 walk frame. Returns dict of absolute bone angles (deg) and lean."""
    if f is None:
        z = dict.fromkeys(["thigh_L", "shin_L", "foot_L", "thigh_R", "shin_R", "foot_R", "upperarm_L", "forearm_L",
                           "upperarm_R", "forearm_R"], 0.0); z["lean"] = 0.0; return z
    g = (f + 4) % 8
    a = {"lean": LEAN}
    for side, k in (("L", f), ("R", g)):           # near (L) leg leads frame 0; far (R) leg half a cycle later
        a[f"thigh_{side}"] = THIGH[k]; a[f"shin_{side}"] = THIGH[k] - KNEE[k]; a[f"foot_{side}"] = FOOT[k]
    for side, leg in (("L", "R"), ("R", "L")):     # each arm swings with the opposite leg
        up = 0.62 * a[f"thigh_{leg}"]
        a[f"upperarm_{side}"] = up; a[f"forearm_{side}"] = up + 8 + max(0.0, up) * 0.9
    return a


def rot(deg):
    t = np.radians(deg); c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])      # image coords, y down: +deg moves (0,1) toward -x (screen-left)


def M(R2, pivot_new, pivot_old):
    A = np.eye(3); A[:2, :2] = R2; A[:2, 2] = pivot_new - R2 @ pivot_old; return A


def ap(A, p): return A[:2, :2] @ p + A[:2, 2]


def solve(f, bob=0.0):
    a = pose(f); T = {}
    root_new = J0["root"] + np.array([0, bob])
    T["pelvis"] = M(rot(a["lean"]), root_new, J0["root"])
    for s in "LR":
        hip = ap(T["pelvis"], J0[f"hip_{s}"])
        T[f"thigh_{s}"] = M(rot(a[f"thigh_{s}"]), hip, J0[f"hip_{s}"])
        knee = ap(T[f"thigh_{s}"], J0[f"knee_{s}"])
        T[f"shin_{s}"] = M(rot(a[f"shin_{s}"]), knee, J0[f"knee_{s}"])
        ank = ap(T[f"shin_{s}"], J0[f"ankle_{s}"])
        T[f"foot_{s}"] = M(rot(a[f"foot_{s}"]), ank, J0[f"ankle_{s}"])    # foot points screen-left: +pitch = toe up
        sh = ap(T["pelvis"], J0[f"shoulder_{s}"])
        T[f"upperarm_{s}"] = M(rot(a["lean"] + a[f"upperarm_{s}"]), sh, J0[f"shoulder_{s}"])
        el = ap(T[f"upperarm_{s}"], J0[f"elbow_{s}"])
        T[f"forearm_{s}"] = M(rot(a["lean"] + a[f"forearm_{s}"]), el, J0[f"elbow_{s}"])
    return T


def solve_grounded(f):
    if f is None: return solve(None), 0.0
    T = solve(f)
    low = max(max(ap(T[f"foot_{s}"], J0[f"heel_{s}"])[1], ap(T[f"foot_{s}"], J0[f"toe_{s}"])[1]) for s in "LR")
    bob = (FLOOR - 2) - low
    return solve(f, bob), bob


# ---------------------------------------------------------------- images
def rgba(p): return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32) / 255.0


def reg_plate(path):
    t = REG["characters"][CH]["views"][VIEW]["panelToGW1"]; s = t["scale"]
    im = Image.open(path).convert("RGB").crop((512, 0, 1024, 960)).resize((round(512 * s), round(960 * s)), Image.LANCZOS)
    c = Image.new("RGB", (1024, 1024), (255, 255, 255)); c.paste(im, (t["dx"], t["dy"]))
    a = np.asarray(c).astype(np.float32) / 255.0
    bg = np.median(np.concatenate([a[t["dy"] + 5:t["dy"] + 40, t["dx"] + 5:t["dx"] + 40].reshape(-1, 3)]), 0)
    fg = (np.abs(a - bg).sum(2) > 0.10).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, 8); k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    fg = lab == k
    cnt, _ = cv2.findContours(fg.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    fill = np.zeros((1024, 1024), np.uint8); cv2.drawContours(fill, cnt, -1, 1, -1)
    return np.dstack([a, fill.astype(np.float32)])


YY, XX = np.mgrid[0:1024, 0:1024].astype(np.float32)


def smooth(m, k=5): return cv2.GaussianBlur(m.astype(np.float32), (k, k), 0)


def build_layers():
    base = rgba(R / "selected" / f"{CH}_s{REG['characters'][CH]['seed']}_{VIEW}_GW1.png")
    bare = reg_plate(R / "rig" / "pd_rig_aero_armless_bare_s85001_00.png")
    tplate = reg_plate(R / "rig" / "pd_rig_aero_armless_tunic82001_s85001_00.png")
    tun = rgba(R / "equipment" / "layers" / f"tunic_{CH}_s82001_{VIEW}_GW1.png")
    arm = P.gw1_mask(CH, VIEW)
    arm_l = cv2.dilate(arm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    hand = cv2.dilate(arm.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0    # fingertips escape the occluder mask
    hand[:int(J0["wrist_L"][1]) - 10] = False
    arm_l |= hand & (base[..., 3] > 0.5) & (np.abs(base[..., :3] - bare[..., :3]).sum(2) > 0.10)
    arm = arm | hand
    armA = smooth(arm_l & (base[..., 3] > 0.5), 3) * base[..., 3]
    fillzone = cv2.dilate(arm.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    # torso plate: base pixels outside the arm region, armless fill inside it
    body = base.copy()
    fz = smooth(fillzone, 9)[..., None]
    body[..., :3] = base[..., :3] * (1 - fz) + bare[..., :3] * fz
    near_bg = (bare[..., :3].min(2) > 0.80) & (np.ptp(bare[..., :3], axis=2) < 0.07)   # plate background (light neutral grey)
    bare_a = (bare[..., 3] > 0.5) & ~near_bg
    bare_a = cv2.morphologyEx(bare_a.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    body[..., 3] = np.where(fillzone, np.maximum(bare_a * 1.0, base[..., 3] * ~arm_l), base[..., 3])
    # tunic: extracted layer outside the arm region; inside it, tunic pixels from the armless tunic plate
    is_tunic = (np.abs(tplate[..., :3] - bare[..., :3]).sum(2) > 0.16) & (tplate[..., 3] > 0.5)
    is_tunic = cv2.morphologyEx(is_tunic.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    is_tunic = cv2.morphologyEx(is_tunic, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
    cnt, _ = cv2.findContours(is_tunic, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    is_tunic = np.zeros_like(is_tunic); cv2.drawContours(is_tunic, cnt, -1, 1, -1)   # tan cloth ~ skin: fill holes
    is_tunic = (is_tunic > 0) & (tplate[..., 3] > 0.5)
    tun = tun.copy()
    same_as_body = (np.abs(tun[..., :3] - base[..., :3]).sum(2) < 0.08) & (base[..., 3] > 0.5)   # extraction fringe = bare body pixels
    same_as_body = cv2.morphologyEx(same_as_body.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    hsv = cv2.cvtColor((tun[..., :3] * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    hem_skin = (hsv[..., 2] > 212) & (hsv[..., 1] > 78) & (YY > J0["hip_L"][1] + 45)   # thigh skin caught at the hem (skin V~228, cloth V~184)
    hem_skin = cv2.morphologyEx(hem_skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    tun[..., 3] *= ~(same_as_body | hem_skin)
    tun[..., 3] *= tun[..., 3] >= 0.2                     # drop faint extraction haze
    tb = tun.copy()
    tb[..., :3] = np.where(fillzone[..., None], tplate[..., :3], tun[..., :3])
    cap = np.zeros_like(arm_l); cap[:int(J0["shoulder_L"][1]) + 45] = True   # sleeve cap stays on the bodice too
    tb[..., :3] = np.where((fillzone & cap & (tun[..., 3] > 0.5))[..., None], tun[..., :3], tb[..., :3])
    tb[..., 3] = np.where(fillzone, np.maximum(is_tunic * 1.0, tun[..., 3] * cap), tun[..., 3] * (~arm_l))
    sleeve = tun.copy(); sleeve[..., 3] = tun[..., 3] * arm_l
    sleeve[int(J0["wrist_L"][1]) - 4:, :, 3] = 0          # cuff ends at the wrist: the hand belongs to the body
    near_arm = base.copy(); near_arm[..., 3] = armA
    return dict(base=base, body=body, tunic=tb, sleeve=sleeve, arm=near_arm, sleeve_px=int((sleeve[..., 3] > 0.5).sum()))


# ---------------------------------------------------------------- skinning


def ramp(y, a, b): return np.clip((y - a) / max(1e-3, b - a), 0, 1)


def leg_weights(s, top_pelvis=True):
    hip, knee, ank = J0[f"hip_{s}"][1], J0[f"knee_{s}"][1], J0[f"ankle_{s}"][1]
    y = YY
    w_th = ramp(y, hip - 30, hip + 25) if top_pelvis else np.ones_like(y)
    w_sh = ramp(y, knee - 22, knee + 22)
    w_ft = ramp(y, ank - 6, ank + 10)
    return {"pelvis": 1 - w_th, f"thigh_{s}": w_th * (1 - w_sh), f"shin_{s}": w_th * w_sh * (1 - w_ft), f"foot_{s}": w_th * w_sh * w_ft}


def arm_weights(s):
    sh, el = J0[f"shoulder_{s}"][1], J0[f"elbow_{s}"][1]
    w_up = ramp(YY, sh - 40, sh - 8)
    w_fo = ramp(YY, el - 14, el + 14)
    return {"pelvis": 1 - w_up, f"upperarm_{s}": w_up * (1 - w_fo), f"forearm_{s}": w_up * w_fo}


def skirt_weights():
    hip = J0["hip_L"][1]; hem = J0["knee_L"][1] - 60
    r = ramp(YY, hip - 10, hem)
    return {"pelvis": 1 - 0.75 * r, "thigh_L": 0.45 * r, "thigh_R": 0.30 * r}


def warp(layer, W, T, iters=7):
    """Inverse linear-blend skinning: find for every output pixel p a rest point s with sum_i w_i(s) T_i(s) = p.
    Initial guess per pixel from the bone whose inverse lands where its own weight x alpha is strongest; then
    fixed-point iterations s <- sum_i w_i(s) T_i^-1(p)."""
    names = list(W)
    W = {n: np.asarray(w, np.float32) for n, w in W.items()}; layer = layer.astype(np.float32)
    Wst = np.stack([W[n] for n in names], 0).astype(np.float32)
    inv = [np.linalg.inv(T[n]) for n in names]
    cand = [((A[0, 0] * XX + A[0, 1] * YY + A[0, 2]).astype(np.float32), (A[1, 0] * XX + A[1, 1] * YY + A[1, 2]).astype(np.float32)) for A in inv]
    al = layer[..., 3]
    best = np.full(XX.shape, -1.0, np.float32); sx = XX.copy(); sy = YY.copy()
    for i, (cx, cy) in enumerate(cand):
        sc = cv2.remap(Wst[i], cx, cy, cv2.INTER_LINEAR, borderValue=0) * (0.2 + cv2.remap(al, cx, cy, cv2.INTER_LINEAR, borderValue=0))
        m = sc > best; best[m] = sc[m]; sx[m] = cx[m]; sy[m] = cy[m]
    for _ in range(iters):
        ws = [cv2.remap(Wst[i], sx, sy, cv2.INTER_LINEAR, borderValue=0) for i in range(len(names))]
        tot = np.maximum(sum(ws), 1e-4)
        nx = sum(w * c[0] for w, c in zip(ws, cand)) / tot; ny = sum(w * c[1] for w, c in zip(ws, cand)) / tot
        sx, sy = nx.astype(np.float32), ny.astype(np.float32)
    out = np.dstack([cv2.remap(layer[..., c], sx, sy, cv2.INTER_LINEAR, borderValue=0) for c in range(4)])
    # drop specks: tiny islands produced where a bend opens a gap (keep islands >= 2% of the largest)
    m = (out[..., 3] > 0.05).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 2:
        big = st[1:, cv2.CC_STAT_AREA].max(); keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.02 * big
        out[..., 3] *= keep[lab]
    return out


def mask_rows(layer, y0=None, y1=None, feather=10):
    L = layer.copy(); w = np.ones(1024, np.float32)
    if y0 is not None: w *= np.clip((np.arange(1024) - y0) / feather, 0, 1)
    if y1 is not None: w *= np.clip((y1 - np.arange(1024)) / feather, 0, 1)
    L[..., 3] *= w[:, None]; return L


def darken(L, k=0.78):
    L = L.copy(); L[..., :3] *= k; return L


def over(dst, src):
    a = src[..., 3:4]; out = dst.copy()
    out[..., :3] = src[..., :3] * a + dst[..., :3] * (1 - a)
    out[..., 3:4] = a + dst[..., 3:4] * (1 - a); return out


def affine_img(img, A):
    return np.dstack([cv2.warpAffine(img[..., c], A[:2], (1024, 1024), flags=cv2.INTER_LINEAR, borderValue=0) for c in range(4)])


# ---------------------------------------------------------------- belt
BELT = json.load(open(R / "equipment" / "belt" / "geometry" / f"{CH}_overtunic_belt_fit.json"))
BV = BELT["views"][VIEW]
BFIT = R / "equipment" / "belt" / "fit"
HW = {k: rgba(BFIT / f"{CH}_overtunic_{VIEW}_{k}.png") for k in ("strap", "buckle", "clip_L", "clip_R", "holster_L")}


def belt_parts(T, thighL):
    """strap: rigid with pelvis.  hardware: translated to the transformed socket; holster also rotated rigidly."""
    out = {}; meta = {}
    for k, img in HW.items():
        if k == "strap":
            out[k] = affine_img(img, T["pelvis"]); meta[k] = {"bone": "pelvis"}; continue
        s0 = np.array([BV["sockets"][k]["x"], BV["sockets"][k]["y"]])
        s1 = ap(T["pelvis"], s0)
        extra = -0.35 * thighL if k == "holster_L" else 0.0      # holster swings a little with the near thigh (rigid)
        A = M(rot(extra) @ T["pelvis"][:2, :2], s1, s0)
        out[k] = affine_img(img, A)
        ys, xs = np.where(out[k][..., 3] > 0.5)
        meta[k] = {"bone": "pelvis", "socket_xy": [round(float(s1[0]), 1), round(float(s1[1]), 1)],
                   "rotation_deg": round(float(np.degrees(np.arctan2(-A[0, 1], A[0, 0]))), 2),
                   "behindBody": BV["sockets"][k]["behindBody"],
                   "visible_bbox_px": [int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)] if len(xs) else None,
                   "scale": 1.0}
    return out, meta


# ---------------------------------------------------------------- frame
def render(f, L, dressed=True, gear_only=False):
    T, bob = solve_grounded(f); a = pose(f)
    body = L["body"]
    legW = {s: leg_weights(s) for s in "LR"}
    far_leg = darken(warp(mask_rows(body, J0["hip_R"][1] - 40), legW["R"], T))
    near_leg = warp(mask_rows(body, J0["hip_L"][1] - 40), legW["L"], T)
    torso = warp(mask_rows(body, None, J0["hip_L"][1] + 45), {"pelvis": np.ones_like(YY)}, T)
    near_arm = warp(L["arm"], arm_weights("L"), T)
    far_arm = darken(warp(L["arm"], arm_weights("R"), {**T, "upperarm_R": T["upperarm_R"], "forearm_R": T["forearm_R"]}), 0.62)
    cv = np.zeros((1024, 1024, 4), np.float32)
    belt, bmeta = belt_parts(T, a["thigh_L"]) if dressed else ({}, {})
    B = (lambda c, x: c) if gear_only else over   # gear_only: skip body layers, keep gear draw order
    cv = B(cv, far_arm)
    if dressed:
        sl = L["sleeve"]
        if L["sleeve_px"] > 150: cv = over(cv, darken(warp(sl, arm_weights("R"), T), 0.62))
        for k, m in bmeta.items():
            if k != "strap" and m.get("behindBody"): cv = over(cv, belt[k])
    cv = B(cv, far_leg); cv = B(cv, torso); cv = B(cv, near_leg)
    if dressed:
        tw = {"pelvis": None}
        sk = skirt_weights()
        cv = over(cv, warp(L["tunic"], sk, T))
        cv = over(cv, belt["strap"])
        for k, m in bmeta.items():
            if k != "strap" and not m.get("behindBody"): cv = over(cv, belt[k])
    cv = B(cv, near_arm)
    if dressed and L["sleeve_px"] > 150: cv = over(cv, warp(L["sleeve"], arm_weights("L"), T))
    joints = {}
    for k, p in J0.items():
        bone = ("pelvis" if k in ("root", "chest", "neck", "head_top") else
                "thigh_" + k[-1] if k.startswith("knee") else "shin_" + k[-1] if k.startswith("ankle") else
                "foot_" + k[-1] if k.startswith(("toe", "heel")) else "pelvis" if k.startswith(("hip", "shoulder")) else
                "upperarm_" + k[-1] if k.startswith("elbow") else "forearm_" + k[-1])
        joints[k] = [round(float(v), 1) for v in ap(T[bone], p)]
    sockets = {}
    for k, s in RIG["sockets"].items():
        b = s["bone"]; b = "pelvis" if b in ("spine", "head") else "forearm_" + b[-1] if b.startswith("hand") else b
        q = ap(T[b], np.array(s["xy"], float))
        ang = float(np.degrees(np.arctan2(-T[b][0, 1], T[b][0, 0])))
        sockets[k] = {"xy": [round(float(q[0]), 1), round(float(q[1]), 1)], "rotation_deg": round(ang, 2), "bone": s["bone"]}
    return cv, {"bob_px": round(float(bob), 2), "angles_deg": {k: round(float(v), 2) for k, v in a.items()},
                "joints": joints, "sockets": sockets, "belt": bmeta}


def to_img(cv, bg=(246, 244, 239)):
    out = np.ones((1024, 1024, 3), np.float32) * np.array(bg, np.float32) / 255
    out = cv[..., :3] * cv[..., 3:4] + out * (1 - cv[..., 3:4])
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


if __name__ == "__main__":
    L = build_layers(); print("sleeve px", L["sleeve_px"])
    frames = [None] + list(range(8))
    data = {"character": CH, "view": VIEW, "space": "GW1", "facing": "screen-left", "floorY": FLOOR, "pxPerCm": PX,
            "rig": f"rig/rig_{CH}.json", "frame0": "bind = standing pose (all deltas zero)",
            "cycle": {"thigh": THIGH, "knee_flex": KNEE, "foot_pitch": FOOT, "lean": LEAN, "far_leg_phase": 4,
                      "arm_swing": "0.62 x opposite thigh"}, "frames": []}
    for i, f in enumerate(frames):
        for dressed in (False, True):
            cv, meta = render(f, L, dressed)
            tag = "dressed" if dressed else "bare"
            Image.fromarray((np.clip(cv, 0, 1) * 255).astype(np.uint8), "RGBA").save(OUT / "frames" / f"aero_walk_{tag}_f{i}.png")
            if dressed: data["frames"].append({"index": i, "walk_frame": f, **meta})
        cv, _ = render(f, L, True, gear_only=True)
        Image.fromarray((np.clip(cv, 0, 1) * 255).astype(np.uint8), "RGBA").save(OUT / "frames" / f"aero_walk_gearonly_f{i}.png")
        print("frame", i)
    (OUT / "aero_walk_anchors.json").write_text(json.dumps(data, indent=1))
