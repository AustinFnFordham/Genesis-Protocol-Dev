"""Programmatic adjustable-belt proof (equipment set 1).

Real programmatic fitting, no image generation at fit time:
  * strap  = flexible/adjustable: a tilted elliptical ring fitted to each character's own waist (width from the FRONT
             silhouette, depth from the PROFILE silhouette, + clearance), projected orthographically into front /
             profileL / rear; the strap texture is mapped by ARC LENGTH, so the same physical strap is continuous
             across views and simply gets longer/shorter per character (regional fit, not height scaling).
  * buckle / clips / holster = rigid hardware: fixed physical size (cm -> px at 3.6 px/cm), placed on ring sockets,
             orientation from the ring's surface normal (projection foreshortening only, never deformation).
  * nesting: clips and holster are children of the belt (attach to belt sockets); removing the belt removes them.
  * occlusion: hardware whose normal faces away is drawn BEHIND the body; arms (Qwen-painted occluder masks) are in
             front of everything belt-related.
Outputs (artwork / fitting geometry / metadata kept separate):
  equipment/belt/fit/{ch}_{view}_{part}.png   RGBA layers in GW1 space
  equipment/belt/geometry/{ch}_belt_fit.svg   ring, sockets, coverage region per view
  equipment/belt/belt_item.json               item metadata (components, materials, fitting strategies, compatibility)
  equipment/belt/geometry/{ch}_belt_fit.json  per-character fit result (anchors, measurements)
"""
import json, math, hashlib, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image

R = Path("E:/StarWars/visual-forge/paperdoll")
B = R / "equipment" / "belt"; ART = B / "art"; FIT = B / "fit"; GEO = B / "geometry"
for d in (FIT, GEO): d.mkdir(parents=True, exist_ok=True)
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
PX = REG["pxPerCm"]; FLOOR = REG["floorY"]; SS = 3            # supersampling
VIEWS = ("front", "profileL", "rear")
# size variants (physical, cm). Rigid hardware has fixed geometry within a variant.
VARIANTS = {
    "M": {"strap_w": 4.0, "buckle": (6.5, 4.6), "clip": (3.0, 6.2), "holster": (11.0, 20.0), "clearance": 0.4,
          "dip": 3.0, "thick": {"buckle": 1.0, "clip": 1.6, "holster": 4.5}},
    "L": {"strap_w": 5.5, "buckle": (8.4, 5.9), "clip": (3.0, 6.2), "holster": (11.0, 20.0), "clearance": 1.6,
          "dip": 3.5, "thick": {"buckle": 1.2, "clip": 1.6, "holster": 4.5}},
}
CHARS = {  # belt line as fraction of (cranial) height measured up from the floor; variant
    "aero": {"variant": "M", "beltFrac": 0.545}, "varon": {"variant": "M", "beltFrac": 0.545},
    "rassira": {"variant": "M", "beltFrac": 0.55}, "togruta": {"variant": "M", "beltFrac": 0.55},
    "rhowarr": {"variant": "L", "beltFrac": 0.53},
}
# sockets on the ring, angle theta: 0 = front centre, +90 = character's LEFT side (anatomical), 180 = back
SOCKETS = {"buckle": 0.0, "clip_L": 38.0, "clip_R": -38.0, "holster_L": 100.0, "holster_R": -100.0}


def load_view(ch, view, under=None):
    """under: list of GW1 layer path templates containing '{view}' that are worn beneath the belt (e.g. a tunic)"""
    seed = REG["characters"][ch]["seed"]
    img = Image.open(R / "selected" / f"{ch}_s{seed}_{view}_GW1.png").convert("RGBA")
    for u in (under or []):
        img = Image.alpha_composite(img, Image.open(str(u).format(view=view)).convert("RGBA"))
    im = np.asarray(img)
    arms = np.zeros(im.shape[:2], bool)
    mp = R / "occluders" / f"arms_{ch}_panel_mask.png"
    if mp.exists():
        pm = Image.open(mp).convert("L"); i = VIEWS.index(view)
        t = REG["characters"][ch]["views"][view]["panelToGW1"]; s = t["scale"]
        sl = pm.crop((i * 512, 0, (i + 1) * 512, 960)).resize((round(512 * s), round(960 * s)), Image.BILINEAR)
        cv_ = Image.new("L", (1024, 1024), 0); cv_.paste(sl, (t["dx"], t["dy"]))
        arms = cv2.dilate((np.asarray(cv_) > 127).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return im, arms


def torso_span(alpha, arms, y0, y1):
    """median torso segment (excluding arm pixels) over rows y0..y1 -> (left, right)"""
    ls, rs = [], []
    for y in range(int(y0), int(y1) + 1):
        row = (alpha[y] > 128) & ~arms[y]
        xs = np.where(row)[0]
        if len(xs) == 0: continue
        segs = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
        seg = max(segs, key=len)                    # torso = widest run
        ls.append(seg[0]); rs.append(seg[-1])
    return float(np.median(ls)), float(np.median(rs))


def ring_arclen(a, b, n=3600):
    th = np.linspace(-math.pi, math.pi, n + 1)
    x, z = a * np.sin(th), b * np.cos(th)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(z)))])
    return th, s


