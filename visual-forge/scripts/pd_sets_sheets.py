"""Review sheets for the round-2 gear sets: GS0 overview per batch (every set on all five characters, front view) and
GS_{sid} per set (5 characters x front/side/back + whole-set problem map + pieces as made on the mannequin).
Marks: red poke (body past the piece edge), cyan float (piece over empty space), magenta hole (body showing inside).
Env SHEET_SETS=sid,... ; SHEET_TAG=batch name."""
import json, os, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_sets_gen as SG
import pd_sets_fit as SF

R = Path("E:/StarWars/visual-forge/paperdoll"); FIT = R / "sets" / "fit"; OUTD = R / "sets" / "review"; OUTD.mkdir(parents=True, exist_ok=True)
INK = (24, 24, 24); BGC = (236, 234, 228); PAPER = (246, 244, 239, 255)
CH = SF.CHARS; V = SF.VIEWS; CROP = (252, 110, 772, 1000)
NAMES = {"aero": "Aero", "varon": "Varon", "rassira": "Rassira", "togruta": "Togruta", "rhowarr": "Rhowarr"}


def tile(p, s, bg=PAPER):
    im = Image.open(p).convert("RGBA").crop(CROP); b = Image.new("RGBA", im.size, bg); b.alpha_composite(im)
    return b.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).convert("RGB")


def notes(rep, ch):
    out = []
    for p, e in rep["targets"][ch]["pieces"].items():
        if e["variant"]: out.append(f"{p}: {e['variant']} variant")
        elif e["size"] not in ("fitted",): out.append(f"{p}: size {e['size']}")
    return ", ".join(out)


def set_sheet(sid):
    S = SG.SETS[sid]; rep = json.load(open(FIT / sid / "fit_report.json"))
    s = 0.36; tw, th = round(520 * s), round(890 * s)
    W = 20 + 4 * (tw + 6) + 360; H = 70 + 5 * (th + 30) + 10
    out = Image.new("RGB", (W, H), BGC); d = ImageDraw.Draw(out)
    d.text((20, 10), f"GS  {sid}: {S['title']} ({'female' if S.get('sex') == 'f' else 'male'}-made). Every piece drawn once on the neutral mannequin, then fitted by code to all five.", fill=INK)
    d.text((20, 26), "Columns: front, side, back, whole-set problem map (red poke / cyan float / magenta hole). Togruta: montral-cut head piece; Rhowarr: crest-slot head piece + claw gloves.", fill=INK)
    y = 50
    for ch in CH:
        d.text((20, y), NAMES[ch] + "   " + notes(rep, ch), fill=INK); y += 14
        for j, v in enumerate(V): out.paste(tile(FIT / sid / ch / f"set_{v}.png", s), (20 + j * (tw + 6), y))
        out.paste(tile(FIT / sid / ch / "diag_set_front.png", s, (246, 246, 246, 255)), (20 + 3 * (tw + 6), y))
        y += th + 16
    # pieces as made (key-mannequin generations), right column
    x = 20 + 4 * (tw + 6) + 10; yy = 50
    for p in SG.KIND:
        if p not in S: continue
        g = SF.gen_png(sid, p, SG.SEED0 + list(SG.SETS).index(sid) + 1)
        im = Image.open(g).convert("RGB").resize((330, 206)); out.paste(im, (x, yy)); d.text((x, yy + 208), f"{p}: {S[p][:52]}", fill=INK)
        yy += 232
        if yy > H - 240: break
    p_ = OUTD / f"GS_{sid}.webp"; out.save(p_, "WEBP", quality=88); return p_


def overview(sids, tag):
    s = 0.2; tw, th = round(520 * s), round(890 * s)
    W = 200 + 5 * (tw + 6); H = 60 + len(sids) * (th + 8) + 20
    out = Image.new("RGB", (W, H), BGC); d = ImageDraw.Draw(out)
    d.text((20, 10), f"GS0  Gear sets {tag}: each set worn whole by all five characters (front). Mannequin-made, cut by chroma key, fitted by code; nothing baked on.", fill=INK)
    for j, ch in enumerate(CH): d.text((200 + j * (tw + 6), 36), NAMES[ch], fill=INK)
    y = 52
    for sid in sids:
        S = SG.SETS[sid]; d.text((20, y + th // 2 - 14), S["title"], fill=INK); d.text((20, y + th // 2), sid + ("  (F)" if S.get("sex") == "f" else "  (M)"), fill=(90, 90, 90))
        for j, ch in enumerate(CH): out.paste(tile(FIT / sid / ch / "set_front.png", s), (200 + j * (tw + 6), y))
        y += th + 8
    p_ = OUTD / f"GS0_overview_{tag}.webp"; out.save(p_, "WEBP", quality=88); return p_


if __name__ == "__main__":
    sids = os.environ.get("SHEET_SETS", "").split(",") if os.environ.get("SHEET_SETS") else [s for s in SG.SETS if (FIT / s / "fit_report.json").exists()]
    for sid in sids: print(set_sheet(sid))
    print(overview(sids, os.environ.get("SHEET_TAG", "batch")))
