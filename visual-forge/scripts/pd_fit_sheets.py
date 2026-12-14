"""Review sheets for the cross-character fitment test (FT1-FT4 per swap, FT0 parts index, WK3 Aero walk in Varon's set).
WebP / PNG only. Verdicts are the reviewer's visual judgement written in VERDICT; numbers are diagnostics, not scores."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_rig as RG

R = Path("E:/StarWars/visual-forge/paperdoll"); FIT = R / "fit"; G = R / "gear"; OUTD = FIT / "review"; OUTD.mkdir(exist_ok=True)
INK = (24, 24, 24); BGC = (236, 234, 228); PAPER = (246, 244, 239, 255)
PAIRS = [("varon", "aero"), ("aero", "varon"), ("rassira", "togruta"), ("togruta", "rassira")]
VIEWS = ("front", "profileL", "rear")
CROP = (262, 250, 762, 1000); S = 0.5
VERDICT = json.load(open(Path(__file__).parent / "pd_fit_verdicts.json"))
COL = {"fits": (40, 130, 60), "fits with caveats": (190, 120, 0), "breaks": (190, 30, 30)}


def tile(p, bg=PAPER):
    im = Image.open(p).convert("RGBA").crop(CROP); b = Image.new("RGBA", im.size, bg); b.alpha_composite(im)
    return b.resize((int(im.width * S), int(im.height * S)), Image.LANCZOS).convert("RGB")


def base_tile(ch, v):
    seed = json.load(open(R / "registration" / "registration_profile_GW1.json"))["characters"][ch]["seed"]
    return tile(R / "selected" / f"{ch}_s{seed}_{v}_GW1.png")


def text_block(d, x, y, lines, w=None, fill=INK, lh=15):
    for i, l in enumerate(lines): d.text((x, y + i * lh), l, fill=fill)


def pair_sheet(src, tgt):
    key = f"{src}_on_{tgt}"; D = FIT / key
    rep = json.load(open(D / f"fit_report_{key}.json"))
    items = list(rep["items"])
    tw, th = int((CROP[2] - CROP[0]) * S), int((CROP[3] - CROP[1]) * S)
    W = 20 + 7 * (tw + 6) + 20; Hh = 150 + (th + 40) + len(items) * (th + 110) + 60
    out = Image.new("RGB", (W, Hh), BGC); d = ImageDraw.Draw(out)
    d.text((20, 12), f"FT  {tgt} wearing {src}'s cut starter outfit: programmatic fit only (no image generation), standing views front / profileL / rear, GW1 (3.6 px/cm, same floor).", fill=INK)
    text_block(d, 20, 30, [
        "fitted = tailored to the new body: along each bone by bone-length ratio, across by the local half-width ratio; loose cloth keeps its overhang in cm. as-made = rigid piece at real size (scale 1.0), placed and rotated with its bone.",
        "Diagnostics: red POKE = target body showing past the item edge; cyan FLOAT = item over empty space where the source body was; magenta HOLE = target body exposed inside the item's coverage;",
        "yellow UNSEEN = area the source cut never saw (under the Togruta's lekku), left empty. Stretch map (fitted items): red = art stretched > 12 %, blue = compressed > 12 %.",
        "Togruta montrals and lekku are always drawn over clothing; Rassira's sensory band (Equipment Set 1, s82001) stays on her head. Hair is not swapped. Bad fits are flagged, not repaired."])
    y = 100
    d.text((20, y), f"{tgt} base", fill=INK); d.text((20 + 3 * (tw + 6), y), f"{tgt} wearing {src}'s full set", fill=INK)
    d.text((20 + 6 * (tw + 6), y), f"{src} in own outfit (front)", fill=INK)
    for k, v in enumerate(VIEWS):
        out.paste(base_tile(tgt, v), (20 + k * (tw + 6), y + 16)); out.paste(tile(D / f"all_{v}.png"), (20 + (3 + k) * (tw + 6), y + 16))
    st = Image.open(G / src / "stack_check_panel.png").convert("RGB").crop((0, 0, 512, 960)).resize((tw, int(tw * 960 / 512)), Image.LANCZOS)
    out.paste(st.crop((0, 0, tw, th)), (20 + 6 * (tw + 6), y + 16))
    y += th + 40
    for it in items:
        e = rep["items"][it]; v_ = VERDICT.get(key, {}).get(it, {"verdict": "?", "note": ""})
        d.text((20, y), f"{it}   class {e['class']}   mode {e['mode']}", fill=INK)
        d.text((520, y), f"VERDICT: {v_['verdict']}", fill=COL.get(v_["verdict"], INK))
        d.text((720, y), v_["note"][:190], fill=INK)
        if len(v_["note"]) > 190: d.text((720, y + 14), v_["note"][190:380], fill=INK)
        yy = y + 32
        for k, v in enumerate(VIEWS):
            out.paste(tile(D / f"solo_{it}_{v}.png"), (20 + k * (tw + 6), yy))
            out.paste(tile(D / f"diag_{it}_{v}.png", (246, 246, 246, 255)), (20 + (3 + k) * (tw + 6), yy))
            s = e["views"][v]
            lab = f"{v}: poke {s['poke_px']}  float {s['float_px']}  hole {s['hole_px']}" + (f"  unseen {s['unseen_px']}" if s["unseen_px"] else "")
            d.text((22 + (3 + k) * (tw + 6), yy + th + 3), lab, fill=(60, 60, 60))
            extra = []
            if "across_p5_p95" in s and s["across_p5_p95"]: extra.append(f"across x{s['across_p5_p95'][0]:.2f}-{s['across_p5_p95'][1]:.2f} (p5-p95)")
            if s.get("source_fragments_dropped_px"): extra.append(f"stray cut px dropped {s['source_fragments_dropped_px']}")
            if extra: d.text((22 + (3 + k) * (tw + 6), yy + th + 17), "  ".join(extra), fill=(60, 60, 60))
        sp = D / f"stretch_{it}_front.png"
        if sp.exists():
            out.paste(tile(sp, (246, 246, 246, 255)), (20 + 6 * (tw + 6), yy)); d.text((22 + 6 * (tw + 6), yy + th + 3), "stretch map (front)", fill=(60, 60, 60))
        else:
            d.text((26 + 6 * (tw + 6), yy + 10), "as-made piece:", fill=(60, 60, 60)); d.text((26 + 6 * (tw + 6), yy + 26), "real size, no stretching", fill=(60, 60, 60))
        y += th + 110
    p = OUTD / f"FT_{key}.webp"; out.save(p, "WEBP", quality=90); return p


def index_sheet():
    rows = []
    for s, t in PAIRS:
        key = f"{s}_on_{t}"; rep = json.load(open(FIT / key / f"fit_report_{key}.json"))
        for it, e in rep["items"].items():
            v_ = VERDICT.get(key, {}).get(it, {"verdict": "?", "short": ""}); rows.append((t, s, it, e["class"], e["mode"], v_["verdict"], v_.get("short", "")))
    th = 112; W = 1700; Hh = 90 + len(rows) * (th + 6) + 40
    out = Image.new("RGB", (W, Hh), BGC); d = ImageDraw.Draw(out)
    d.text((20, 12), "FT0  Parts index: every swapped piece on its own, front view on the new wearer (full sheets FT_*: all three views + diagnostics).", fill=INK)
    d.text((20, 30), "Verdicts are visual judgement on the standing views (and Aero's walk for Varon's set). fits / fits with caveats / breaks. Nothing was regenerated or repaired.", fill=INK)
    y = 60
    for (t, s, it, cls, mode, ver, short) in rows:
        im = Image.open(FIT / f"{s}_on_{t}" / f"solo_{it}_front.png").convert("RGBA").crop(CROP)
        b = Image.new("RGBA", im.size, PAPER); b.alpha_composite(im); b = b.resize((int(im.width * th / im.height), th), Image.LANCZOS).convert("RGB")
        out.paste(b, (20, y))
        d.text((110, y + 8), f"{s}'s {it}  ->  on {t}", fill=INK); d.text((110, y + 26), f"{cls}, {mode}", fill=(70, 70, 70))
        d.text((420, y + 8), ver, fill=COL.get(ver, INK)); d.text((420, y + 26), short[:150], fill=INK)
        if len(short) > 150: d.text((420, y + 42), short[150:300], fill=INK)
        y += th + 6
    p = OUTD / "FT0_parts_index.webp"; out.save(p, "WEBP", quality=90); return p


WK = R / "rig" / "walk_aero_fit"; X0, Y0, TW, TH = 330, 296, 400, 704


def wtile(kind, i, bg=True):
    im = Image.open(WK / "frames" / f"aero_walk_{kind}_f{i}.png").crop((X0, Y0, X0 + TW, Y0 + TH))
    if not bg: return im
    b = Image.new("RGBA", im.size, PAPER); b.alpha_composite(im); return b


def walk():
    A = json.load(open(WK / "aero_walk_varonset_frames.json")); s = 0.5; tw, th = int(TW * s), int(TH * s)
    rows = [("Aero in his own starter outfit (reference, WK2)", None), ("Aero wearing Varon's fitted set (bodysuit, boots, chest plate, belt)", "varonset"), ("Varon's set only, same skeleton", "varonset_gearonly")]
    W = 40 + 9 * (tw + 8); Hh = 80 + 3 * (th + 40) + 130
    out = Image.new("RGB", (W, Hh), BGC); d = ImageDraw.Draw(out)
    d.text((20, 14), "WK3  Fitment in motion: Aero's walk v2 wearing Varon's cut starter set, fitted by pd_fit (bodysuit/boots tailored; chest plate and belt as-made, rigid). Frame 0 = bind.", fill=INK)
    d.text((20, 32), "Same per-frame bone matrices as WK2; no generation. Rigid pieces keep their real size, so the chest plate stands proud of Aero's chest.", fill=INK)
    y = 60
    for title, kind in rows:
        d.text((20, y), title, fill=INK); y += 18
        for i in range(9):
            if kind is None:
                im = Image.open(R / "rig" / "walk_aero_v2" / "frames" / f"aero_walk_starter_f{i}.png").crop((X0, Y0, X0 + TW, Y0 + TH))
                t = Image.new("RGBA", im.size, PAPER); t.alpha_composite(im)
            else: t = wtile(kind, i)
            t = t.resize((tw, th), Image.LANCZOS)
            if kind and kind.endswith("gearonly"): RG.draw_overlay(t, A["frames"][i]["joints"], s, X0, Y0, 2)
            out.paste(t.convert("RGB"), (20 + i * (tw + 8), y))
        y += th + 22
    notes = ["Walk observations:", *VERDICT["walk"]]
    for k, n in enumerate(notes): d.text((20, y + k * 16), n, fill=INK)
    out.save(WK / "WK3_aero_in_varon_set_walk.webp", "WEBP", quality=92)
    frames = []
    for i in range(1, 9):
        c = Image.new("RGB", (2 * 300 + 30, 528 + 30), BGC); dd = ImageDraw.Draw(c)
        a = Image.open(R / "rig" / "walk_aero_v2" / "frames" / f"aero_walk_starter_f{i}.png").crop((X0, Y0, X0 + TW, Y0 + TH))
        ta = Image.new("RGBA", a.size, PAPER); ta.alpha_composite(a)
        c.paste(ta.resize((300, 528), Image.LANCZOS).convert("RGB"), (10, 24)); c.paste(wtile("varonset", i).resize((300, 528), Image.LANCZOS).convert("RGB"), (320, 24))
        dd.text((14, 6), "own outfit", fill=INK); dd.text((324, 6), "Varon's set, fitted", fill=INK); frames.append(c)
    frames[0].save(WK / "aero_walk_varonset_compare_loop.webp", "WEBP", save_all=True, append_images=frames[1:], duration=125, loop=0, quality=90)
    sh = Image.new("RGBA", (TW * 8, TH), (0, 0, 0, 0))
    for i in range(1, 9): sh.alpha_composite(wtile("varonset", i, False), ((i - 1) * TW, 0))
    sh.save(WK / "aero_walk_varonset_8f_sprites.png", optimize=True)


if __name__ == "__main__":
    for s, t in PAIRS: print(pair_sheet(s, t))
    print(index_sheet()); walk(); print("ok")