def fit_character(ch, under=None):
    cfg = CHARS[ch]; V = VARIANTS[cfg["variant"]]
    H = REG["characters"][ch]["heightCm"]
    yc = FLOOR - cfg["beltFrac"] * H * PX
    half = V["strap_w"] * PX / 2
    views = {v: load_view(ch, v, under) for v in VIEWS}
    fl, fr = torso_span(views["front"][0][..., 3], views["front"][1], yc - half, yc + half)
    pl, pr = torso_span(views["profileL"][0][..., 3], np.zeros_like(views["profileL"][1]), yc - half, yc + half)
    rl, rr = torso_span(views["rear"][0][..., 3], views["rear"][1], yc - half, yc + half)
    clr = V["clearance"] * PX
    a = (fr - fl) / 2 + clr; b = (pr - pl) / 2 + clr
    cx = {"front": (fl + fr) / 2, "rear": (rl + rr) / 2, "profileL": (pl + pr) / 2}
    th_tab, s_tab = ring_arclen(a, b)
    circ = s_tab[-1]
    return {"ch": ch, "variant": cfg["variant"], "V": V, "yc": yc, "a": a, "b": b, "cx": cx, "views": views,
            "th_tab": th_tab, "s_tab": s_tab, "circumference_cm": circ / PX,
            "measure": {"waistWidthCm": (fr - fl) / PX, "waistDepthCm": (pr - pl) / PX}}


def project(F, view, X, Z):
    """body frame (X = character's left, Z = forward) -> screen x"""
    if view == "front": return F["cx"]["front"] + X
    if view == "rear": return F["cx"]["rear"] - X
    return F["cx"]["profileL"] - Z                    # profileL faces screen-left


def view_dir(view):
    return {"front": (0.0, 1.0), "rear": (0.0, -1.0), "profileL": (1.0, 0.0)}[view]   # (X, Z) toward the viewer


def ring_point(F, th):
    X, Z = F["a"] * math.sin(th), F["b"] * math.cos(th)
    y = F["yc"] + (F["V"]["dip"] * PX / 2) * (Z / F["b"])      # hip belt sits lower at the front
    nx, nz = math.sin(th) / F["a"], math.cos(th) / F["b"]; nn = math.hypot(nx, nz)
    return X, Z, y, (nx / nn, nz / nn)


def render_strap(F, view):
    tex = Image.open(ART / "belt_strap_texture.png").convert("RGBA")
    sh = F["V"]["strap_w"] * PX * SS
    tex = np.asarray(tex.resize((round(tex.width * sh / tex.height), round(sh)), Image.LANCZOS)).astype(np.float32)
    tw = tex.shape[1]
    out = np.zeros((1024 * SS, 1024 * SS, 4), np.float32)
    th = F["th_tab"]; s = F["s_tab"] * SS
    vx, vz = view_dir(view)
    for i in range(len(th)):
        X, Z, y, (nx, nz) = ring_point(F, th[i])
        if X * vx + Z * vz <= 0: continue                         # far half of the ring is hidden by the body
        facing = nx * vx + nz * vz
        sx = int(round(project(F, view, X, Z) * SS))
        u = int(s[i]) % tw
        col = tex[:, u].copy()
        col[:, :3] *= 0.55 + 0.45 * max(0.0, facing) ** 0.6      # wrap shading toward the silhouette edge
        y0 = int(round(y * SS - sh / 2))
        h = min(col.shape[0], out.shape[0] - y0)
        if 0 <= sx < out.shape[1]:
            out[y0:y0 + h, sx] = col[:h]
    out[..., 3] = cv2.morphologyEx(out[..., 3], cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8))   # fill column gaps
    for c in range(3):
        out[..., c] = cv2.morphologyEx(out[..., c], cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8))
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA").resize((1024, 1024), Image.LANCZOS)


