"""Registration profile v1 + selected provisional bases (owner review 2026-12-13).

Transforms recorded (all deterministic, sources untouched):
  physical cm  --(3.6 px/cm, floor y=984, x centre 512)-->  shared world frame 1024x1024 ("GW1")
  shared world --(per-character similarity from fitting-points.json head/floor)-->  legacy logical frame 480x900, floor 864 ("LF0")
One scale per turnaround (taken from the FRONT view) is applied to all three views, so views stay mutually consistent.
Togruta: scale from cranial (skeletal) height, estimated from leg proportion, NOT from montral tips.
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_normalize as N
import pd_poses as P

R = Path("E:/StarWars/visual-forge/paperdoll")
OUT = R / "selected"; OUT.mkdir(exist_ok=True)
SEL = {"aero": 77003, "varon": 77002, "rassira": 77002, "togruta": 77001, "rhowarr": 77001}
HEIGHT = {  # provisional heights (cm) and their sources; NOT canonical until verified against authoritative records
    "aero": (178, "inferred: fitting-notes say Varon (6 ft) is 'a few inches taller than Aero'"),
    "varon": (183, "fitting-notes: 'Varon's character record gives six feet'"),
    "rassira": (160, "R0_RASSIRA_RECOVERY brief: 5'3\" / 160 cm"),
    "togruta": (168, "provisional cranial height; species record: 'Togruta typically stand between 5 and 6 feet'"),
    "rhowarr": (205, "provisional estimate from the owner's original art; no record found"),
}
# Manual measurement (Claude, gridded crop of pd_bases_togruta_s77001 front panel): montral tips y~17, skull crown
# under the montral base y~72, chin y~163 (head/body 0.108). Automatic crotch-based estimation was unreliable.
TOGRUTA_SKULL_TOP_Y = 72
LEGACY = json.load(open("E:/StarWars/ui/01a256a8-d39c-78a0-ba1b-a86cebe22e6e/genesis-art-review/fitting-bases/fitting-points.json"))

def panel_measure(al):
    ys, xs = np.where(al > 128)
    top, bot = ys.min(), ys.max()
    # crotch: highest row (below mid-body) where the centre column between the legs is background
    cx = int(np.median(xs[ys > bot - 15]))
    col = al[:, cx - 2:cx + 3].max(1) <= 128
    y0 = int(top + (bot - top) * 0.35)
    crotch = None; y = y0
    while y < bot:
        if col[y]:
            y1 = y
            while y1 < bot and col[y1]:
                y1 += 1
            if y1 - y >= 15:
                crotch = y; break
            y = y1
        y += 1
    return top, bot, crotch, cx

meas = {}
for ch, s in SEL.items():
    src = R / "bases" / f"pd_bases_{ch}_s{s}_00.png"
    im = np.asarray(Image.open(src).convert("RGB"))
    panels = [im[:, i * 512:(i + 1) * 512] for i in range(3)]
    als = [N.matte(p) for p in panels]
    top, bot, crotch, _ = panel_measure(als[0])
    meas[ch] = dict(top=int(top), bot=int(bot), crotch=int(crotch) if crotch else None)
# leg fraction (floor->crotch / total) from the hairless human-headed characters, used for the Togruta cranial height
lf = [ (m["bot"] - m["crotch"]) / (m["bot"] - m["top"]) for c, m in meas.items() if c in ("aero", "varon", "rassira") and m["crotch"]]
leg_frac = float(np.mean(lf))
profile = {"profile": "GW1", "version": 1, "canvas": [1024, 1024], "floorY": 984, "pxPerCm": 3.6, "originX": 512,
           "legacy": {"profile": "LF0", "canvas": [480, 900], "floorY": 864, "originX": 240,
                      "note": "existing per-character scaled fitting frame; mapped per character below, not replaced"},
           "togrutaSkullTopPanelY": "72 (manual measurement)", "characters": {}}
for ch, s in SEL.items():
    H, src_note = HEIGHT[ch]
    m = meas[ch]
    src = R / "bases" / f"pd_bases_{ch}_s{s}_00.png"
    im = np.asarray(Image.open(src).convert("RGB"))
    if ch == "togruta":
        cranial_px = m["bot"] - TOGRUTA_SKULL_TOP_Y  # manual measurement, see below
        scale = H * 3.6 / cranial_px
        total_cm = (m["bot"] - m["top"]) * scale / 3.6
    else:
        scale = H * 3.6 / (m["bot"] - m["top"]); total_cm = H
    entry = {"seed": s, "source": str(src), "heightCm": H, "heightSource": src_note, "status": "provisional",
             "turnaroundScale": round(scale, 5), "views": {}}
    if ch == "togruta":
        entry["cranialHeightCm"] = H; entry["totalHeightInclMontralsCm"] = round(total_cm, 1)
    for i, vw in enumerate(("front", "profileL", "rear")):
        panel = im[:, i * 512:(i + 1) * 512]; al = N.matte(panel)
        ys, xs = np.where(al > 128); bot = ys.max()
        foot = xs[ys > bot - 12]; cx = (foot.min() + foot.max()) / 2 if vw != "profileL" else float(np.median(xs[ys > bot - 40]))
        rgba = Image.fromarray(np.dstack([panel, al]), "RGBA").resize((round(512 * scale), round(960 * scale)), Image.LANCZOS)
        ox, oy = round(512 - cx * scale), round(984 - bot * scale)
        canvas = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); canvas.paste(rgba, (ox, oy), rgba)
        canvas.save(OUT / f"{ch}_s{s}_{vw}_GW1.png")
        entry["views"][vw] = {"panelToGW1": {"scale": round(scale, 5), "dx": ox, "dy": oy}, "panelX0": i * 512}
        # legacy LF0 export (only characters that have a legacy fitting frame)
        if ch in LEGACY["characters"]:
            lg = LEGACY["characters"][ch]
            head_y = lg["ys"][0]
            # legacy frame maps character height onto (864 - head landmark) ... head landmark is head centre, so use the
            # top-of-head estimate = head_y - (shoulder_y - head_y) * 0.55 as in the legacy art; recorded as approximate
            top_y = head_y - (lg["ys"][1] - head_y) * 0.55
            k = (864 - top_y) / (H * 3.6) if ch != "togruta" else (864 - top_y) / (total_cm * 3.6)
            small = canvas.resize((round(1024 * k), round(1024 * k)), Image.LANCZOS)
            lf0 = Image.new("RGBA", (480, 900), (0, 0, 0, 0))
            lf0.paste(small, (round(240 - 512 * k), round(864 - 984 * k)), small)
            lf0.save(OUT / f"{ch}_s{s}_{vw}_LF0.png")
            entry["views"][vw]["GW1toLF0"] = {"scale": round(k, 5), "dx": round(240 - 512 * k, 2), "dy": round(864 - 984 * k, 2),
                                              "approx": "legacy head-top estimated from legacy head/shoulder landmarks"}
    profile["characters"][ch] = entry
(R / "registration").mkdir(exist_ok=True)
(R / "registration" / "registration_profile_GW1.json").write_text(json.dumps(profile, indent=1), encoding="utf-8")
print(json.dumps({c: (e["turnaroundScale"], e.get("totalHeightInclMontralsCm")) for c, e in profile["characters"].items()}), leg_frac)
