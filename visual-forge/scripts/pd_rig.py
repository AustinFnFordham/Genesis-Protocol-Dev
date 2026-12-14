"""Fixed bind skeleton (rig) per character and view, in GW1 space (1024 px, floorY 984, 3.6 px/cm).
Joint heights are anthropometric fractions of cranial height H; x positions come from each character's own silhouette
and arm-occluder mask. The bind pose IS the standing pose: every animation frame is bind + per-bone rotation deltas,
so a zero-delta frame reproduces the approved base exactly.
Writes rig/rig_{ch}.json, rig/rig_{ch}.svg and rig/RG1_rigs.webp."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_pauldron as P  # gw1_mask, REG

R = P.R; OUT = R / "rig"; OUT.mkdir(exist_ok=True)
REG = P.REG; FLOOR = REG["floorY"]; PX = REG["pxPerCm"]
CHARS = ("aero", "varon", "rassira", "togruta", "rhowarr")
FRAC = {"head_top": 1.0, "neck": 0.87, "shoulder": 0.818, "chest": 0.72, "elbow": 0.63, "hip": 0.53, "wrist": 0.485,
        "knee": 0.285, "ankle": 0.039}
BONES = [("pelvis", "root", "chest"), ("spine", "chest", "neck"), ("head", "neck", "head_top"),
         ("upperarm_L", "shoulder_L", "elbow_L"), ("forearm_L", "elbow_L", "wrist_L"), ("hand_L", "wrist_L", "hand_tip_L"),
         ("upperarm_R", "shoulder_R", "elbow_R"), ("forearm_R", "elbow_R", "wrist_R"), ("hand_R", "wrist_R", "hand_tip_R"),
         ("thigh_L", "hip_L", "knee_L"), ("shin_L", "knee_L", "ankle_L"), ("foot_L", "ankle_L", "toe_L"),
         ("thigh_R", "hip_R", "knee_R"), ("shin_R", "knee_R", "ankle_R"), ("foot_R", "ankle_R", "toe_R")]
PARENT = {"pelvis": None, "spine": "pelvis", "head": "spine", "upperarm_L": "spine", "forearm_L": "upperarm_L",
          "hand_L": "forearm_L", "upperarm_R": "spine", "forearm_R": "upperarm_R", "hand_R": "forearm_R",
          "thigh_L": "pelvis", "shin_L": "thigh_L", "foot_L": "shin_L", "thigh_R": "pelvis", "shin_R": "thigh_R",
          "foot_R": "shin_R"}


def yf(ch, f): return FLOOR - f * REG["characters"][ch]["heightCm"] * PX


def alpha(ch, view):
    sd = REG["characters"][ch]["seed"]
    return np.asarray(Image.open(R / "selected" / f"{ch}_s{sd}_{view}_GW1.png"))[..., 3] > 128


def runs(row):
    xs = np.where(row)[0]
    if not len(xs): return []
    cut = np.where(np.diff(xs) > 1)[0]
    return [(int(a), int(b)) for a, b in zip(np.r_[xs[0], xs[cut + 1]], np.r_[xs[cut], xs[-1]])]


def arm_components(ch, view):
    m = P.gw1_mask(ch, view).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    comps = sorted([k for k in range(1, n) if st[k, cv2.CC_STAT_AREA] > 300], key=lambda k: -st[k, cv2.CC_STAT_AREA])
    return lab, comps, cen


def row_center(mask, y, band=4):
    y = int(round(y)); sl = mask[max(0, y - band):y + band + 1]
    xs = np.where(sl.any(0))[0]
    return float(xs.mean()) if len(xs) else None


def arm_chain(mask, ch, body=None, flags=None, tag="", edge=0):
    ys = np.where(mask.any(1))[0]; top, bot = ys.min(), ys.max()
    pts = {}
    for j in ("shoulder", "elbow", "wrist"):
        y = yf(ch, FRAC[j])
        x = row_center(mask, y)
        if x is None or (j == "shoulder" and top > y + 20):
            if j == "shoulder" and body is not None:     # occluder mask misses the upper arm: use the torso at shoulder height
                row = body[int(y)] | mask[int(y)]
                r = [r for r in runs(row) if r[1] - r[0] > 6]; r = max(r, key=lambda r: r[1] - r[0])
                ins = 0.065 * REG["characters"][ch]["heightCm"] * PX     # joint centre sits inside the deltoid edge
                x = r[0] + 0.55 * (r[1] - r[0]) if edge == 0 else (r[1] - ins if edge > 0 else r[0] + ins)
            else: x = row_center(mask, top + 6); y = max(y, top + 6)
            if flags is not None: flags.append(f"{j}{tag}: estimated (arm occluder mask does not reach this joint)")
        pts[j] = [round(x, 1), round(float(y), 1)]
    pts["hand_tip"] = [round(row_center(mask, bot - 3), 1), float(bot)]
    return pts


def leg_chain(a, arms, ch, view, side_screen):
    """side_screen: 'lo' (screen-left leg), 'hi' (screen-right leg) or 'one' (profile: legs overlap)."""
    body = a & ~arms
    hr = max(runs(body[int(yf(ch, FRAC["hip"]))]), key=lambda r: r[1] - r[0])   # pelvis span bounds the legs
    out = {}
    prev = None
    for j in ("hip", "knee", "ankle"):
        y = yf(ch, FRAC[j]) if j != "hip" else yf(ch, 0.44)   # thigh centreline is read below the crotch
        rs = [r for r in runs(body[int(y)]) if r[1] - r[0] > 6]
        if side_screen == "one":
            if prev is not None: rs = [r for r in rs if abs((r[0] + r[1]) / 2 - prev) < 90] or rs
            r = (min(r[0] for r in rs), max(r[1] for r in rs))
        elif prev is None:
            rs = [r for r in rs if hr[0] - 25 <= (r[0] + r[1]) / 2 <= hr[1] + 25] or rs
            r = rs[0] if side_screen == "lo" else rs[-1]
        else: r = min(rs, key=lambda r: abs((r[0] + r[1]) / 2 - prev))   # follow the same leg down
        prev = (r[0] + r[1]) / 2
        out[j] = [round(prev, 1), round(float(yf(ch, FRAC[j])), 1)]
    foot = body[FLOOR - 14:FLOOR - 2]
    xs = np.where(foot.any(0))[0]
    if side_screen == "one":
        xs = xs[xs <= out["ankle"][0] + 0.05 * REG["characters"][ch]["heightCm"] * PX]   # ignore tail / clutter behind the heel
        out["toe"] = [float(xs.min()), float(FLOOR - 4)]; out["heel"] = [float(xs.max()), float(FLOOR - 2)]
    else:
        rs = runs(foot.any(0)); r = rs[0] if side_screen == "lo" else rs[-1]
        out["toe"] = [round((r[0] + r[1]) / 2, 1), float(FLOOR - 4)]; out["heel"] = [out["ankle"][0], float(FLOOR - 2)]
    return out


def rig(ch, view):
    a = alpha(ch, view); lab, comps, cen = arm_components(ch, view)
    arms = np.isin(lab, comps); body = a & ~arms
    J = {}; flags = []
    if view == "profileL":
        # profile faces screen-left: the visible (near) side is the character's LEFT; the far side shares the bind
        near = arm_chain(lab == comps[0], ch, body, flags, "_L")
        for k, v in near.items(): J[f"{k}_L"] = v; J[f"{k}_R"] = list(v)
        lg = leg_chain(a, arms, ch, view, "one")
        for k, v in lg.items(): J[f"{k}_L"] = v; J[f"{k}_R"] = list(v)
    else:
        two = sorted(comps[:2], key=lambda k: cen[k][0])
        # front: character's left = screen right; rear: character's left = screen left
        lk, rk = (two[1], two[0]) if view == "front" else (two[0], two[1])
        for side, k in (("L", lk), ("R", rk)):
            for j, v in arm_chain(lab == k, ch, body, flags, "_" + side, 1 if cen[k][0] > 512 else -1).items(): J[f"{j}_{side}"] = v
        for side, scr in (("L", "hi" if view == "front" else "lo"), ("R", "lo" if view == "front" else "hi")):
            for j, v in leg_chain(a, arms, ch, view, scr).items(): J[f"{j}_{side}"] = v
    cx_hip = (J["hip_L"][0] + J["hip_R"][0]) / 2
    J["root"] = [round(cx_hip, 1), round(float(yf(ch, FRAC["hip"])), 1)]
    for j in ("chest", "neck", "head_top"):
        y = yf(ch, FRAC[j])
        x = row_center(body, y if j != "head_top" else yf(ch, 0.93))   # cranial top (montrals / crests excluded)
        J[j] = [round(x, 1), round(float(y), 1)]
    # sockets that ride bones (attachment points for gear); local = bind position, the bone carries it
    S = {"head_anchor": {"bone": "head", "xy": J["head_top"], "note": "hair / helmets / expressions"},
         "neck_anchor": {"bone": "spine", "xy": J["neck"]},
         "shoulder_L": {"bone": "spine", "xy": J["shoulder_L"], "note": "pauldron"},
         "shoulder_R": {"bone": "spine", "xy": J["shoulder_R"]},
         "waist": {"bone": "pelvis", "xy": J["root"], "note": "belt ring; belt sockets bind to pelvis"},
         "hand_L": {"bone": "hand_L", "xy": J["wrist_L"]}, "hand_R": {"bone": "hand_R", "xy": J["wrist_R"]},
         "foot_L": {"bone": "foot_L", "xy": J["ankle_L"]}, "foot_R": {"bone": "foot_R", "xy": J["ankle_R"]}}
    return {"joints": J, "sockets": S, "flags": flags}


def svg(ch, data):
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="3072" height="1024" viewBox="0 0 3072 1024">']
    for i, v in enumerate(P.VIEWS):
        J = data["views"][v]["joints"]; ox = i * 1024
        s.append(f'<g id="{v}" transform="translate({ox},0)"><line x1="0" y1="{FLOOR}" x2="1024" y2="{FLOOR}" stroke="#888"/>')
        for b, j0, j1 in BONES:
            col = "#e0402a" if b.endswith("_L") else "#2a7fe0" if b.endswith("_R") else "#2aa84a"
            (x0, y0), (x1, y1) = J[j0], J[j1]
            s.append(f'<line id="{b}" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="4"/>')
        for k, (x, y) in J.items(): s.append(f'<circle id="j_{k}" cx="{x}" cy="{y}" r="6" fill="#fff" stroke="#000"/>')
        s.append("</g>")
    s.append("</svg>"); (OUT / f"rig_{ch}.svg").write_text("\n".join(s))


def draw_overlay(img, J, scale=1.0, ox=0, oy=0, w=3):
    d = ImageDraw.Draw(img)
    f = lambda p: ((p[0] - ox) * scale, (p[1] - oy) * scale)
    for b, j0, j1 in BONES:
        col = (224, 64, 42) if b.endswith("_L") else (42, 127, 224) if b.endswith("_R") else (42, 168, 74)
        d.line([f(J[j0]), f(J[j1])], fill=col, width=w)
    for k, p in J.items():
        x, y = f(p); d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 255, 255), outline=(0, 0, 0))


def sheet(all_):
    cw, chh, sc = 300, 520, 0.72
    out = Image.new("RGB", (cw * 15 + 40, chh * 1 + 90), (236, 234, 228)); d = ImageDraw.Draw(out)
    d.text((20, 12), "RG1  Bind rigs (GW1). Bind pose = standing pose = frame 0 of every animation. Red = character's LEFT, blue = RIGHT, green = spine. Profile: L/R chains share the bind.", fill=(20, 20, 20))
    i = 0
    for ch in CHARS:
        sd = REG["characters"][ch]["seed"]
        for v in P.VIEWS:
            im = Image.open(R / "selected" / f"{ch}_s{sd}_{v}_GW1.png").convert("RGBA")
            bg = Image.new("RGBA", im.size, (250, 249, 246, 255)); bg.alpha_composite(im)
            x0, y0 = 512 - cw / sc / 2, 984 - (chh - 30) / sc
            crop = bg.crop((int(x0), int(y0), int(x0 + cw / sc), int(984 + 20 / sc))).resize((cw, chh - 10), Image.LANCZOS)
            draw_overlay(crop, all_[ch]["views"][v]["joints"], sc, int(x0), int(y0), 3)
            out.paste(crop.convert("RGB"), (20 + i * cw, 60)); d.text((24 + i * cw, 44), f"{ch} {v}", fill=(20, 20, 20)); i += 1
    out.save(OUT / "RG1_rigs.webp", "WEBP", quality=92)


if __name__ == "__main__":
    all_ = {}
    for ch in CHARS:
        data = {"character": ch, "space": "GW1", "floorY": FLOOR, "pxPerCm": PX, "heightCm": REG["characters"][ch]["heightCm"],
                "seed": REG["characters"][ch]["seed"], "fractions": FRAC,
                "bones": [{"name": b, "from": j0, "to": j1, "parent": PARENT[b]} for b, j0, j1 in BONES],
                "angleConvention": "image coords (y down); +angle swings the bone's far end toward the facing direction (profileL: screen-left)",
                "views": {v: rig(ch, v) for v in P.VIEWS}}
        (OUT / f"rig_{ch}.json").write_text(json.dumps(data, indent=1)); svg(ch, data); all_[ch] = data
    sheet(all_); print("ok")
