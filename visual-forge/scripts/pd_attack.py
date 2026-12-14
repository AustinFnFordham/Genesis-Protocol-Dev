"""Attack / action animations per character (owner, 2026-12-14): profileL (facing screen-left), on each character's fixed
approved rig (rig/rig_<ch>.json), dressed in a fitted round-2/3 outfit, holding props from the round-3 asset library.

Method (generalises the approved walk v3 pipeline, pd_walk.py):
  * body = the fitted outfit composite (sets/fit/<set>/<ch>/set_profileL.png), floor line stripped.
  * near arm = composite pixels inside the base arm occluder + the outfit's armband masks; the torso behind it comes from
    an "armless" Qwen-Image edit of the composite (used ONLY inside the arm zone); far arm = near arm, darkened.
  * layered 2D linear-blend skinning (far arm, far leg, torso, near leg, near arm) exactly as in the walk.
  * key poses are written as numbers (pelvis lean/shift, thigh/knee/foot angles, hand IK targets, prop angles) and
    interpolated with Catmull-Rom; the lowest contact (heels, toes, a kneeling knee) is grounded on the floor every frame.
  * props are rigid sprites at true GW1 scale (pxPerCm 3.6) pinned to the hands; nothing rigid is scaled per frame.
Outputs: paperdoll/anim/<ch>_<action>/ frames (RGBA PNG), looping animated WebP, sprite sheet PNG, anchors JSON.
Env: ANIM_ONLY=aero,varon ...  ANIM_STEP=plate,render
"""
import json, os, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
R = Path("E:/StarWars/visual-forge/paperdoll")
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
FLOOR = REG["floorY"]; PX = REG["pxPerCm"]; VIEW = "profileL"
YY, XX = np.mgrid[0:1024, 0:1024].astype(np.float32)
OUT = R / "anim"


# ------------------------------------------------------------------ math (same conventions as pd_walk)
def rot(deg):
    t = np.radians(deg); c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])        # image coords, y down: +deg moves (0,1) toward -x (screen-left)


def M(R2, pn, po):
    A = np.eye(3); A[:2, :2] = R2; A[:2, 2] = pn - R2 @ po; return A


def ap(A, p): return A[:2, :2] @ np.asarray(p, float) + A[:2, 2]


def theta(d): return float(np.degrees(np.arctan2(-d[0], d[1])))   # angle of a direction in the rot() convention


def ramp(y, a, b): return np.clip((y - a) / max(1e-3, b - a), 0, 1)


def over(dst, src):
    a = src[..., 3:4]; out = dst.copy()
    out[..., :3] = src[..., :3] * a + dst[..., :3] * (1 - a); out[..., 3:4] = a + dst[..., 3:4] * (1 - a); return out


def darken(L, k=0.78): L = L.copy(); L[..., :3] *= k; return L


def mask_rows(layer, y0=None, y1=None, feather=10):
    L = layer.copy(); w = np.ones(1024, np.float32)
    if y0 is not None: w *= np.clip((np.arange(1024) - y0) / feather, 0, 1)
    if y1 is not None: w *= np.clip((y1 - np.arange(1024)) / feather, 0, 1)
    L[..., 3] *= w[:, None]; return L


def smooth(m, k=5): return cv2.GaussianBlur(m.astype(np.float32), (k, k), 0)


def rgba(p): return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32) / 255.0


def warp(layer, W, T, iters=7):
    """inverse linear-blend skinning (pd_walk.warp)"""
    names = list(W); layer = layer.astype(np.float32)
    Wst = np.stack([np.asarray(W[n], np.float32) for n in names], 0)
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
        sx = (sum(w * c[0] for w, c in zip(ws, cand)) / tot).astype(np.float32)
        sy = (sum(w * c[1] for w, c in zip(ws, cand)) / tot).astype(np.float32)
    out = np.dstack([cv2.remap(layer[..., c], sx, sy, cv2.INTER_LINEAR, borderValue=0) for c in range(4)])
    m = (out[..., 3] > 0.05).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 2:
        big = st[1:, cv2.CC_STAT_AREA].max(); keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.08 * big
        out[..., 3] *= keep[lab]
    return out


# ------------------------------------------------------------------ characters
CAST = {
    "aero": {"set": "sw_m23_noble_duelist", "action": "makashi2_slash"},
    "varon": {"set": "sw_m07_rebel_commando", "action": "kneel_aim_fire"},
    "rassira": {"set": "g12_dusk_huntress", "action": "draw_bow_shoot"},
    "togruta": {"set": "sw_f16_cantina_singer", "action": "sing_at_mic"},
    "rhowarr": {"set": "sw_m20_cantina_brawler", "action": "shadow_boxing"},
}


LEG_R = {"aero": 34, "varon": 40, "rassira": 30, "togruta": 30, "rhowarr": 48}
FAR_ARM = {"varon", "rassira", "togruta", "rhowarr"}   # aero: off hand stays hidden on the far side


