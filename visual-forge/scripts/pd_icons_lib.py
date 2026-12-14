"""Round 3 (owner, 2026-12-14): an icon for every gear piece + sex/species tags so e.g. dresses never land on male
characters. Covers the round-2 Star Wars sets (setsw, 50), the round-3 gowns (setsg, female-only), the 40 hairstyles,
and merges the weapons / gear manifests from pd_assets.py into one library manifest.

Icons are cut from each piece's own cut layer (front view, piece alone, no mannequin) -> 256 px square, transparent
WebP + PNG. Tags are routing metadata only (who may wear it); no gameplay statistics.
"""
import hashlib, json, os, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
os.environ.setdefault("SETS_V", "sw")
import pd_sets_sw as SW
import pd_hair as HR

R = Path("E:/StarWars/visual-forge/paperdoll")
OUT = R / "assets" / "library"
ROSTER = {  # from PAPERDOLL_SPEC.md character table
    "aero": {"sex": "male", "species": "echani", "head_class": "H-HUMAN"},
    "varon": {"sex": "male", "species": "chiss", "head_class": "H-HUMAN"},
    "rassira": {"sex": "female", "species": "miraluka", "head_class": "H-HUMAN"},
    "togruta": {"sex": "female", "species": "togruta", "head_class": "H-TOGRUTA"},
    "rhowarr": {"sex": "male", "species": "rhowarr", "head_class": "H-REPTILE"},
}
FEMININE = re.compile(r"\b(gown|dress|skirt|bodice|sheer veil|corset|slippers?|heeled|heels|girdle|halter|strapless|"
                      r"neckline|opera gloves|mermaid|sandals)\b", re.I)
SLOT = {"head": "head", "torso": "torso", "armor": "armor", "outer": "outer", "belt": "belt", "gloves": "hands",
        "trousers": "legs", "boots": "feet"}