def render_rigid(F, view, part, th_deg, art_file, size_cm, yoff_cm=0.0, top_anchor=False, flip=False):
    """returns (RGBA layer, behind_body flag, anchor xy, facing)"""
    th = math.radians(th_deg)
    X, Z, y, (nx, nz) = ring_point(F, th)
    vx, vz = view_dir(view)
    facing = nx * vx + nz * vz
    art = Image.open(ART / art_file).convert("RGBA")
    if flip: art = art.transpose(Image.FLIP_LEFT_RIGHT)
    w = max(abs(facing) * size_cm[0], F["V"]["thick"][part]) * PX
    h = size_cm[1] * PX
    if abs(facing) < 0.35:                                         # edge-on: compressed art + darken (missing edge art)
        art = Image.fromarray((np.asarray(art).astype(np.float32) * [0.6, 0.6, 0.6, 1]).astype(np.uint8), "RGBA")
    a = art.resize((max(1, round(w * SS)), max(1, round(h * SS))), Image.LANCZOS)
    sx = project(F, view, X, Z)
    ay = y + yoff_cm * PX
    top = ay - (0 if top_anchor else h / 2)
    lay = Image.new("RGBA", (1024 * SS, 1024 * SS), (0, 0, 0, 0))
    lay.paste(a, (round((sx - w / 2) * SS), round(top * SS)), a)
    lay = lay.resize((1024, 1024), Image.LANCZOS)
    behind = (X * vx + Z * vz) < 0 and facing < 0
    return lay, behind, (round(sx, 1), round(ay, 1)), round(facing, 3)


def occlude(layer, F, view, behind):
    im, arms = F["views"][view]
    L = np.asarray(layer).copy()
    if behind:
        L[..., 3] = (L[..., 3].astype(np.float32) * (1 - im[..., 3] / 255.0)).astype(np.uint8)   # under the body
    L[..., 3][arms] = 0                                                                        # arms in front
    return Image.fromarray(L, "RGBA")


def fit_and_render(ch, holster_side="L", under=None, tag=""):
    F = fit_character(ch, under); V = F["V"]
    res = {"character": ch, "tag": tag, "wornOver": [str(u) for u in (under or [])], "variant": F["variant"], "beltLineY_GW1": round(F["yc"], 1),
           "ellipse_px": {"a": round(F["a"], 2), "b": round(F["b"], 2)}, "strapLengthCm": round(F["circumference_cm"], 1),
           "measurements": {k: round(v, 1) for k, v in F["measure"].items()}, "views": {}}
    for view in VIEWS:
        parts = {}
        parts["strap"] = occlude(render_strap(F, view), F, view, False)
        anchors = {}
        for sock in ("buckle", "clip_L", "clip_R", f"holster_{holster_side}"):
            th = SOCKETS[sock]
            if sock == "buckle":
                lay, beh, xy, fc = render_rigid(F, view, "buckle", th, "belt_buckle.png", V["buckle"])
                if fc <= 0: lay = Image.new("RGBA", (1024, 1024)); beh = False
            elif sock.startswith("clip"):
                lay, beh, xy, fc = render_rigid(F, view, "clip", th, "belt_clip.png", V["clip"], yoff_cm=-V["strap_w"] / 2 + 0.3,
                                                top_anchor=True)
                if fc <= -0.2: lay = Image.new("RGBA", (1024, 1024)); beh = False   # fully hidden behind torso
            else:
                lay, beh, xy, fc = render_rigid(F, view, "holster", th, "belt_holster.png", V["holster"],
                                                yoff_cm=-V["strap_w"] / 2 - 1.0, top_anchor=True,
                                                flip=(view == "rear"))
            parts[sock] = occlude(lay, F, view, beh)
            anchors[sock] = {"xy": xy, "facing": fc, "behindBody": bool(beh)}
        for k, img in parts.items():
            img.save(FIT / f"{ch}{tag}_{view}_{k}.png")
        socks = {}
        for name, thd in SOCKETS.items():   # every socket, for runtime attachment (viewer / application)
            X, Z, y, (nx, nz) = ring_point(F, math.radians(thd)); vx, vz = view_dir(view)
            socks[name] = {"theta": thd, "x": round(project(F, view, X, Z), 2), "y": round(y, 2),
                           "facing": round(nx * vx + nz * vz, 4), "behindBody": bool((X * vx + Z * vz) < 0 and (nx * vx + nz * vz) < 0)}
        res["views"][view] = {"anchors": anchors, "sockets": socks, "centerX": round(F["cx"][view], 1)}
    res["hardware_cm"] = {"strap_w": V["strap_w"], "buckle": V["buckle"], "clip": V["clip"], "holster": V["holster"], "thick": V["thick"]}
    write_svg(F, res)
    json.dump(res, open(GEO / f"{ch}{tag}_belt_fit.json", "w"), indent=1)
    return F, res


