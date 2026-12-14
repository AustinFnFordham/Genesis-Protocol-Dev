"""Starter outfit concept review sheets (WebP) + studio outfit assets."""
import json, glob, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
VF = Path("E:/StarWars/visual-forge"); R = VF / "paperdoll"; O = R / "outfits"; SH = R / "sheets"
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
F = lambda n: ImageFont.truetype("C:/Windows/Fonts/arial.ttf", n); FB = lambda n: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", n)
PRIMARY = {"aero": 84001, "varon": 84001, "rassira": 84001, "togruta": 84001, "rhowarr": 84002}
ALT = {c: (84002 if s == 84001 else 84001) for c, s in PRIMARY.items()}
SEL = {c: REG["characters"][c]["seed"] for c in PRIMARY}
IDREF = {"aero": [VF / "refs/aero/starter/starter-turnaround.webp"],
         "varon": [O / "refs/varon_vis08_composite.png"],
         "rassira": [VF / "vf04a/r2-qwen/design/vfr2_design_D1_huntress_b2_s74003_00.png", VF / "refs/rassira/originals/inventory-wardrobe__rassira-dress-hunter.webp"],
         "togruta": [],
         "rhowarr": [Path(p) for p in sorted(glob.glob("E:/StarWars/Main_POC_REFS/Rhowarr/*Dragonforge Armor.png")) + sorted(glob.glob("E:/StarWars/Main_POC_REFS/Rhowarr/*Crimson Reptilian Warrior.png"))]}
NOTES = {
    "aero": ["Charcoal/dark-grey layered Jedi field outfit, independent trousers, tall boots, utility belt, saber carried at left hip, approved silver hair.",
             "Watch: saber hilt reads long (sheath-like) in s84001; s84002 drifts Aero's skin darker (identity risk)."],
    "varon": ["Republic combat weave (underarmour) + modular gunmetal chest/shoulder plates (overarmour), utility belt, approved blue-black hair.",
              "s84002 adds a back plate. Weave and plates read as separable layers (good for later extraction)."],
    "rassira": ["Occult Huntress: hunter-green/obsidian bodysuit, burgundy-lined half cape, leather harness/bracers, tall heeled boots, band + long dark hair.",
                "Markings on arms/face kept; left-thigh marking is covered by trousers in this outfit."],
    "togruta": ["Performer: teal silk bodice with gold filigree, sheer teal/ivory split skirt over leggings, sheer sleeves with gold cuffs, ankle boots.",
                "Montrals/lekku uncovered and in front; no hair; facial markings kept. Name/class remain owner-controlled."],
    "rhowarr": ["Dragonforge: crimson/black segmented armour, molten-orange seams, layered pauldrons, power gauntlets, armoured belt, claw-exposed armoured feet.",
                "s84001 rejected as primary: it put a helmet over his head. Armour hides leg lettering (BATLE/BATTLE untouched). Rowan's approval required."],
}


