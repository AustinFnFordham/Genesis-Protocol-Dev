"""Review sheets for the independent-gear test: IG1 source (mannequin, pieces, cuts, no-person control), IG per piece
(all five characters), IG0 summary + comparison with the cross-fit test, WK4 Aero walk in the independent set.
WebP / PNG only. Verdicts are visual judgement (pd_indep_verdicts.json); numbers are diagnostics."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_rig as RG

R = Path("E:/StarWars/visual-forge/paperdoll"); I = R / "indep"; FO = I / "fit"; GM = I / "gear" / "mannequin"
OUTD = I / "review"; OUTD.mkdir(exist_ok=True)
INK = (24, 24, 24); BGC = (236, 234, 228); PAPER = (246, 244, 239, 255)
CHARS = ["aero", "varon", "rassira", "togruta", "rhowarr"]; PIECES = ["jacket", "chestplate", "gloves", "helmet"]
VIEWS = ("front", "profileL", "rear"); CROP = (262, 250, 762, 1000); S = 0.5
REP = json.load(open(FO / "indep_fit_report.json"))
V = json.load(open(Path(__file__).parent / "pd_indep_verdicts.json"))
COL = {"fits": (40, 130, 60), "fits with caveats": (190, 120, 0), "breaks": (190, 30, 30), "incompatible": (120, 40, 150)}
NAMES = {"aero": "Aero", "varon": "Varon", "rassira": "Rassira", "togruta": "Togruta", "rhowarr": "Rhowarr"}


def tile(p, bg=PAPER, crop=CROP, s=S):
    im = Image.open(p).convert("RGBA").crop(crop); b = Image.new("RGBA", im.size, bg); b.alpha_composite(im)
    return b.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).convert("RGB")


def checker(size, c=12):
    w, h = size; a = np.indices((h, w)).sum(0) // c % 2
    return Image.fromarray(np.where(a[..., None] == 0, 250, 224).astype(np.uint8).repeat(3, 2)).convert("RGBA")


def tag(p, ch):
    sz = REP["pieces"][p]["targets"][ch]["chosen_size"]; return "" if sz == "fitted" else f"_{sz}"


def source_sheet():
    W = 1600; out = Image.new("RGB", (W, 2180), BGC); d = ImageDraw.Draw(out)
    d.text((20, 12), "IG1  Independent gear: made on a neutral mannequin, not on any of the five characters (Qwen-Image 2.1 Turbo, seeds 87000 / 87001).", fill=INK)
    for i, l in enumerate([
        "Mannequin = the approved Aero base turnaround turned into a featureless grey artist's mannequin (same pose/outline: overlap with Aero's silhouette 0.98 in every view),",
        "so the rig and GW1 registration carry over. No identity: no face, hair, skin, markings or underwear. Each piece was drawn on the mannequin alone, then cut by code",
        "(mannequin-with-piece minus bare mannequin). Mannequin grey caught under the helmet brim and inside the collar is removed by colour. Nothing is baked in from a character."]):
        d.text((20, 30 + i * 16), l, fill=INK)
    y = 90
    d.text((20, y), "bare mannequin", fill=INK); out.paste(Image.open(I / "pd_indep_mannequin_s87000_00.png").convert("RGB").resize((768, 480)), (20, y + 16))
    d.text((808, y), "control: 'the jacket alone, no person' (text only)", fill=INK)
    out.paste(Image.open(I / "pd_indep_noperson_jacket_s87001_00.png").convert("RGB").resize((768, 480)), (808, y + 16))
    d.text((808, y + 500), "This time the model complied (a ghost-mannequin product shot), but the views have no body, pose or scale reference,", fill=INK)
    d.text((808, y + 516), "so they cannot be registered to the rig. On-mannequin is the workable method; the control is recorded, not used.", fill=INK)
    y += 540
    for k, p in enumerate(PIECES):
        yy = y + k * 380
        d.text((20, yy), f"{p} on the mannequin", fill=INK)
        out.paste(Image.open(I / f"pd_indep_on_mannequin_{p}_s87001_00.png").convert("RGB").resize((576, 360)), (20, yy + 16))
        lay = Image.open(GM / f"{p}_panel.png"); b = checker(lay.size); b.alpha_composite(lay)
        d.text((616, yy), f"{p}: cut layer (all three views)", fill=INK); out.paste(b.convert("RGB").resize((576, 360)), (616, yy + 16))
        cls = REP["pieces"][p]["class"]
        d.text((1212, yy + 30), f"class: {cls}", fill=INK)
        d.text((1212, yy + 48), "fit mode: " + ("rigid at real size, sizes S/M/L/XL" if cls == "rigid" else "fitted (tailored to each body)"), fill=INK)
        d.text((1212, yy + 66), V["source_notes"].get(p, "")[:60], fill=INK)
        if len(V["source_notes"].get(p, "")) > 60: d.text((1212, yy + 82), V["source_notes"][p][60:120], fill=INK)
    out.save(OUTD / "IG1_source_mannequin_and_cuts.webp", "WEBP", quality=90)


def piece_sheet(p):
    tw, th = int((CROP[2] - CROP[0]) * S), int((CROP[3] - CROP[1]) * S)
    W = 20 + 7 * (tw + 6) + 20; Hh = 110 + len(CHARS) * (th + 100) + 40
    out = Image.new("RGB", (W, Hh), BGC); d = ImageDraw.Draw(out)
    cls = REP["pieces"][p]["class"]
    d.text((20, 12), f"IG  {p} (independent, from the mannequin) fitted by code onto all five characters. Class {cls}: " + ("rigid at real size; size variant chosen from measured width (S 0.82 / M 1.00 / L 1.15 / XL 1.45)." if cls == "rigid" else "fitted (tailored along/across every bone)."), fill=INK)
    d.text((20, 30), "Marks: red POKE = body showing past the piece edge; cyan FLOAT = piece over empty space; magenta HOLE = body exposed inside the piece. Stretch: red > +12 %, blue < -12 %.", fill=INK)
    d.text((20, 48), "Togruta montrals/lekku are drawn over everything; Rassira's sensory band stays on top. Incompatible = the body part goes through the piece (not forced, not fixed).", fill=INK)
    y = 80
    for ch in CHARS:
        t = REP["pieces"][p]["targets"][ch]; tg = tag(p, ch); v_ = V[p][ch]
        head = f"{NAMES[ch]}" + (f"   size {t['chosen_size']} (measured width x{t['width_ratio_vs_mannequin']:.2f})" if cls == "rigid" else "")
        d.text((20, y), head, fill=INK); d.text((420, y), v_["verdict"].upper(), fill=COL[v_["verdict"]]); d.text((560, y), v_["note"][:200], fill=INK)
        if len(v_["note"]) > 200: d.text((560, y + 14), v_["note"][200:400], fill=INK)
        yy = y + 32
        for k, vw in enumerate(VIEWS):
            out.paste(tile(FO / f"{p}_on_{ch}" / f"solo{tg}_{vw}.png"), (20 + k * (tw + 6), yy))
            out.paste(tile(FO / f"{p}_on_{ch}" / f"diag{tg}_{vw}.png", (246, 246, 246, 255)), (20 + (3 + k) * (tw + 6), yy))
            st = t["views"][vw][t["chosen_size"]]
            d.text((22 + (3 + k) * (tw + 6), yy + th + 3), f"{vw}: poke {st['poke_px']} float {st['float_px']} hole {st['hole_px']}", fill=(60, 60, 60))
        x7 = 20 + 6 * (tw + 6)
        if cls == "rigid":
            d.text((x7 + 2, yy - 14), "all sizes, front", fill=(60, 60, 60))
            for j, sz in enumerate(["S", "M", "L", "XL"]):
                bb = Image.open(FO / f"{p}_on_{ch}" / f"{p}_XL_front_GW1.png").getchannel("A").getbbox()
                cx, cy = (bb[0] + bb[2]) // 2, (bb[1] + bb[3]) // 2; hw = max(bb[2] - bb[0], bb[3] - bb[1]) // 2 + 30
                im = tile(FO / f"{p}_on_{ch}" / f"solo_{sz}_front.png", crop=(cx - hw, cy - int(hw * 1.2), cx + hw, cy + int(hw * 1.2)), s=1.0)
                im = im.resize((tw // 2 - 2, th // 2 - 2)); out.paste(im, (x7 + (j % 2) * (tw // 2), yy + (j // 2) * (th // 2)))
                d.text((x7 + (j % 2) * (tw // 2) + 3, yy + (j // 2) * (th // 2) + 3), sz + (" *" if sz == t["chosen_size"] else ""), fill=(180, 0, 0) if sz == t["chosen_size"] else INK)
        else:
            out.paste(tile(FO / f"{p}_on_{ch}" / "stretch_front.png", (246, 246, 246, 255)), (x7, yy)); d.text((x7 + 2, yy + th + 3), "stretch map (front)", fill=(60, 60, 60))
        y += th + 100
    pth = OUTD / f"IG_{p}.webp"; out.save(pth, "WEBP", quality=90); return pth


def summary():
    th = 150; tw = 101
    W = 1500; out = Image.new("RGB", (W, 120 + len(PIECES) * (th + 70) + 420), BGC); d = ImageDraw.Draw(out)
    d.text((20, 12), "IG0  Independent gear on all five characters: summary (front view, chosen size). Full per-piece sheets: IG_jacket / IG_chestplate / IG_gloves / IG_helmet.", fill=INK)
    d.text((20, 30), "fits / fits with caveats / breaks / incompatible (a species feature goes through the piece). Visual judgement; nothing regenerated per character.", fill=INK)
    x0 = 140; colw = 260
    for j, ch in enumerate(CHARS): d.text((x0 + j * colw + 4, 56), NAMES[ch], fill=INK)
    y = 76
    for p in PIECES:
        d.text((20, y + 60), p, fill=INK)
        for j, ch in enumerate(CHARS):
            tg = tag(p, ch); im = Image.open(FO / f"{p}_on_{ch}" / f"solo{tg}_front.png").convert("RGBA").crop(CROP)
            b = Image.new("RGBA", im.size, PAPER); b.alpha_composite(im); b = b.resize((tw, th), Image.LANCZOS).convert("RGB")
            out.paste(b, (x0 + j * colw, y)); v_ = V[p][ch]
            d.text((x0 + j * colw + tw + 6, y + 4), v_["verdict"], fill=COL[v_["verdict"]])
            sz = REP["pieces"][p]["targets"][ch]["chosen_size"]
            if sz != "fitted": d.text((x0 + j * colw + tw + 6, y + 20), f"size {sz}", fill=INK)
            words = v_["short"].split(); line = ""; ly = y + 38
            for w_ in words:
                if len(line) + len(w_) > 24: d.text((x0 + j * colw + tw + 6, ly), line, fill=(60, 60, 60)); ly += 14; line = ""
                line += w_ + " "
            if line: d.text((x0 + j * colw + tw + 6, ly), line, fill=(60, 60, 60))
        y += th + 70
    cnt = {}
    for p in PIECES:
        for ch in CHARS: cnt[V[p][ch]["verdict"]] = cnt.get(V[p][ch]["verdict"], 0) + 1
    d.text((20, y), "Compared with today's cross-fit test (outfits cut from character concepts, swapped Varon<->Aero, Rassira<->Togruta):", fill=INK); y += 20
    for l in [f"  independent gear, 4 pieces x 5 characters = 20 fits: " + ", ".join(f"{k} {v}" for k, v in cnt.items()), *V["comparison"]]:
        d.text((20, y), l, fill=INK); y += 16
    out.save(OUTD / "IG0_summary.webp", "WEBP", quality=90)


WK = R / "rig" / "walk_aero_indep"; X0, Y0, TW, TH = 330, 296, 400, 704


def wt(kind, i, bg=True, d=WK):
    im = Image.open(d / "frames" / f"aero_walk_{kind}_f{i}.png").crop((X0, Y0, X0 + TW, Y0 + TH))
    if not bg: return im
    b = Image.new("RGBA", im.size, PAPER); b.alpha_composite(im); return b


def walk():
    A = json.load(open(WK / "aero_walk_indepset_frames.json")); s = 0.5; tw, th = int(TW * s), int(TH * s)
    rows = [("Aero in his own starter outfit (reference, WK2)", "starter", R / "rig" / "walk_aero_v2"),
            ("Aero wearing the independent set (jacket, chest plate M, gloves, helmet M)", "indepset", WK), ("independent set only, same skeleton", "indepset_gearonly", WK)]
    W = 40 + 9 * (tw + 8); out = Image.new("RGB", (W, 80 + 3 * (th + 40) + 110), BGC); d = ImageDraw.Draw(out)
    d.text((20, 14), "WK4  Independent gear in motion: Aero's walk v2 wearing the four mannequin pieces, fitted by code (jacket/gloves tailored; chest plate and helmet rigid, size M). Frame 0 = bind.", fill=INK)
    y = 40
    for title, kind, dd in rows:
        d.text((20, y), title, fill=INK); y += 18
        for i in range(9):
            t = wt(kind, i, True, dd).resize((tw, th), Image.LANCZOS)
            if kind.endswith("gearonly"): RG.draw_overlay(t, A["frames"][i]["joints"], s, X0, Y0, 2)
            out.paste(t.convert("RGB"), (20 + i * (tw + 8), y))
        y += th + 22
    for k, n in enumerate(["Walk observations:", *V["walk"]]): d.text((20, y + k * 16), n, fill=INK)
    out.save(WK / "WK4_aero_in_independent_set_walk.webp", "WEBP", quality=92)
    frames = []
    for i in range(1, 9):
        c = Image.new("RGB", (630, 558), BGC); dd = ImageDraw.Draw(c)
        c.paste(wt("starter", i, True, R / "rig" / "walk_aero_v2").resize((300, 528), Image.LANCZOS).convert("RGB"), (10, 24))
        c.paste(wt("indepset", i).resize((300, 528), Image.LANCZOS).convert("RGB"), (320, 24))
        dd.text((14, 6), "own outfit", fill=INK); dd.text((324, 6), "independent set", fill=INK); frames.append(c)
    frames[0].save(WK / "aero_walk_indepset_compare_loop.webp", "WEBP", save_all=True, append_images=frames[1:], duration=125, loop=0, quality=90)
    sh = Image.new("RGBA", (TW * 8, TH), (0, 0, 0, 0))
    for i in range(1, 9): sh.alpha_composite(wt("indepset", i, False), ((i - 1) * TW, 0))
    sh.save(WK / "aero_walk_indepset_8f_sprites.png", optimize=True)


if __name__ == "__main__":
    source_sheet()
    for p in PIECES: print(piece_sheet(p))
    summary(); walk(); print("ok")