def write_svg(F, res):
    """fitting geometry: projected ring (visible + hidden), strap coverage band, sockets, per view side by side"""
    parts = []
    for i, view in enumerate(VIEWS):
        ox = i * 1024; vx, vz = view_dir(view); vis, hid = [], []
        for t in np.linspace(-math.pi, math.pi, 181):
            X, Z, y, _ = ring_point(F, t)
            p = f"{project(F, view, X, Z) + ox:.1f},{y:.1f}"
            (vis if X * vx + Z * vz > 0 else hid).append(p)
        hw = F["V"]["strap_w"] * PX / 2
        parts.append(f'<g id="{view}"><text x="{ox + 20}" y="40" font-size="28">{res["character"]} {view}</text>')
        parts.append(f'<polyline points="{" ".join(hid)}" fill="none" stroke="#888" stroke-dasharray="6 4"/>')
        parts.append(f'<polyline points="{" ".join(vis)}" fill="none" stroke="#e0a000" stroke-width="{2 * hw:.1f}" '
                     f'stroke-opacity="0.35" id="{view}_coverage_strap"/>')
        for k, a in res["views"][view]["anchors"].items():
            x, y = a["xy"]
            parts.append(f'<circle cx="{x + ox}" cy="{y}" r="5" fill="{"#c00" if a["behindBody"] else "#06c"}" id="{view}_socket_{k}"/>'
                         f'<text x="{x + ox + 8}" y="{y - 8}" font-size="14">{k} f={a["facing"]}</text>')
        parts.append("</g>")
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="3072" height="1024" viewBox="0 0 3072 1024">'
           f'<!-- GW1 coordinates; ellipse a={F["a"]:.2f}px b={F["b"]:.2f}px; beltLineY={F["yc"]:.1f} -->'
           + "".join(parts) + "</svg>")
    (GEO / f"{res['character']}{res['tag']}_belt_fit.svg").write_text(svg)


def composite(ch, view, equipped):
    """state = list of equipped parts; returns RGB image composited over the GW1 base on a neutral backdrop"""
    im, _ = load_view(ch, view)
    bg = Image.new("RGBA", (1024, 1024), (236, 234, 230, 255))
    base = Image.fromarray(im, "RGBA")
    under = [p for p in equipped if p.startswith("holster") or p.startswith("clip")]
    # 'behind body' parts were already masked to body-free pixels, so drawing order base->parts is correct for both cases
    out = Image.alpha_composite(bg, base)
    for p in ["strap", "buckle"] + [u for u in under if u.startswith("clip")] + [u for u in under if u.startswith("holster")]:
        if p in equipped or p == "strap" and "strap" in equipped:
            f = FIT / f"{ch}_{view}_{p}.png"
            if f.exists(): out = Image.alpha_composite(out, Image.open(f))
    return out.convert("RGB")


ITEM = {
    "id": "belt_adjustable_01", "slot": "belt", "version": "0.1-proof", "status": "proof, not approved",
    "components": {
        "strap": {"material": "leather", "behaviour": "flexible-adjustable: length follows waist ring; width fixed per size variant",
                  "art": "art/belt_strap_texture.png", "fitting": "programmatic: elliptical ring (front width x profile depth) + arc-length texture"},
        "buckle": {"material": "metal", "behaviour": "rigid hardware: fixed size/geometry, translate/rotate only", "art": "art/belt_buckle.png",
                   "socket": "buckle (theta 0)"},
        "clips": {"material": "metal", "behaviour": "rigid, independent child items attached to belt sockets", "art": "art/belt_clip.png",
                  "sockets": ["clip_L (theta +38)", "clip_R (theta -38)"]},
        "holster": {"material": "leather (stiff)", "behaviour": "rigid-ish child item; follows parent socket", "art": "art/belt_holster.png",
                    "sockets": ["holster_L (theta +100)", "holster_R (theta -100)"], "note": "front/rear edge-on views use compressed side art: dedicated edge-on art = missing-art"},
    },
    "sizeVariants": VARIANTS,
    "fittingStrategy": {"aero": "adjustable (M)", "varon": "adjustable (M)", "rassira": "adjustable (M)", "togruta": "adjustable (M)",
                        "rhowarr": "size variant L (large body: wider strap, larger buckle, extra fur clearance); claws unaffected"},
    "nesting": "clip -> belt.socket(clip_*); holster -> belt.socket(holster_*); unequipping belt unequips children",
    "occlusion": "hardware with back-facing normal drawn behind body; arm occluder masks (Qwen-painted, occluders/) always in front",
    "coordinates": "GW1 (1024x1024, floorY 984, 3.6 px/cm, originX 512); body frame X=character's anatomical left, Z=forward",
    "notGameplayData": "visual metadata only; no stats, no gameplay definitions touched",
}

if __name__ == "__main__":
    json.dump(ITEM, open(B / "belt_item.json", "w"), indent=1)
    for ch in (sys.argv[1:] or CHARS):
        F, res = fit_and_render(ch)
        print(ch, res["variant"], "strap", res["strapLengthCm"], "cm", res["measurements"], res["ellipse_px"])