class Char:
    def __init__(self, ch):
        self.ch = ch; c = CAST[ch]; self.sid = c["set"]
        rig = json.load(open(R / "rig" / f"rig_{ch}.json"))["views"][VIEW]
        self.J0 = {k: np.array(v, float) for k, v in rig["joints"].items()}
        self.rig = rig
        self.fitd = R / "sets" / "fit" / self.sid / ch
        self.comp = strip_floor(rgba(self.fitd / "set_profileL.png"))
        J = self.J0
        self.L1 = {s: np.linalg.norm(J[f"elbow_{s}"] - J[f"shoulder_{s}"]) for s in "LR"}
        self.L2 = {s: np.linalg.norm(J[f"wrist_{s}"] - J[f"elbow_{s}"]) for s in "LR"}

    # ---- layers
    def arm_mask(self):
        import pd_pauldron as P
        base = P.gw1_mask(self.ch, VIEW)
        near = cv2.dilate(base.astype(np.uint8), np.ones((int(os.environ.get("ARM_GROW", 9)),) * 2, np.uint8)) > 0
        arm = cv2.dilate(base.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        for p in ("torso", "armor", "outer", "belt", "gloves"):
            f = self.fitd / f"{p}_armband_{VIEW}_GW1.png"
            if f.exists(): arm |= (np.asarray(Image.open(f).convert("L")) > 127) & near   # sleeves only, never cape
        # never take pixels from behind the back line of the upper arm (cape / back panels)
        J = self.J0; back = np.zeros_like(arm)
        sx = max(J["shoulder_L"][0], J["elbow_L"][0]) + int(os.environ.get("ARM_BACK", 22))
        back[:, int(sx):] = True
        cap = np.zeros(arm.shape, np.uint8); r = int(os.environ.get("ARM_R", 30))
        pts = [J["shoulder_L"], J["elbow_L"], J["wrist_L"], J["hand_tip_L"]]
        for a, b in zip(pts[:-1], pts[1:]):
            cv2.line(cap, tuple(int(v) for v in a), tuple(int(v) for v in b), 1, 2 * r)
        cv2.circle(cap, tuple(int(v) for v in J["hand_tip_L"]), r + 4, 1, -1)
        return arm & ~back & (cap > 0) & (self.comp[..., 3] > 0.3)

    def plate_path(self): return R / "animplates" / f"pd_animplates_plate_{self.ch}_{self.sid}_s91000_00.png"

    def make_plate(self):
        import pd_gen as G
        src = R / "anim" / "plates" / f"src_{self.ch}_{self.sid}_profileL.png"; src.parent.mkdir(parents=True, exist_ok=True)
        bg = Image.new("RGBA", (1024, 1024), (236, 233, 226, 255)); bg.alpha_composite(Image.fromarray((self.comp * 255).astype(np.uint8), "RGBA"))
        bg.convert("RGB").save(src)
        prompt = ("Edit image 1. Remove the character's near arm completely: the whole upper arm, forearm, glove and hand on "
                  "the side facing the viewer are gone. Where the arm was, show the side of the torso and the clothing "
                  "that it was covering, continuing the same garments, colours, folds and lighting naturally. Keep "
                  "everything else exactly the same: same character, same pose, same size and position, same head, "
                  "same legs, same plain background. No new objects.")
        return G.run("animplates", f"plate_{self.ch}_{self.sid}", prompt, [src], 91000, resolution=0,
                     extra={"role": "armless torso fill plate (used only inside the arm zone)", "set": self.sid})

    def build(self):
        comp = self.comp; J = self.J0
        arm = self.arm_mask()
        hand = cv2.dilate(arm.astype(np.uint8), np.ones((11, 11), np.uint8)) > 0
        hand[:int(J["wrist_L"][1]) - 10] = False
        arm_l = (cv2.dilate(arm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) | (hand & (comp[..., 3] > 0.5) & arm_near(hand, arm))
        armA = smooth(arm_l & (comp[..., 3] > 0.5), 3) * comp[..., 3]
        fillzone = cv2.dilate(arm_l.astype(np.uint8), np.ones((17, 17), np.uint8)) > 0
        body = comp.copy()
        pp = self.plate_path()
        if pp.exists():
            plate = np.asarray(Image.open(pp).convert("RGB")).astype(np.float32) / 255.0
            bgc = np.array([236, 233, 226], np.float32) / 255
            pfg = (np.abs(plate - bgc).sum(2) > 0.09)
            pfg = cv2.morphologyEx(pfg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
            # the plate is only trusted inside the arm zone and only where the original figure (minus arm) is nearby
            near_fig = cv2.dilate((comp[..., 3] > 0.5).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            fz = smooth(fillzone, 9)[..., None]
            body[..., :3] = comp[..., :3] * (1 - fz) + plate * fz
            body[..., 3] = np.where(fillzone, np.maximum((pfg & near_fig) * 1.0, comp[..., 3] * ~arm_l), comp[..., 3])
        else:   # fallback: inpaint the torso behind the arm
            img = (comp[..., :3] * 255).astype(np.uint8)
            inp = cv2.inpaint(img, arm_l.astype(np.uint8), 9, cv2.INPAINT_TELEA).astype(np.float32) / 255
            body[..., :3] = np.where(fillzone[..., None], inp, comp[..., :3])
            torso_zone = arm_l & (cv2.dilate(((comp[..., 3] > 0.5) & ~arm_l).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0)
            body[..., 3] = np.where(arm_l, torso_zone * 1.0, comp[..., 3])
        near = comp.copy(); near[..., 3] = armA
        self.L = {"body": body, "arm": near}

    # ---- skeleton
    def leg_cap(self, s):
        J = self.J0; r = int(os.environ.get("LEG_R", LEG_R.get(self.ch, 40)))
        cap = np.zeros((1024, 1024), np.uint8)
        pts = [J[f"hip_{s}"] + np.array([0, 25]), J[f"knee_{s}"], J[f"ankle_{s}"], J[f"toe_{s}"]]
        for a, b in zip(pts[:-1], pts[1:]): cv2.line(cap, tuple(int(v) for v in a), tuple(int(v) for v in b), 1, 2 * r)
        cv2.line(cap, tuple(int(v) for v in J[f"heel_{s}"]), tuple(int(v) for v in J[f"toe_{s}"]), 1, 30)
        m = cap.astype(np.float32); m[:int(J[f"hip_{s}"][1]) - 5] = 0
        return smooth(m, 9)

    def leg_w(self, s):
        J = self.J0; hip, knee, ank = J[f"hip_{s}"][1], J[f"knee_{s}"][1], J[f"ankle_{s}"][1]
        w_th = ramp(YY, hip - 30, hip + 25); w_sh = ramp(YY, knee - 22, knee + 22); w_ft = ramp(YY, ank - 6, ank + 10)
        return {"pelvis": 1 - w_th, f"thigh_{s}": w_th * (1 - w_sh), f"shin_{s}": w_th * w_sh * (1 - w_ft), f"foot_{s}": w_th * w_sh * w_ft}

    def arm_w(self, s):
        J = self.J0; sh, el = J[f"shoulder_{s}"][1], J[f"elbow_{s}"][1]
        # weights by projection along the upper-arm bone, so the elbow seam is perpendicular to the bone
        S = J[f"shoulder_{s}"]; E = J[f"elbow_{s}"]; u = (E - S) / np.linalg.norm(E - S); L1 = np.linalg.norm(E - S)
        t = ((XX - S[0]) * u[0] + (YY - S[1]) * u[1]) / L1
        w_up = np.clip((t + 0.05) / 0.25, 0, 1)
        w_fo = np.clip((t - 0.88) / 0.24, 0, 1)
        return {"pelvis": 1 - w_up, f"upperarm_{s}": w_up * (1 - w_fo), f"forearm_{s}": w_up * w_fo}

    def rigid_leg(self, T, s, lower):
        """thigh / shin / foot as rigid pieces cut perpendicular to the bones (no blended seam at big angles)"""
        J = self.J0
        def proj(a, b):
            u = (b - a) / np.linalg.norm(b - a); return ((XX - a[0]) * u[0] + (YY - a[1]) * u[1]) / np.linalg.norm(b - a)
        # pixels of the lower-body layer are the near (L) leg's; the far leg reuses them on its own joints
        H, K, A = J["hip_L"], J["knee_L"], J["ankle_L"]
        t1 = proj(H, K); t2 = proj(K, A)
        th = lower.copy(); th[..., 3] *= np.clip((t1 + 0.25) / 0.15, 0, 1) * np.clip((1.2 - t1) / 0.1, 0, 1)
        sh = lower.copy(); sh[..., 3] *= np.clip((t2 + 0.14) / 0.1, 0, 1) * np.clip((A[1] + 14 - YY) / 6, 0, 1)
        ft = lower.copy(); ft[..., 3] *= np.clip((YY - (A[1] - 8)) / 6, 0, 1)
        off = M(np.eye(2), J[f"hip_{s}"], J["hip_L"])
        def aff(img, Tm):
            Am = Tm @ off; return np.dstack([cv2.warpAffine(img[..., k], Am[:2], (1024, 1024), flags=cv2.INTER_LINEAR, borderValue=0) for k in range(4)])
        out = aff(th, T[f"thigh_{s}"]); out = over(out, aff(sh, T[f"shin_{s}"])); out = over(out, aff(ft, T[f"foot_{s}"]))
        return out

    def rigid_arm(self, T, s):
        """upper arm and forearm+hand as two rigid pieces (no blended seam), elbow overlap"""
        J = self.J0; L = self.L["arm"]
        S = J["shoulder_L"]; E = J["elbow_L"]; u = (E - S) / np.linalg.norm(E - S); L1 = np.linalg.norm(E - S)
        t = ((XX - S[0]) * u[0] + (YY - S[1]) * u[1]) / L1
        up = L.copy(); up[..., 3] *= np.clip((1.06 - t) / 0.08, 0, 1)
        fo = L.copy(); fo[..., 3] *= np.clip((t - 0.9) / 0.06, 0, 1)
        # the far arm reuses the near-arm pixels, moved onto the far skeleton
        off = M(np.eye(2), J[f"shoulder_{s}"], J["shoulder_L"])
        def aff(img, A):
            A = A @ off; return np.dstack([cv2.warpAffine(img[..., k], A[:2], (1024, 1024), flags=cv2.INTER_LINEAR, borderValue=0) for k in range(4)])
        Tu = T[f"upperarm_{s}"]; Tf = T[f"forearm_{s}"]
        if s == "R":   # bones of the far side are expressed in its own rest joints; map L pixels by the shoulder offset
            pass
        return over(aff(up, Tu), aff(fo, Tf))

    def solve(self, P, bob=0.0):
        """P: pose dict. lean (deg), dx (px), thigh_/knee_/foot_ L/R (deg), hand_L/hand_R target (x,y) in REST space
        relative to the shoulder (rest coords, moved with the pelvis), bend_L/R (+1 elbow down/back, -1 up/front)."""
        J = self.J0; T = {}
        root_new = J["root"] + np.array([P.get("dx", 0.0), bob])
        T["pelvis"] = M(rot(P.get("lean", 0.0)), root_new, J["root"])
        for s in "LR":
            hip = ap(T["pelvis"], J[f"hip_{s}"])
            th = P.get(f"thigh_{s}", 0.0); kn = max(P.get(f"knee_{s}", 0.0), 0.0)
            T[f"thigh_{s}"] = M(rot(th), hip, J[f"hip_{s}"])
            knee = ap(T[f"thigh_{s}"], J[f"knee_{s}"])
            T[f"shin_{s}"] = M(rot(th - kn), knee, J[f"knee_{s}"])
            ank = ap(T[f"shin_{s}"], J[f"ankle_{s}"])
            T[f"foot_{s}"] = M(rot(P.get(f"foot_{s}", 0.0)), ank, J[f"ankle_{s}"])
            sh = ap(T["pelvis"], J[f"shoulder_{s}"])
            tgt = P.get(f"hand_{s}")
            if tgt is None:
                ua = P.get(f"upper_{s}", 0.0) + P.get("lean", 0.0); fa = P.get(f"fore_{s}", 0.0) + P.get("lean", 0.0)
                T[f"upperarm_{s}"] = M(rot(ua), sh, J[f"shoulder_{s}"])
                el = ap(T[f"upperarm_{s}"], J[f"elbow_{s}"]); T[f"forearm_{s}"] = M(rot(fa), el, J[f"elbow_{s}"])
            else:
                w = ap(T["pelvis"], J[f"shoulder_{s}"] + np.asarray(tgt, float))
                el = ik(sh, w, self.L1[s], self.L2[s], P.get(f"bend_{s}", 1))
                d_up = theta(el - sh) - theta(J[f"elbow_{s}"] - J[f"shoulder_{s}"])
                T[f"upperarm_{s}"] = M(rot(d_up), sh, J[f"shoulder_{s}"])
                el_w = ap(T[f"upperarm_{s}"], J[f"elbow_{s}"])
                d_fo = theta(w - el_w) - theta(J[f"wrist_{s}"] - J[f"elbow_{s}"])
                T[f"forearm_{s}"] = M(rot(d_fo), el_w, J[f"elbow_{s}"])
        return T

    def grounded(self, P):
        T = self.solve(P); J = self.J0
        pts = []
        for s in "LR":
            pts += [ap(T[f"foot_{s}"], J[f"heel_{s}"])[1], ap(T[f"foot_{s}"], J[f"toe_{s}"])[1]]
            if P.get("knee_contact"): pts.append(ap(T[f"shin_{s}"], J[f"knee_{s}"])[1] + 10)
        bob = (FLOOR - 2) - max(pts) + P.get("lift", 0.0)
        return self.solve(P, bob), bob

    def wrist(self, T, s): return ap(T[f"forearm_{s}"], self.J0[f"wrist_{s}"])

    def hand_tip(self, T, s): return ap(T[f"forearm_{s}"], self.J0[f"hand_tip_{s}"])

    def render_body(self, T, front_props=(), back_props=(), mid_props=(), face=None):
        J = self.J0; body = self.L["body"]
        if face is not None: body = over(body, face)
        legL, legR = self.leg_w("L"), self.leg_w("R")
        lower = mask_rows(body, J["hip_L"][1] - 40)
        far_leg = darken(self.rigid_leg(T, "R", lower))
        near_leg = self.rigid_leg(T, "L", lower)
        torso = warp(mask_rows(body, None, J["hip_L"][1] + 45), {"pelvis": np.ones_like(YY)}, T)
        near_arm = self.rigid_arm(T, "L")
        far_arm = (darken(self.rigid_arm(T, "R"), 0.62) if self.ch in FAR_ARM
                   else np.zeros((1024, 1024, 4), np.float32))
        cv = np.zeros((1024, 1024, 4), np.float32)
        for p in back_props: cv = over(cv, p)
        cv = over(cv, far_arm); cv = over(cv, far_leg); cv = over(cv, torso); cv = over(cv, near_leg)
        for p in mid_props: cv = over(cv, p)
        cv = over(cv, near_arm)
        for p in front_props: cv = over(cv, p)
        return cv

    def anchors(self, T):
        J = self.J0; out = {}
        for k, p in J.items():
            b = ("pelvis" if k in ("root", "chest", "neck", "head_top") or k.startswith(("hip", "shoulder")) else
                 "thigh_" + k[-1] if k.startswith("knee") else "shin_" + k[-1] if k.startswith("ankle") else
                 "foot_" + k[-1] if k.startswith(("toe", "heel")) else "upperarm_" + k[-1] if k.startswith("elbow") else
                 "forearm_" + k[-1])
            out[k] = [round(float(v), 1) for v in ap(T[b], p)]
        return out


def arm_near(hand, arm):
    return cv2.dilate(arm.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0


def ik(s, w, L1, L2, bend=1):
    d = w - s; D = np.linalg.norm(d)
    D = np.clip(D, abs(L1 - L2) + 1e-3, L1 + L2 - 1e-3); u = (w - s) / max(np.linalg.norm(w - s), 1e-6)
    a = (L1 ** 2 - L2 ** 2 + D ** 2) / (2 * D); h = np.sqrt(max(L1 ** 2 - a ** 2, 0))
    base = s + u * a; n = np.array([-u[1], u[0]])
    e1, e2 = base + n * h, base - n * h
    # bend=+1: elbow toward screen-right/down (behind a left-facing body); -1 the other way
    score = lambda e: (e[0] + 0.6 * e[1])
    return (e1 if score(e1) > score(e2) else e2) if bend > 0 else (e1 if score(e1) < score(e2) else e2)


def strip_floor(a):
    """drop the generator's thin floor line around floorY (thin horizontal runs) from the composite"""
    a = a.copy(); m = a[..., 3] > 0.05
    band = np.zeros_like(m); band[FLOOR - 16:FLOOR + 16] = True
    thick = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((6, 1), np.uint8)) > 0
    a[..., 3][band & ~thick] = 0
    # thin line work (sketched floor lines, cast-shadow strokes) in a wider floor band: keep only thick regions
    wide = np.zeros_like(m); wide[FLOOR - 34:] = True
    solid = cv2.morphologyEx((a[..., 3] > 0.05).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)) > 0
    solid = cv2.dilate(solid.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    a[..., 3][wide & ~solid] = 0
    a[FLOOR + 6:, :, 3] = 0
    # pale neutral ground/shadow residue in the lowest band
    low = np.zeros_like(m); low[FLOOR - 22:FLOOR + 16] = True
    rgb = a[..., :3]; br = rgb.mean(2); sat = rgb.max(2) - rgb.min(2)
    a[..., 3][low & (br > 0.62) & (sat < 0.12)] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 0.05).astype(np.uint8), 8)
    if n > 2:
        big = st[1:, cv2.CC_STAT_AREA].max(); keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.01 * big
        a[..., 3] *= keep[lab]
    return a


# ------------------------------------------------------------------ props
def sprite(path, length_cm, mirror=False):
    im = Image.open(path).convert("RGBA")
    if mirror: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    a = np.asarray(im).astype(np.float32) / 255.0
    return {"img": a, "scale": length_cm * PX / max(im.size), "w": im.width, "h": im.height}


def place(sp, anchor_frac, at, angle_deg, axis_deg=0.0):
    """draw sprite so that its anchor (fractions) sits at `at`, and its local axis (axis_deg, image-angle of the
    sprite's pointing direction) is rotated to angle_deg (image angle, degrees, y down: 0 = +x, 90 = +y)"""
    s = sp["scale"]; ax, ay = anchor_frac[0] * sp["w"], anchor_frac[1] * sp["h"]
    t = np.radians(angle_deg - axis_deg); c, si = np.cos(t), np.sin(t)
    A = np.array([[c * s, -si * s, 0], [si * s, c * s, 0]], np.float64)
    A[:, 2] = np.asarray(at) - A[:, :2] @ np.array([ax, ay])
    out = np.dstack([cv2.warpAffine(sp["img"][..., k], A, (1024, 1024), flags=cv2.INTER_LINEAR, borderValue=0) for k in range(4)])
    return out, A


def pt(A, frac, sp): return A[:, :2] @ np.array([frac[0] * sp["w"], frac[1] * sp["h"]]) + A[:, 2]


def glow_line(p0, p1, rgb, core=5, glow=16):
    """procedural lightsaber blade from p0 (emitter) to p1 (tip)"""
    m = np.zeros((1024, 1024), np.uint8)
    cv2.line(m, tuple(int(v) for v in p0), tuple(int(v) for v in p1), 255, core, cv2.LINE_AA)
    coreA = m.astype(np.float32) / 255
    halo = cv2.GaussianBlur(coreA, (0, 0), glow / 2.2); halo2 = cv2.GaussianBlur(coreA, (0, 0), glow / 6)
    col = np.array(rgb, np.float32) / 255
    rgbA = np.clip(col * np.clip(halo * 2.4 + halo2, 0, 1)[..., None] * (1 - coreA[..., None]) + coreA[..., None] * (0.85 + 0.15 * col), 0, 1)
    al = np.clip(np.maximum(halo * 1.7, np.maximum(halo2 * 1.2, coreA)), 0, 1)
    return np.dstack([rgbA, al]).astype(np.float32)


def draw_lines(lines, w=3, col=(0.15, 0.13, 0.12)):
    m = np.zeros((1024, 1024), np.uint8)
    for p0, p1 in lines: cv2.line(m, tuple(int(round(v)) for v in p0), tuple(int(round(v)) for v in p1), 255, w, cv2.LINE_AA)
    a = m.astype(np.float32) / 255
    return np.dstack([np.full_like(a, col[0]), np.full_like(a, col[1]), np.full_like(a, col[2]), a])


def flash(at, r=34, rgb=(255, 200, 90)):
    d = np.hypot(XX - at[0], YY - at[1]); a = np.clip(1 - d / r, 0, 1) ** 1.6
    col = np.array(rgb, np.float32) / 255
    return np.dstack([np.clip(col + (1 - col) * a[..., None] ** 2, 0, 1) * np.ones_like(a)[..., None], a]).astype(np.float32)


def bolt(p0, p1, rgb=(255, 60, 40)):
    return glow_line(p0, p1, rgb, core=4, glow=12)


# ------------------------------------------------------------------ interpolation
def interp(keys, t):
    """keys: list of (time, dict). Catmull-Rom per numeric field (vectors too), clamped at the ends."""
    ts = [k[0] for k in keys]
    if t <= ts[0]: return dict(keys[0][1])
    if t >= ts[-1]: return dict(keys[-1][1])
    i = max(j for j in range(len(ts) - 1) if ts[j] <= t)
    u = (t - ts[i]) / (ts[i + 1] - ts[i])
    P0, P1, P2, P3 = keys[max(i - 1, 0)][1], keys[i][1], keys[i + 1][1], keys[min(i + 2, len(keys) - 1)][1]
    out = {}
    for k in set(P1) | set(P2):
        v1 = P1.get(k, P2.get(k)); v2 = P2.get(k, v1)
        if isinstance(v1, (bool, str)) or v1 is None or v2 is None: out[k] = v1 if u < 0.5 else v2; continue
        v0 = P0.get(k, v1); v3 = P3.get(k, v2)
        a0, a1, a2, a3 = (np.asarray(x, float) for x in (v0, v1, v2, v3))
        r = 0.5 * ((2 * a1) + (-a0 + a2) * u + (2 * a0 - 5 * a1 + 4 * a2 - a3) * u * u + (-a0 + 3 * a1 - 3 * a2 + a3) * u ** 3)
        out[k] = r.tolist() if r.ndim else float(r)
    return out


# ------------------------------------------------------------------ actions
from pd_assets import blade_layer  # noqa: E402  (blade colours)
WEAP = R / "assets" / "weapons"


def act_aero(C):
    """Makashi form II slash: salute-ready guard -> gather (blade high, weight back) -> step-lunge with a fast diagonal
    cut -> extended follow-through -> recover to guard. One-handed, the off hand held up and back (Makashi poise)."""
    hilt = sprite(WEAP / "ls02_hilt_curved" / "ls02_hilt_curved.png", 30)
    BL = 95 * PX; BLUE = (70, 150, 255)
    g = dict(lean=2, dx=0, thigh_L=10, knee_L=10, foot_L=4, thigh_R=-8, knee_R=6, foot_R=-2,
             hand_L=[-70, 120], bend_L=1, hand_R=None, upper_R=0, fore_R=0, saber=-118)
    lunge = dict(lean=9, dx=-30, thigh_L=30, knee_L=34, foot_L=10, thigh_R=-22, knee_R=4, foot_R=-8)
    keys = [
        (0, dict(g)),
        (4, dict(g, lean=-3, dx=10, thigh_L=6, knee_L=14, thigh_R=-12, knee_R=14, hand_L=[-60, 30], saber=-95,
                 upper_R=0, fore_R=0)),                                        # gather: blade high over the shoulder
        (7, dict(g, lean=4, dx=-8, thigh_L=22, knee_L=24, foot_L=8, thigh_R=-16, knee_R=8, hand_L=[-115, 20],
                 saber=-150, upper_R=0, fore_R=0)),                             # cut 1 (descending diagonal) begins
        (9, dict(g, **lunge, hand_L=[-150, 100], saber=160, upper_R=0, fore_R=0)),   # cut 1 through, lunge
        (11, dict(g, **lunge, hand_L=[-110, 130], saber=145, upper_R=0, fore_R=0)),  # wrist turns over
        (14, dict(g, **dict(lunge, dx=-26, lean=6), hand_L=[-150, 30], saber=-150,
                  upper_R=0, fore_R=0)),                                        # cut 2: rising riposte
        (16, dict(g, **dict(lunge, dx=-24, lean=5), hand_L=[-110, 50], saber=-125, upper_R=0, fore_R=0)),
        (21, dict(g)),                                                              # recover to guard
        (24, dict(g)),
    ]

    def props(P, T):
        w = C.wrist(T, "L"); tip = C.hand_tip(T, "L"); hp = (w + tip) / 2
        ang = P["saber"]                         # image angle of the blade direction
        h_img, A = place(hilt, (0.33, 0.35), hp, ang, 0.0)
        em = pt(A, (1.0, 0.33), hilt); d = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        bl = glow_line(em, em + d * BL, BLUE)
        return {"front": [h_img, bl], "socket": {"saber_emitter": em.round(1).tolist(), "blade_dir_deg": round(ang, 1)}}
    return keys, props, 24


def act_varon(C):
    """Kneel and aim: carbine at the low ready -> drop to a kneel (far knee down) -> shoulder the carbine -> three
    shots with recoil and muzzle flash -> hold aim."""
    rif = sprite(WEAP / "br01_patrol_carbine" / "br01_patrol_carbine.png", 70, mirror=True)   # muzzle points left
    G_GRIP, G_FORE, G_BUTT, G_MUZ = (0.71, 0.70), (0.29, 0.52), (0.98, 0.45), (0.01, 0.23)   # mirrored fractions
    stand = dict(lean=2, thigh_L=0, knee_L=0, foot_L=0, thigh_R=0, knee_R=0, foot_R=0, knee_contact=True, rifle_xy=[-10, 120], rifle_ang=205, rifle_on=True)
    kneel = dict(lean=6, thigh_L=72, knee_L=74, foot_L=0, thigh_R=-12, knee_R=78, foot_R=-70, knee_contact=True)
    aim = dict(kneel, lean=8, rifle_xy=[-14, 14], rifle_ang=180)
    keys = [(0, dict(stand)), (2, dict(stand)),
            (5, dict(stand, lean=12, thigh_L=40, knee_L=50, thigh_R=-4, knee_R=40, foot_R=-30, rifle_xy=[-14, 105], rifle_ang=202)),
            (8, dict(kneel, rifle_xy=[-20, 90], rifle_ang=200)),
            (12, dict(aim)), (14, dict(aim)),
            (15, dict(aim, rifle_xy=[-6, 10], rifle_ang=176, shot=1)), (17, dict(aim)),
            (18, dict(aim, rifle_xy=[-6, 10], rifle_ang=176, shot=2)), (20, dict(aim)),
            (21, dict(aim, rifle_xy=[-6, 10], rifle_ang=176, shot=3)), (23, dict(aim)), (26, dict(aim))]

    def pose_hands(P):
        # rifle pose in rest space relative to the near shoulder: rifle_xy = position of the butt, rifle_ang = barrel angle
        return P

    def props(P, T):
        J = C.J0
        butt = ap(T["pelvis"], J["shoulder_L"] + np.asarray(P["rifle_xy"]))
        ang = P["rifle_ang"]
        img, A = place(rif, G_BUTT, butt, ang, 180.0)
        out = {"front": [img], "socket": {"muzzle": pt(A, G_MUZ, rif).round(1).tolist()}}
        if P.get("shot_now"):
            m = pt(A, G_MUZ, rif); d = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
            out["front"] += [flash(m + d * 6), bolt(m + d * 40, m + d * 240)]
        out["grip"] = pt(A, G_GRIP, rif); out["fore"] = pt(A, G_FORE, rif)
        return out
    return keys, props, 26


def act_rassira(C):
    """Draw and loose: bow arm rises to full extension, nock and draw to the cheek (string follows the hand), hold,
    release (arrow leaves, string snaps straight, bow hand follows through), settle."""
    bow = sprite(WEAP / "bw01_rassira_recurve" / "bw01_rassira_recurve.png", 140)
    a = bow["img"]; al = a[..., 3] > 0.5
    # erase the baked-in straight string: in the middle rows, a thin rightmost run separated from the limb
    a = a.copy(); H = a.shape[0]
    for y in range(int(0.06 * H), int(0.94 * H)):
        row = al[y]; xs_ = np.where(row)[0]
        if len(xs_) == 0: continue
        runs = np.split(xs_, np.where(np.diff(xs_) > 1)[0] + 1)
        if len(runs) > 1 and len(runs[-1]) < 14: a[y, max(0, runs[-1][0] - 2):runs[-1][-1] + 3, 3] = 0
    bow["img"] = a
    ys = np.where(al.any(1))[0]; top = (np.where(al[ys.min() + 3])[0].mean() / bow["w"], (ys.min() + 3) / bow["h"])
    bot = (np.where(al[ys.max() - 3])[0].mean() / bow["w"], (ys.max() - 3) / bow["h"])
    GRIP = (0.36, 0.5)
    rest = dict(lean=1, thigh_L=6, knee_L=4, thigh_R=-8, knee_R=4, foot_R=-3,
                hand_L=[-40, 150], bend_L=1, hand_R=[20, 140], bend_R=1, bow_ang=-80, draw=0.0, arrow=0.0)
    up = dict(rest, hand_L=[-150, 4], bow_ang=-92, hand_R=[-60, 10], bend_R=1)
    full = dict(up, hand_L=[-160, 0], hand_R=[-34, -26], draw=1.0)
    keys = [(0, dict(rest)), (4, dict(up)), (6, dict(up, hand_R=[-110, 6])),          # nock at the bow
            (12, dict(full)), (15, dict(full)),                                       # full draw, hold
            (16, dict(full, hand_R=[0, -30], draw=0.0, arrow=1.0, released=True)),
            (18, dict(full, hand_L=[-166, -6], hand_R=[14, -20], draw=0.0, arrow=2.6, released=True)),
            (21, dict(up, draw=0.0, arrow=5.0, released=True)), (25, dict(rest, arrow=9.0, released=True))]

    def props(P, T):
        h = (C.wrist(T, "L") + C.hand_tip(T, "L")) / 2
        ang = P["bow_ang"]                     # image angle of the bow's long axis (top tip direction), -90 = up
        img, A = place(bow, GRIP, h, ang, -90.0)
        t, b = pt(A, top, bow), pt(A, bot, bow)
        mid = (t + b) / 2
        hand_r = (C.wrist(T, "R") + C.hand_tip(T, "R")) / 2
        nock = mid + (hand_r - mid) * P["draw"] if P["draw"] > 0.02 else mid
        string = draw_lines([(t, nock), (nock, b)], 2, (0.85, 0.8, 0.7))
        front = [img, string]
        d = np.array([-1.0, -0.02])
        if not P.get("released") and P["draw"] > 0.05:
            tail = nock; head = tail + d * 78 * PX
            front.append(arrow_img(tail, head))
        elif P.get("released") and P["arrow"] < 2.2:
            v = np.array([-1.0, -0.02]); tail = mid + v * P["arrow"] * 60; head = tail + v * 78 * PX
            front.append(arrow_img(tail, head))
        return {"front": front, "socket": {"bow_top": t.round(1).tolist(), "bow_bottom": b.round(1).tolist(),
                                           "nock": nock.round(1).tolist()}}
    return keys, props, 25


def arrow_img(tail, head):
    v = head - tail; n = np.array([-v[1], v[0]]) / max(np.linalg.norm(v), 1e-6)
    shaft = draw_lines([(tail, head)], 3, (0.22, 0.16, 0.12))
    tipm = draw_lines([(head, head - v * 0.06 + n * 6), (head, head - v * 0.06 - n * 6)], 3, (0.75, 0.75, 0.78))
    fl = draw_lines([(tail + v * 0.02, tail + v * 0.12 + n * 7), (tail + v * 0.02, tail + v * 0.12 - n * 7)], 3, (0.35, 0.08, 0.1))
    return over(over(shaft, tipm), fl)


def act_togruta(C):
    """Singing at a stage microphone: body sways on the beat, near hand on the mic stand, far hand gestures out and
    back, mouth shapes from the approved expression layers (neutral / open 'oh' / grin / full belt)."""
    faces = {e: rgba(R / "expr" / "layers" / "togruta" / f"{e}_profileL_GW1.png")
             for e in ("ex01_neutral_calm", "ex06_surprise", "ex03_grin", "ex08_shout")}
    J = C.J0
    base = dict(lean=3, thigh_L=4, knee_L=4, thigh_R=-4, knee_R=6, hand_L=[-95, 20], bend_L=1,
                hand_R=[-30, 110], bend_R=1)
    seq = ["ex01_neutral_calm", "ex06_surprise", "ex06_surprise", "ex03_grin", "ex08_shout", "ex08_shout",
           "ex06_surprise", "ex03_grin"]
    keys = []
    for i in range(9):
        sw = (-1) ** i
        keys.append((i * 3, dict(base, lean=3 + 3 * sw, dx=4 * sw,
                                 hand_R=[-150, -40] if i % 4 in (1, 2) else [-70, 80],
                                 hand_L=[-62, 78 + 4 * sw], face=seq[i % len(seq)])))
    mic_at = J["neck"] + np.array([-70, -6])
    global MICSTAND; MICSTAND = mic_stand(mic_at)

    def props(P, T):
        return {"mid": [MICSTAND], "socket": {"mic": mic_at.round(1).tolist()}}

    def face(P, T):
        f = faces.get(P.get("face"))
        return f
    return keys, props, 24, face


def mic_stand(head):
    """procedural chrome stage microphone on a boom-less straight stand with a tripod base (original prop)"""
    x0 = head[0] + 8; base_y = FLOOR - 2
    pole = draw_lines([((x0, head[1] + 26), (x0, base_y - 10))], 5, (0.42, 0.42, 0.45))
    hi = draw_lines([((x0 - 1, head[1] + 26), (x0 - 1, base_y - 10))], 1, (0.85, 0.85, 0.88))
    legs = draw_lines([((x0, base_y - 40), (x0 - 46, base_y)), ((x0, base_y - 40), (x0 + 40, base_y)),
                       ((x0, base_y - 40), (x0 - 6, base_y))], 4, (0.2, 0.2, 0.22))
    clip = draw_lines([((x0, head[1] + 26), (head[0], head[1] + 8))], 6, (0.18, 0.18, 0.2))
    m = np.zeros((1024, 1024), np.uint8)
    cv2.ellipse(m, (int(head[0]), int(head[1])), (9, 15), 30, 0, 360, 255, -1, cv2.LINE_AA)
    a = m.astype(np.float32) / 255
    mesh = (((XX // 3 + YY // 3) % 2) * 0.15 + 0.35).astype(np.float32)
    headL = np.dstack([mesh, mesh, mesh * 1.05, a])
    out = over(over(over(over(legs, pole), hi), clip), headL)
    return out


def act_rhowarr(C):
    """Shadow boxing: orthodox stance, bob and weave, jab - jab - cross - hook - duck, fists return to guard."""
    guard = dict(lean=8, dx=0, thigh_L=16, knee_L=18, foot_L=4, thigh_R=-14, knee_R=16, foot_R=-6,
                 hand_L=[-70, 30], bend_L=1, hand_R=[-40, 40], bend_R=1)
    jab = dict(guard, lean=13, dx=-8, hand_L=[-200, 30])
    cross = dict(guard, lean=16, dx=-16, thigh_R=-20, foot_R=-14, hand_L=[-60, 40], hand_R=[-210, 34])
    hook = dict(guard, lean=6, dx=-6, hand_L=[-150, 20], bend_L=1, hand_R=[-50, 50])
    duck = dict(guard, lean=13, dx=-4, knee_L=30, knee_R=30, thigh_L=24, hand_L=[-60, 60], hand_R=[-36, 66])
    keys = [(0, guard), (2, jab), (4, guard), (6, jab), (8, guard), (10, cross), (13, guard), (15, hook),
            (17, guard), (19, duck), (22, guard), (24, guard)]

    def props(P, T): return {"front": [], "socket": {}}
    return keys, props, 24


ACTS = {"aero": act_aero, "varon": act_varon, "rassira": act_rassira, "togruta": act_togruta, "rhowarr": act_rhowarr}


def render_char(ch, fps=12, sub=1):
    C = Char(ch); C.build()
    r = ACTS[ch](C)
    keys, props, n = r[0], r[1], r[2]; facef = r[3] if len(r) > 3 else None
    od = OUT / f"{ch}_{CAST[ch]['action']}"; (od / "frames").mkdir(parents=True, exist_ok=True)
    data = {"character": ch, "action": CAST[ch]["action"], "outfit_set": CAST[ch]["set"], "view": VIEW,
            "facing": "screen-left", "space": "GW1", "floorY": FLOOR, "pxPerCm": PX, "fps": fps,
            "rig": f"rig/rig_{ch}.json", "keys": [[t, {k: v for k, v in P.items()}] for t, P in keys], "frames": []}
    frames = []
    shots = {t for t, P in keys if P.get("shot")}
    for i in range(n + 1):
        P = interp(keys, i)
        P["shot_now"] = i in shots
        T, bob = C.grounded(P)
        if ch == "varon":     # both hands ride the carbine (IK to its grip / foregrip each frame)
            pr = props(P, T)
            sh = {s: ap(T["pelvis"], C.J0[f"shoulder_{s}"]) for s in "LR"}
            inv = np.linalg.inv(T["pelvis"])
            P["hand_L"] = (ap(inv, pr["grip"]) - C.J0["shoulder_L"]).tolist()
            P["hand_R"] = (ap(inv, pr["fore"]) - C.J0["shoulder_R"]).tolist(); P["bend_R"] = 1
            T, bob = C.grounded(P)
        pr = props(P, T)
        face = facef(P, T) if facef else None
        if face is not None:
            face = np.dstack([face[..., :3], face[..., 3]])
        cv = C.render_body(T, pr.get("front", []), pr.get("back", []), pr.get("mid", []), face=face)
        Image.fromarray((np.clip(cv, 0, 1) * 255).astype(np.uint8), "RGBA").save(od / "frames" / f"{ch}_{CAST[ch]['action']}_f{i:02d}.png")
        frames.append(cv)
        data["frames"].append({"index": i, "bob_px": round(float(bob), 2),
                               "pose": {k: (round(v, 2) if isinstance(v, float) else v) for k, v in P.items()
                                        if not isinstance(v, np.ndarray)},
                               "joints": C.anchors(T), "props": pr.get("socket", {})})
        print(ch, "frame", i, flush=True)
    (od / f"{ch}_{CAST[ch]['action']}_anchors.json").write_text(json.dumps(data, indent=1, default=float))
    export(frames, od, f"{ch}_{CAST[ch]['action']}", fps)
    return od


def export(frames, od, name, fps):
    bb = None
    for cv in frames:
        ys, xs = np.where(cv[..., 3] > 0.05)
        b = (xs.min(), ys.min(), xs.max(), ys.max())
        bb = b if bb is None else (min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3]))
    x0, y0, x1, y1 = max(0, bb[0] - 24), max(0, bb[1] - 24), min(1024, bb[2] + 24), min(1024, bb[3] + 12)
    ims = []
    for cv in frames:
        out = np.ones((1024, 1024, 3), np.float32) * np.array([246, 244, 239], np.float32) / 255
        out = cv[..., :3] * cv[..., 3:4] + out * (1 - cv[..., 3:4])
        im = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).crop((x0, y0, x1, y1))
        ImageDrawFloor(im, FLOOR - y0)
        ims.append(im)
    ims[0].save(od / f"{name}.webp", save_all=True, append_images=ims[1:], duration=int(1000 / fps), loop=0, quality=88)
    cols = 8; w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * w, rows * h), (246, 244, 239))
    for k, im in enumerate(ims): sh.paste(im, ((k % cols) * w, (k // cols) * h))
    sh.save(od / f"{name}_sheet.png")
    (od / f"{name}_crop.json").write_text(json.dumps({"crop_box_GW1": [int(x0), int(y0), int(x1), int(y1)], "fps": fps}))


def ImageDrawFloor(im, y):
    from PIL import ImageDraw
    ImageDraw.Draw(im).line([(0, y), (im.width, y)], fill=(200, 196, 188), width=2)


if __name__ == "__main__":
    only = os.environ.get("ANIM_ONLY", ",".join(CAST)).split(",")
    steps = os.environ.get("ANIM_STEP", "plate,render").split(",")
    for ch in only:
        if "plate" in steps:
            C = Char(ch); print(C.make_plate(), flush=True)
        if "render" in steps:
            print(render_char(ch), flush=True)