VAR_SP = {"montral": "togruta", "crest": "rhowarr", "claw": "rhowarr"}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def icon_from(layer_png, size=256, pad=12):
    im = Image.open(layer_png).convert("RGBA")
    import numpy as np, cv2
    a = np.asarray(im).copy(); m = a[..., 3] > 20; ys = np.where(m.any(1))[0]
    if len(ys):   # icon only: drop the generator's thin floor line (horizontal runs <5 px tall) in the lowest band
        y0 = ys.min(); y1 = ys.max(); band = np.zeros_like(m); band[max(y0, y1 - max(8, int(0.06 * (y1 - y0)))):y1 + 1] = True
        thick = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 1), np.uint8)) > 0
        a[..., 3][band & ~thick] = 0; im = Image.fromarray(a, "RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
    if not bb: return None
    c = im.crop(bb); s = (size - 2 * pad) / max(c.size)
    c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.LANCZOS)
    ic = Image.new("RGBA", (size, size), (0, 0, 0, 0)); ic.alpha_composite(c, ((size - c.width) // 2, (size - c.height) // 2))
    return ic


def eligible(sex, strict, sp_only=None, sp_excl=(), head_class=None):
    out = []
    for ch, r in ROSTER.items():
        if strict and sex != "any" and r["sex"] != sex: continue
        if sp_only and r["species"] not in sp_only: continue
        if r["species"] in sp_excl: continue
        if head_class and r["head_class"] not in head_class: continue
        out.append(ch)
    return out


def write_icon(ic, group, iid):
    d = OUT / "icons" / group; d.mkdir(parents=True, exist_ok=True)
    ic.save(d / f"{iid}_icon256.webp", lossless=True); ic.save(d / f"{iid}_icon256.png")
    return {f"{iid}_icon256.webp": sha(d / f"{iid}_icon256.webp"), f"{iid}_icon256.png": sha(d / f"{iid}_icon256.png")}


def set_items(sets, stage, group, gown_round=False):
    items = []
    for sid, S in sets.items():
        set_sex = "female" if S.get("sex") == "f" else "male"
        for piece in SLOT:
            if piece not in S: continue
            desc = S[piece]
            fem = gown_round or (set_sex == "female" and bool(FEMININE.search(desc)))   # a male set is never forced female
            sex = "female" if fem else set_sex
            strict = fem                     # dresses & co: female characters only; other pieces may be worn by anyone
            variants = [(None, R / "sets" / "cut" / sid / f"{piece}_front_GW1.png")]
            for vk, sp in VAR_SP.items():
                pc = {"montral": "head", "crest": "head", "claw": "gloves"}[vk]
                if pc == piece:
                    variants.append((vk, R / "sets" / "cut" / f"{sid}_{sp}" / f"{piece}_front_GW1.png"))
            for vk, lp in variants:
                if not lp.exists(): continue
                iid = f"{sid}__{piece}" + (f"_{vk}" if vk else "")
                ic = icon_from(lp)
                if ic is None: continue
                if vk: sp_only, sp_excl = [VAR_SP[vk]], ()
                elif piece == "head": sp_only, sp_excl = None, ("togruta", "rhowarr")   # they use their variants
                elif piece == "gloves": sp_only, sp_excl = None, ("rhowarr",)
                else: sp_only, sp_excl = None, ()
                el = eligible(sex, strict, sp_only, sp_excl)
                fitted = [ch for ch in el if (R / "sets" / "fit" / sid / ch).exists()]
                items.append({
                    "id": iid, "name": f"{S['title']} -- {piece}" + (f" ({vk} variant)" if vk else ""),
                    "category": "apparel", "set": sid, "set_title": S["title"], "slot": SLOT[piece],
                    "description": desc,
                    "tags": {"sex": [sex], "sex_strict": strict, "species": sp_only or ["any"],
                             "species_exclude": list(sp_excl), "style": "high_fantasy_gown" if gown_round else "star_wars_gear"},
                    "eligible_characters": el, "fitted_layers_for": fitted,
                    "fit_layers": f"sets/fit/{sid}/<character>/{piece}_<view>_GW1.png",
                    "icon": f"icons/{group}/{iid}_icon256.webp", "files": write_icon(ic, group, iid),
                    "source_cut_layer": str(lp.relative_to(R)).replace("\\", "/")})
    return items


def hair_items():
    items = []
    for hid, desc in HR.HAIR.items():
        lp = R / "hair" / "cut" / hid / "hair_front_GW1.png"
        if not lp.exists(): continue
        ic = icon_from(lp)
        for v_ in ("profileL", "rear"):   # hf17: empty front cut (known caveat) -> next view that has pixels
            if ic is None: lp = R / "hair" / "cut" / hid / f"hair_{v_}_GW1.png"; ic = icon_from(lp)
        if ic is None: continue
        sex = "female" if hid.startswith("hf") else "male"
        el = eligible("any", False, head_class=("H-HUMAN",))
        items.append({"id": hid, "name": f"Hairstyle {hid}", "category": "hair", "slot": "hair",
                      "description": desc[1] if isinstance(desc, tuple) else desc,
                      "icon_view": lp.stem.split("_")[1],
                      "tags": {"sex": [sex], "sex_strict": False, "species": ["any"],
                               "species_exclude": ["togruta", "rhowarr"],
                               "note": "styled for this sex, wearable by any H-HUMAN head; Togruta (montrals/lekku are "
                                       "anatomy) and Rhowarr have no hair layer"},
                      "eligible_characters": el,
                      "fitted_layers_for": [c for c in el if (R / "hair" / "fit" / hid / c).exists()],
                      "fit_layers": f"hair/fit/{hid}/<character>/hair_<view>_GW1.png",
                      "icon": f"icons/hair/{hid}_icon256.webp", "files": write_icon(ic, "hair", hid)})
    return items


def contact(items, title, out, cols=10, cell=180):
    rows = (len(items) + cols - 1) // cols
    S = Image.new("RGB", (cols * cell, 56 + rows * (cell + 34)), (236, 233, 226)); d = ImageDraw.Draw(S)
    try: f = ImageFont.truetype("arial.ttf", 11); ft = ImageFont.truetype("arialbd.ttf", 22)
    except OSError: f = ft = ImageFont.load_default()
    d.text((12, 14), title, fill=(25, 25, 25), font=ft)
    for k, it in enumerate(items):
        x, y = (k % cols) * cell, 56 + (k // cols) * (cell + 34)
        ic = Image.open(OUT / it["icon"]).convert("RGBA").resize((cell - 16, cell - 16), Image.LANCZOS)
        t = Image.new("RGBA", ic.size, (250, 249, 245, 255)); t.alpha_composite(ic); S.paste(t.convert("RGB"), (x + 8, y))
        d.text((x + 8, y + cell - 14), it["id"][-28:], fill=(20, 20, 20), font=f)
        tg = it["tags"]; col = (170, 30, 90) if tg["sex_strict"] else (90, 70, 40)
        d.text((x + 8, y + cell), f"{tg['sex'][0]}{'!' if tg['sex_strict'] else ''} sp:{','.join(tg['species'])}"
               f"{' -' + ','.join(tg['species_exclude']) if tg['species_exclude'] else ''}"[:34], fill=col, font=f)
    S.save(out, quality=90)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); (OUT / "review").mkdir(exist_ok=True)
    groups = {}
    groups["apparel_sw_sets"] = set_items(SW.SETS, "setsw", "apparel_sw_sets")
    groups["apparel_gowns"] = set_items(SW.GOWNS, "setsg", "apparel_gowns", gown_round=True)
    groups["hair"] = hair_items()
    for cat in ("weapons", "gear"):
        mp = R / "assets" / cat / f"manifest_{cat}.json"
        if mp.exists():
            groups[cat] = json.loads(mp.read_text(encoding="utf-8"))["items"]
            for it in groups[cat]:
                t = it["tags"]; t["sex_strict"] = t["sex"][0] != "any"; t.setdefault("species_exclude", [])
                it["eligible_characters"] = eligible(t["sex"][0] if t["sex"][0] != "any" else "any",
                                                     t["sex"][0] != "any", None, tuple(t.get("species_exclude", [])))
                it["icon"] = f"../{cat}/{it['id']}/{it['id']}_icon256.webp" if not it["id"].startswith("blade_") \
                    else f"../weapons/lightsaber_blades/{it['id']}_icon256.webp"
    man = {"round": "round3-asset-library", "generated_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
           "roster": ROSTER,
           "rules": {"sex_strict": "true = only characters of tags.sex may use it (dresses, gowns, skirts, veils, "
                                   "corsets, heeled shoes, every round-3 gown piece). false = styled for that sex, "
                                   "wearable by anyone.",
                     "species": "head pieces: base version for H-HUMAN heads; Togruta use *_montral, Rhowarr use "
                                "*_crest. Gloves/gauntlets: Rhowarr use *_claw. Hair: H-HUMAN heads only.",
                     "eligible_characters": "precomputed from roster + tags; fitted_layers_for = characters that "
                                            "already have fitted GW1 layers on disk.",
                     "no_stats": "Cosmetic routing only; no gameplay statistics, classes or proficiencies."},
           "counts": {k: len(v) for k, v in groups.items()}, "groups": groups}
    (OUT / "library_manifest.json").write_text(json.dumps(man, indent=1), encoding="utf-8")
    for g in ("apparel_sw_sets", "apparel_gowns", "hair"):
        if groups[g]:
            contact(groups[g], f"Genesis library icons -- {g} ({len(groups[g])}; magenta '!' = sex-strict)",
                    OUT / "review" / f"LIB_icons_{g}.webp")
    print(json.dumps(man["counts"]))
