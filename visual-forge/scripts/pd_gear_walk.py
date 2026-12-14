"""Aero walk v2 (evened bob) wearing the cut starter outfit: every item is its own layer riding the same rig, bound as
in gear/aero/bind_aero.json. Writes paperdoll/rig/walk_aero_v2/: frames (bare, starter, gearonly), per-frame bone
transforms + joints + sockets + item placements (aero_walk_v2_frames.json)."""
import json, os, sys
from pathlib import Path
os.environ.setdefault("WALK_OUT", "walk_aero_v2")
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_walk as W

R = W.R; G = R / "gear" / "aero"; OUT = W.OUT; V = "profileL"
BIND_REL = os.environ.get("WALK_BIND", "gear/aero/bind_aero.json"); BIND = json.load(open(R / BIND_REL))
TAG = os.environ.get("WALK_TAG", "starter")
HIP = W.J0["hip_L"][1]
BONE_ALIAS = {"spine": "pelvis", "head": "pelvis"}   # the walk keeps the trunk and head rigid with the pelvis


def load_gear():
    items = {}
    for it, e in sorted(BIND["items"].items(), key=lambda kv: kv[1]["z"]):
        lay = W.rgba(R / e["layers"][V])
        ab = np.asarray(Image.open(R / e["armband"][V])).astype(np.float32) / 255.0
        hd = np.asarray(Image.open(R / e["hide"][V])).astype(np.float32) / 255.0
        arm = lay.copy(); arm[..., 3] *= ab
        rest = lay.copy(); rest[..., 3] *= 1 - ab
        up = R / e["layers"][V].replace(f"_{V}_GW1", f"_under_{V}_GW1")
        if up.exists():   # fabric beneath the item's own sleeve: shows when the sleeve swings away
            u = W.rgba(up); a_ = u[..., 3:4]
            rest[..., :3] = u[..., :3] * a_ + rest[..., :3] * (1 - a_); rest[..., 3] = np.maximum(rest[..., 3], u[..., 3])
        items[it] = dict(e=e, layer=lay, arm=arm, rest=rest, hide=hd)
    return items


def body_with_hides(L, items):
    hide = np.clip(sum(v["hide"] for v in items.values()), 0, 1)
    B = dict(L)
    for k in ("body",):   # arms are drawn over the garments; hides apply to the trunk and legs only
        x = L[k].copy(); x[..., 3] *= 1 - hide; B[k] = x
    return B


def render(f, L, items, show_body=True, show_gear=True):
    T, bob = W.solve_grounded(f)
    over = W.over
    Bo = (lambda c, x: over(c, x)) if show_body else (lambda c, x: c)
    Go = (lambda c, x: over(c, x)) if show_gear else (lambda c, x: c)
    legW = {s: W.leg_weights(s) for s in "LR"}
    armW = {s: W.arm_weights(s) for s in "LR"}
    body = L["body"]
    cv = np.zeros((1024, 1024, 4), np.float32)
    # 1 far arm
    cv = Bo(cv, W.darken(W.warp(L["arm"], armW["R"], T), 0.62))
    for it, g in items.items():
        if g["arm"][..., 3].sum() > 150: cv = Go(cv, W.darken(W.warp(g["arm"], armW["R"], T), 0.62))
    # 2 far leg
    cv = Bo(cv, W.darken(W.warp(W.mask_rows(body, HIP - 40), legW["R"], T)))
    for it, g in items.items():
        if g["e"]["class"] in ("legwear", "cloth_full"):
            cv = Go(cv, W.darken(W.warp(W.mask_rows(g["rest"], HIP - 40), legW["R"], T)))
    # 3 torso
    cv = Bo(cv, W.warp(W.mask_rows(body, None, HIP + 45), {"pelvis": np.ones_like(W.YY)}, T))
    for it, g in items.items():
        if g["e"]["class"] in ("legwear", "cloth_full"):
            cv = Go(cv, W.warp(W.mask_rows(g["rest"], None, HIP + 45), {"pelvis": np.ones_like(W.YY)}, T))
    # 4 near leg
    cv = Bo(cv, W.warp(W.mask_rows(body, HIP - 40), legW["L"], T))
    for it, g in items.items():
        if g["e"]["class"] in ("legwear", "cloth_full"):
            cv = Go(cv, W.warp(W.mask_rows(g["rest"], HIP - 40), legW["L"], T))
    # 5 torso cloth (hem flexes with the thighs)
    for it, g in items.items():
        if g["e"]["class"] == "torso_cloth": cv = Go(cv, W.warp(g["rest"], W.skirt_weights(), T))
    # 6 rigid
    place = {}
    for it, g in items.items():
        if g["e"]["class"] == "rigid":
            A = T[BONE_ALIAS.get(g["e"]["bone"], g["e"]["bone"])]
            cv = Go(cv, W.affine_img(g["rest"], A))
            place[it] = {"bone": g["e"]["bone"], "matrix_2x3": np.round(A[:2], 5).tolist()}
    # 7 near arm
    cv = Bo(cv, W.warp(L["arm"], armW["L"], T))
    for it, g in items.items():
        if g["arm"][..., 3].sum() > 150: cv = Go(cv, W.warp(g["arm"], armW["L"], T))
    bones = {k: np.round(v[:2], 5).tolist() for k, v in T.items()}
    return cv, {"bob_px": round(float(bob), 2), "bone_matrices_2x3": bones, "rigid_items": place}


if __name__ == "__main__":
    L0 = W.build_layers(); items = load_gear(); L = body_with_hides(L0, items)
    frames = [None] + list(range(8))
    data = {"character": "aero", "view": V, "space": "GW1", "facing": "screen-left", "rig": "rig/rig_aero.json",
            "bind": BIND_REL, "cycle": {"thigh": W.THIGH, "knee_flex": W.KNEE, "foot_pitch": W.FOOT, "lean": W.LEAN},
            "note": "matrices map bind (GW1) points to frame points: p' = M[:, :2] p + M[:, 2]. Frame 0 = bind (identity).",
            "frames": []}
    for i, f in enumerate(frames):
        for tag, sb, sg, LL in (("bare", True, False, L0), (TAG, True, True, L), ("gearonly" if TAG == "starter" else f"{TAG}_gearonly", False, True, L)):
            cv, meta = render(f, LL, items, sb, sg)
            Image.fromarray((np.clip(cv, 0, 1) * 255).astype(np.uint8), "RGBA").save(OUT / "frames" / f"aero_walk_{tag}_f{i}.png")
        _, jm = W.render(f, L0, dressed=False)   # joints + rig sockets for the same frame
        data["frames"].append({"index": i, "walk_frame": f, **meta, "joints": jm["joints"], "sockets": jm["sockets"]})
        print("frame", i, flush=True)
    (OUT / ("aero_walk_v2_frames.json" if TAG == "starter" else f"aero_walk_{TAG}_frames.json")).write_text(json.dumps(data, indent=1))