def header(w, title, lines):
    im = Image.new("RGB", (w, 64 + 26 * len(lines)), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((16, 12), title, fill=(10, 10, 10), font=FB(32)); y = 56
    for l in lines: d.text((16, y), l, fill=(45, 45, 45), font=F(20)); y += 26
    return im


def lab(im, t, w=None, h=None):
    if w: im = im.copy(); im.thumbnail((w, h), Image.LANCZOS)
    c = Image.new("RGB", (w or im.width, (h or im.height) + 30), (255, 255, 255)); c.paste(im, ((c.width - im.width) // 2, 30))
    ImageDraw.Draw(c).text((6, 4), t, fill=(20, 20, 20), font=FB(20)); return c


def stack(parts, w=2000):
    S = Image.new("RGB", (w, sum(p.height for p in parts)), (255, 255, 255)); y = 0
    for p in parts: S.paste(p, (0, y)); y += p.height
    return S


def save(im, name):
    p = SH / name; im.save(p, "WEBP", quality=90, method=5); print(p.name, im.size); return p


def per_char(ch):
    base = Image.open(R / "bases" / f"pd_bases_{ch}_s{SEL[ch]}_00.png").convert("RGB")
    pri = Image.open(O / f"pd_outfits_{ch}_s{PRIMARY[ch]}_00.png").convert("RGB")
    alt = Image.open(O / f"pd_outfits_{ch}_s{ALT[ch]}_00.png").convert("RGB")
    parts = [header(2000, f"OF {ch}: starter outfit concept (for approval, nothing extracted yet)", NOTES[ch])]
    parts.append(lab(pri, f"PRIMARY concept s{PRIMARY[ch]}  (front | left profile | rear)", 2000, 1250))
    row = Image.new("RGB", (2000, 680), (255, 255, 255))
    row.paste(lab(base, f"selected anatomy s{SEL[ch]}", 980, 620), (0, 0))
    row.paste(lab(alt, f"alternative s{ALT[ch]}", 1000, 620), (1000, 0))
    parts.append(row)
    refs = IDREF[ch]
    if refs:
        tiles = [lab(Image.open(r).convert("RGB"), "identity/outfit ref" if i == 0 else "ref", 640, 560) for i, r in enumerate(refs[:3])]
        r2 = Image.new("RGB", (2000, max(t.height for t in tiles)), (255, 255, 255)); x = 0
        for t in tiles: r2.paste(t, (x, 0)); x += t.width + 10
        parts.append(r2)
    else:
        parts.append(header(2000, "", ["No prior outfit reference exists for the Togruta entertainer: concept is from the text brief only."]))
    return save(stack(parts), f"OF_{ch}_starter_concept.webp")


def lineup():
    """primary concepts at registered true height (GW1 scale), front + profile"""
    rows = []
    for vi, v in enumerate(("front", "profileL")):
        W = 5 * 470; c = Image.new("RGB", (W, 760), (236, 234, 230)); d = ImageDraw.Draw(c)
        for i, ch in enumerate(PRIMARY):
            pri = Image.open(O / f"pd_outfits_{ch}_s{PRIMARY[ch]}_00.png").convert("RGB").resize((1536, 960))
            t = REG["characters"][ch]["views"][v]["panelToGW1"]; s = t["scale"]
            import numpy as np, cv2, pd_normalize as N
            pc = np.asarray(pri.crop((vi * 512, 0, vi * 512 + 512, 960)))
            al = (N.matte(pc) > 128).astype(np.uint8)
            n, labm, st, _ = cv2.connectedComponentsWithStats(al, 8)
            if n > 1: al = (labm == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
            rgba = Image.fromarray(np.dstack([pc, al * 255]), "RGBA")
            panel = rgba.resize((round(512 * s), round(960 * s)), Image.LANCZOS)
            g = Image.new("RGB", (1024, 1024), (236, 234, 230)); g.paste(panel, (t["dx"], t["dy"]), panel)
            c.paste(g.crop((512 - 235, 240, 512 + 235, 1000)), (i * 470, 0))
            d.text((i * 470 + 8, 8), f"{ch} {REG['characters'][ch]['heightCm']} cm", fill=(30, 30, 30), font=FB(20))
        for cm in (100, 150, 200):
            y = 984 - cm * 3.6 - 240; d.line((0, y, W, y), fill=(190, 185, 175)); d.text((4, y - 18), f"{cm} cm", fill=(120, 120, 120), font=F(16))
        rows.append(c.resize((2000, round(760 * 2000 / W))))
    parts = [header(2000, "OF0  Starter outfit concepts: lineup at registered height (GW1, 3.6 px/cm)", [
        "Primary picks: Aero s84001 · Varon s84001 · Rassira s84001 · Togruta s84001 · Rhowarr s84002 (alternatives on each OF sheet).",
        "Method: Qwen-Image 2.1 Turbo edit of each selected P00 base with the character's own approved outfit reference. Concepts only:",
        "per the review process, equipment masters/extraction start only after owner approval of each look.",
        "Registration reuses each base's transform; a concept whose figure drifted in size would show here (none obvious)."])] + rows
    return save(stack(parts), "OF0_starter_lineup.webp")


def studio_assets():
    A = VF / "review/paperdoll-studio/assets/outfits"; A.mkdir(parents=True, exist_ok=True); js = {}
    for ch in PRIMARY:
        js[ch] = []
        for s, l in ((PRIMARY[ch], "primary"), (ALT[ch], "alternative")):
            dst = A / f"{ch}_s{s}.webp"; Image.open(O / f"pd_outfits_{ch}_s{s}_00.png").convert("RGB").save(dst, "WEBP", quality=92)
            js[ch].append({"label": f"Starter concept {l} s{s}", "src": f"assets/outfits/{dst.name}"})
    (VF / "review/paperdoll-studio/outfits.js").write_text("window.OUTFITS = " + json.dumps(js, indent=1) + ";\n")


if __name__ == "__main__":
    lineup()
    for ch in PRIMARY: per_char(ch)
    studio_assets()
