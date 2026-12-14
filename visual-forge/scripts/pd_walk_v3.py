"""Aero walk v3: smooth leg motion. Same approved rig, same 8 key poses as v2 (THIGH/KNEE/FOOT unchanged at the keys),
but the leg angles are now continuous periodic curves (periodic Catmull-Rom through the keys) sampled at N frames
per cycle, and the grounding bob is computed on the continuous cycle and low-passed so the pelvis no longer pops.
v2 files are not touched: output goes to rig/walk_aero_v3/ (or WALK_OUT).

Env: WALK_N (frames per cycle, default 16), WALK_BIND / WALK_TAG as in pd_gear_walk (default starter outfit)."""
import json, os, sys
from pathlib import Path
os.environ.setdefault("WALK_OUT", "walk_aero_v3")
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_walk as W
import pd_gear_walk as GW

N = int(os.environ.get("WALK_N", "16"))
K = 8


def cr(keys, t):
    """periodic Catmull-Rom through keys (period len(keys)) at continuous t"""
    n = len(keys); i = int(np.floor(t)) % n; u = t - np.floor(t)
    p0, p1, p2, p3 = (keys[(i - 1) % n], keys[i], keys[(i + 1) % n], keys[(i + 2) % n])
    return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)


def pose(f):
    if f is None: return W.__dict__["_pose_v2"](None)
    a = {"lean": W.LEAN}
    for side, k in (("L", f), ("R", (f + 4) % K)):
        th, kn, ft = cr(W.THIGH, k), cr(W.KNEE, k), cr(W.FOOT, k)
        kn = max(kn, 0.0)                           # a knee never hyper-extends between keys
        a[f"thigh_{side}"] = th; a[f"shin_{side}"] = th - kn; a[f"foot_{side}"] = ft
    for side, leg in (("L", "R"), ("R", "L")):
        up = 0.62 * a[f"thigh_{leg}"]
        a[f"upperarm_{side}"] = up; a[f"forearm_{side}"] = up + 8 + max(0.0, up) * 0.9
    return a


W._pose_v2 = W.pose
W.pose = pose

# grounding bob on the continuous cycle, then periodic low-pass (keep 3 harmonics) so the pelvis glides
_ts = np.arange(64) * K / 64
_raw = []
for t in _ts:
    T = W.solve(t)
    low = max(max(W.ap(T[f"foot_{s}"], W.J0[f"heel_{s}"])[1], W.ap(T[f"foot_{s}"], W.J0[f"toe_{s}"])[1]) for s in "LR")
    _raw.append((W.FLOOR - 2) - low)
_raw = np.array(_raw); _F = np.fft.rfft(_raw); _F[4:] = 0; _bob = np.fft.irfft(_F, 64)


def bob_at(t):
    x = t / K * 64; i = int(np.floor(x)) % 64; u = x - np.floor(x)
    return (1 - u) * _bob[i] + u * _bob[(i + 1) % 64]


def solve_grounded(f):
    if f is None: return W.solve(None), 0.0
    b = bob_at(f); return W.solve(f, b), b


W.solve_grounded = solve_grounded


def contact_report():
    """how much the lowest point of the planted foot drifts vertically (floor penetration / float) with the smoothed bob"""
    out = []
    for t in np.arange(N * 4) * K / (N * 4):
        T, b = solve_grounded(t)
        low = max(max(W.ap(T[f"foot_{s}"], W.J0[f"heel_{s}"])[1], W.ap(T[f"foot_{s}"], W.J0[f"toe_{s}"])[1]) for s in "LR")
        out.append(low - (W.FLOOR - 2))
    return {"foot_floor_err_px_min": round(float(min(out)), 2), "foot_floor_err_px_max": round(float(max(out)), 2)}


if __name__ == "__main__":
    OUT = W.OUT; (OUT / "frames").mkdir(parents=True, exist_ok=True)
    L0 = W.build_layers(); items = GW.load_gear(); L = GW.body_with_hides(L0, items)
    TAG = GW.TAG
    phases = [None] + [i * K / N for i in range(N)]
    data = {"character": "aero", "view": "profileL", "space": "GW1", "facing": "screen-left", "rig": "rig/rig_aero.json",
            "bind": GW.BIND_REL, "frames_per_cycle": N, "fps_suggested": 2 * N // 2,
            "keys": {"thigh": W.THIGH, "knee_flex": W.KNEE, "foot_pitch": W.FOOT, "lean": W.LEAN},
            "interpolation": "periodic Catmull-Rom through the v2 keys; key k = phase k (frame index 1 + k*N/8)",
            "bob": "computed on the continuous cycle, low-passed to 3 harmonics", "contact": contact_report(),
            "note": "matrices map bind (GW1) points to frame points: p' = M[:, :2] p + M[:, 2]. Frame 0 = bind (identity).",
            "frames": []}
    print(data["contact"], flush=True)
    tags = (("bare", True, False, L0), (TAG, True, True, L), (f"{TAG}_gearonly", False, True, L))
    for i, f in enumerate(phases):
        for tag, sb, sg, LL in tags:
            cv, meta = GW.render(f, LL, items, sb, sg)
            Image.fromarray((np.clip(cv, 0, 1) * 255).astype(np.uint8), "RGBA").save(OUT / "frames" / f"aero_walk3_{tag}_f{i:02d}.png")
        _, jm = W.render(f, L0, dressed=False)
        data["frames"].append({"index": i, "phase": f, **meta, "joints": jm["joints"], "sockets": jm["sockets"],
                               "angles_deg": jm["angles_deg"]})
        print("frame", i, flush=True)
    (OUT / f"aero_walk3_{TAG}_frames.json").write_text(json.dumps(data, indent=1))
