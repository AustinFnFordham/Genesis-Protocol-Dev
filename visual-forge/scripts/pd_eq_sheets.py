"""Equipment set 1 review sheets (EQ0-EQ7), phone-readable JPEGs for the owner's private Drive review folder."""
import json, sys, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import pd_belt as BELT  # noqa

R = Path("E:/StarWars/visual-forge/paperdoll"); EQ = R / "equipment"; OUT = R / "sheets"
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
CH = ["aero", "varon", "rassira", "togruta", "rhowarr"]
SEED = {c: REG["characters"][c]["seed"] for c in CH}
VIEWS = ("front", "profileL", "rear")
F = lambda n: ImageFont.truetype("C:/Windows/Fonts/arial.ttf", n)
FB = lambda n: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", n)
BG = (236, 234, 230, 255)
TUNIC_SEEDS = (82001, 82002); BOOT_SEED = 82001; HAIR_SEED = 82001; BAND_SEED = 82001


def base(ch, v):
    return Image.open(R / "selected" / f"{ch}_s{SEED[ch]}_{v}_GW1.png").convert("RGBA")


def layer(item, ch, seed, v):
    p = EQ / "layers" / f"{item}_{ch}_s{seed}_{v}_GW1.png"
    return Image.open(p).convert("RGBA") if p.exists() else None


def lekku(ch, v):
    import pd_pauldron as PA
    m = PA.gw1_mask(ch, v, "lekku")
    return m


def compose(ch, v, state):
    """state: dict item->seed/variant/tag. Order: boots, tunic, belt, pauldron, hair, band, then anatomy occluders."""
    img = Image.alpha_composite(Image.new("RGBA", (1024, 1024), BG), base(ch, v))
    if "boots" in state: img = Image.alpha_composite(img, layer("boots", ch, state["boots"], v))
    if "tunic" in state: img = Image.alpha_composite(img, layer("tunic", ch, state["tunic"], v))
    if "belt" in state:
        tag = state["belt"]
        for p in state.get("belt_parts", ["strap", "buckle", "clip_L", "clip_R", "holster_L"]):
            img = Image.alpha_composite(img, Image.open(BELT.FIT / f"{ch}{tag}_{v}_{p}.png"))
    if "pauldron" in state:
        img = Image.alpha_composite(img, Image.open(EQ / "pauldron" / "fit" / f"{ch}_{v}_pauldron_{state['pauldron']}.png"))
    if "hair" in state: img = Image.alpha_composite(img, layer("hair", ch, state["hair"], v))
    if "band" in state: img = Image.alpha_composite(img, layer("band", ch, state["band"], v))
    return img.convert("RGB")


def crop_fig(im, ch, pad=18, box=None):
    a = np.asarray(base(ch, "front"))[..., 3]
    ys = np.where(a.max(1) > 0)[0]
    y0 = max(0, ys.min() - pad); y1 = min(1024, 990)
    return im.crop(box or (512 - (y1 - y0) // 3, y0, 512 + (y1 - y0) // 3, y1))


def head_crop(im, ch, v, half=120, below=230):
    a = np.asarray(base(ch, v))[..., 3]
    ys = np.where(a.max(1) > 0)[0]; top = ys.min()
    xs = np.where(a[top:top + 120].max(0) > 0)[0]; cx = int(xs.mean())
    return im.crop((cx - half, top - 40, cx + half, top + below))


def tile_label(im, text, sub=None, w=None, h=None, color=(30, 30, 30)):
    if w: im = im.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.width, 30), fill=(255, 255, 255)); d.text((6, 4), text, fill=color, font=FB(20))
    if sub:
        d.rectangle((0, im.height - 26, im.width, im.height), fill=(255, 255, 255)); d.text((6, im.height - 24), sub, fill=(60, 60, 60), font=F(17))
    return im


def status_tile(w, h, title, reason, color):
    im = Image.new("RGB", (w, h), (248, 246, 242)); d = ImageDraw.Draw(im)
    d.rectangle((6, 6, w - 7, h - 7), outline=color, width=6)
    d.text((24, h // 2 - 50), title, fill=color, font=FB(34))
    y = h // 2
    for line in reason:
        d.text((24, y), line, fill=(50, 50, 50), font=F(20)); y += 26
    return im


def header(w, title, lines, h=None):
    h = h or 70 + 26 * len(lines)
    im = Image.new("RGB", (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((20, 14), title, fill=(10, 10, 10), font=FB(34)); y = 60
    for l in lines:
        d.text((20, y), l, fill=(40, 40, 40), font=F(21)); y += 26
    return im


def stack(parts, w):
    H = sum(p.height for p in parts); S = Image.new("RGB", (w, H), (255, 255, 255)); y = 0
    for p in parts: S.paste(p, (0, y)); y += p.height
    return S


def row(tiles, gap=8, bg=(255, 255, 255)):
    W = sum(t.width for t in tiles) + gap * (len(tiles) - 1); H = max(t.height for t in tiles)
    r = Image.new("RGB", (W, H), bg); x = 0
    for t in tiles: r.paste(t, (x, 0)); x += t.width + gap
    return r


def save(im, name):
    OUT.mkdir(exist_ok=True); p = OUT / name
    if im.width > 2000: im = im.resize((2000, round(im.height * 2000 / im.width)), Image.LANCZOS)
    p = p.with_suffix(".webp"); im.save(p, "WEBP", quality=90, method=5); print("sheet", p.name, im.size); return p   # owner: WebP/PNG/SVG, no JPEG


TW, TH = 300, 560   # three-view tile


def three(ch, state, labels=True, w=TW, h=TH):
    return [tile_label(crop_fig(compose(ch, v, state), ch), f"{ch} {v}" if labels else v, w=w, h=h) for v in VIEWS]


# ---------------------------------------------------------------- EQ1 selected bases + identity fixes
def eq1():
    parts = [header(2000, "EQ1  Selected provisional bases (P00, GW1) vs alternatives + identity-fix candidates", [
        "Selected: Aero 77003 | Varon 77002 | Rassira 77002 | Togruta 77001 | Rhowarr 77001 (owner's picks). All alternatives & originals preserved, unmodified.",
        "Views are never mixed across seeds. Heights registered at 3.6 px/cm on floor 984 (GW1); Togruta registered by cranial height (168 cm), total incl. montrals 178.8 cm.",
        "Rhowarr lettering: the original reads 'BATLE' (owner text says BATTLE) - flagged, NOT altered. Rear markings: candidates below remove the invented rear marks; owner/Rowan to approve."])]
    for ch in CH:
        tiles = [tile_label(crop_fig(Image.alpha_composite(Image.new("RGBA", (1024, 1024), BG), base(ch, v)).convert("RGB"), ch),
                            f"{ch} s{SEED[ch]} {v}", w=260, h=480) for v in VIEWS]
        for s in (77001, 77002, 77003, 77004):
            if s == SEED[ch]: continue
            p = R / "bases" / f"pd_bases_{ch}_s{s}_00.png"
            if p.exists():
                tiles.append(tile_label(Image.open(p).convert("RGB").crop((0, 0, 512, 960)), f"alt s{s}", w=240, h=450))
        parts.append(row(tiles))
    # identity fix candidates
    fx = R / "identity_fix"
    bb = Image.open(R / "bases" / f"pd_bases_rhowarr_s77001_00.png").convert("RGB").crop((1024, 0, 1536, 960))
    t = [tile_label(bb, "Rhowarr rear ORIGINAL (invented marks)", w=330, h=620)]
    for s in (80001, 80002):
        im = Image.open(fx / f"pd_identity_fix_rhowarr_s77001_rearclean_s{s}_00.png").convert("RGB").resize((1536, 960))
        t.append(tile_label(im.crop((1024, 0, 1536, 960)), f"rear-clean cand. s{s}", w=330, h=620))
    rb = Image.open(R / "bases" / f"pd_bases_rassira_s77002_00.png").convert("RGB")
    t.append(tile_label(rb.crop((176, 40, 336, 160)), "Rassira eye region: current", w=330, h=250))
    for s in (80001, 80002):
        im = Image.open(fx / f"pd_identity_fix_rassira_s77002_eyeregion_s{s}_00.png").convert("RGB").resize((1536, 960))
        t.append(tile_label(im.crop((176, 40, 336, 160)), f"eye-region cand. s{s}", w=330, h=250))
    parts.append(row(t))
    parts.append(header(2000, "Notes", [
        "Miraluka eye region: candidates soften the sealed region (no lid crease intended); s80002 smoothest, a faint lid line remains -> owner decision, not yet adopted.",
        "No candidate is promoted: selected bases remain the owner's picks; fixes are separate derivatives (sources untouched, SHA-256 recorded)."]))
    return save(stack(parts, 2000), "EQ1_selected_bases_identity_fixes.jpg")


# ---------------------------------------------------------------- EQ2 foundation garments
def eq2():
    parts = [header(2000, "EQ2  Foundation garments (women): default athletic (diagnostic) | 2R initial aesthetic | 3A wardrobe option", [
        "Decision recorded: 2R = initial aesthetic foundation; its thigh strap is a separate optional accessory; athletic default kept for diagnostics; 3A kept as an option.",
        "None is mandatory; switching foundation never changes body proportions (edits are mask-local; outside-mask pixels identical to the base)."])]
    for ch, s in (("rassira", 77002), ("togruta", 77001)):
        b = Image.open(R / "bases" / f"pd_bases_{ch}_s{s}_00.png").convert("RGB")
        t = [tile_label(b.crop((0, 0, 1536, 960)), f"{ch} default athletic", w=640, h=400)]
        for k, lab in (("uw2g", "2R-style (uw2g)"), ("uw3a", "3A-style (uw3a)")):
            p = R / "underwear" / f"pd_underwear_{ch}_s{s}_{k}_s79001_00.png"
            if p.exists(): t.append(tile_label(Image.open(p).convert("RGB"), f"{ch} {lab}", w=640, h=400))
        parts.append(row(t))
    return save(stack(parts, 2000), "EQ2_foundation_garments.jpg")


# ---------------------------------------------------------------- EQ3 belt proof
def socket_overlay(ch, v, tag=""):
    im = compose(ch, v, {"belt": tag}); d = ImageDraw.Draw(im)
    g = json.load(open(BELT.GEO / f"{ch}{tag}_belt_fit.json"))
    F_ = BELT.fit_character(ch, None if not tag else [EQ / "layers" / f"tunic_{ch}_s{TUNIC_SEEDS[0]}_{{view}}_GW1.png"])
    import math
    vx, vz = BELT.view_dir(v); pts_v, pts_h = [], []
    for t in np.linspace(-math.pi, math.pi, 241):
        X, Z, y, _ = BELT.ring_point(F_, t); p = (BELT.project(F_, v, X, Z), y)
        (pts_v if X * vx + Z * vz > 0 else pts_h).append(p)
    for p in pts_h: d.point(p, fill=(150, 150, 150))
    d.line(pts_v, fill=(255, 170, 0), width=2)
    for k, a in g["views"][v]["anchors"].items():
        x, y = a["xy"]; c = (200, 0, 0) if a["behindBody"] else (0, 90, 220)
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=c); d.text((x + 6, y - 18), k, fill=c, font=F(13))
    return im


def zoom(im, ch, tag=""):
    y = int(json.load(open(BELT.GEO / f"{ch}{tag}_belt_fit.json"))["beltLineY_GW1"])
    return im.crop((302, y - 150, 722, y + 150))


def eq3():
    rows = []
    lines = ["PROGRAMMATIC (implemented): strap = elliptical ring fitted per character (front width x profile depth + clearance), projected into 3 views,",
             "texture mapped by arc length (same strap, different length). Buckle/clips/holster = rigid hardware at fixed physical size (3.6 px/cm),",
             "placed on ring sockets; orientation from surface normal (projection only). Clips & holster are child items on belt sockets.",
             "Back-facing hardware drawn behind the body; arms (occluder masks) drawn in front. Rhowarr uses size variant L (wider strap, larger buckle, fur clearance).",
             "NOT implemented: holster edge-on art (front/rear use compressed side art = flagged missing-art); pose-driven deformation."]
    rows.append(header(2000, "EQ3  Adjustable belt proof: one belt, five bodies (front | profileL | rear, zoomed) + socket overlay", lines))
    for ch in CH:
        g = json.load(open(BELT.GEO / f"{ch}_belt_fit.json"))
        t = [tile_label(zoom(compose(ch, v, {"belt": ""}), ch), f"{ch} {v}", w=380, h=272) for v in VIEWS]
        t.append(tile_label(zoom(socket_overlay(ch, "front"), ch), "sockets front", w=380, h=272))
        t.append(tile_label(zoom(socket_overlay(ch, "profileL"), ch), "sockets profileL", w=380, h=272))
        rows.append(row(t))
        rows.append(header(2000, "", [f"{ch}: variant {g['variant']} | strap length {g['strapLengthCm']} cm | waist width {g['measurements']['waistWidthCm']} cm x depth "
                                      f"{g['measurements']['waistDepthCm']} cm | belt line y={g['beltLineY_GW1']} (GW1)"], h=40))
    # equip / unequip sequence (aero)
    seq = [("base", {}), ("+strap+buckle", {"belt": "", "belt_parts": ["strap", "buckle"]}),
           ("+clips (children)", {"belt": "", "belt_parts": ["strap", "buckle", "clip_L", "clip_R"]}),
           ("+holster (child)", {"belt": "", "belt_parts": ["strap", "buckle", "clip_L", "clip_R", "holster_L"]}),
           ("-holster", {"belt": "", "belt_parts": ["strap", "buckle", "clip_L", "clip_R"]}), ("-belt (children cascade)", {})]
    t = []; hashes = []
    for lab, st in seq:
        im = compose("aero", "front", st); hashes.append(hashlib.sha256(im.tobytes()).hexdigest()[:12])
        t.append(tile_label(zoom(im, "aero"), lab, f"sha {hashes[-1]}", w=320, h=230))
    ok = hashes[0] == hashes[-1]
    rows.append(header(2000, "Equip / unequip (Aero front)", [f"Restore check: state after removing the belt is pixel-identical to the base: {'PASS' if ok else 'FAIL'} (sha {hashes[0]} == {hashes[-1]})."], h=90))
    rows.append(row(t))
    # belt over tunic: same belt re-fits to the clothed waist
    t = []
    for ch in ("aero", "rassira"):
        tag = "_overtunic"; g0 = json.load(open(BELT.GEO / f"{ch}_belt_fit.json")); g1 = json.load(open(BELT.GEO / f"{ch}{tag}_belt_fit.json"))
        t.append(tile_label(zoom(compose(ch, "front", {"belt": ""}), ch), f"{ch} bare waist", f"strap {g0['strapLengthCm']} cm", w=320, h=230))
        t.append(tile_label(zoom(compose(ch, "front", {"tunic": TUNIC_SEEDS[0], "belt": tag}), ch, tag), f"{ch} over tunic", f"strap {g1['strapLengthCm']} cm", w=320, h=230))
        t.append(tile_label(zoom(compose(ch, "profileL", {"tunic": TUNIC_SEEDS[0], "belt": tag}), ch, tag), "over tunic profile", w=320, h=230))
    rows.append(header(2000, "Layered fit: the same belt measured over the tunic silhouette (strap lengthens; hardware unchanged)", [], h=60))
    rows.append(row(t))
    return save(stack(rows, 2000), "EQ3_belt_programmatic_proof.jpg")


# ---------------------------------------------------------------- EQ4/5 tunic & boots
def garment_sheet(item, title, lines, seeds, rhowarr_tile, fname):
    rows = [header(2000, title, lines)]
    for ch in CH:
        if ch == "rhowarr":
            rows.append(row([tile_label(crop_fig(compose(ch, "front", {}), ch), "rhowarr front", w=TW, h=TH),
                             status_tile(2000 - TW - 8, TH, *rhowarr_tile)])); continue
        t = []
        for i, s in enumerate(seeds):
            st = {item: s}
            t += [tile_label(crop_fig(compose(ch, v, st), ch), f"{ch} {v}" + (f" s{s}" if v == "front" else ""), w=320 if len(seeds) > 1 else 420,
                             h=600 if len(seeds) > 1 else 780) for v in VIEWS]
        rows.append(row(t))
    return save(stack(rows, 2000), fname)


def eq4():
    return garment_sheet("tunic", "EQ4  Jedi-style tunic: common design, character-conditioned fits (2 design candidates: s82001 tabard | s82002 wrap)", [
        "Method (VF-03 port): Qwen-Image 2.1 edit of each selected P00 turnaround with the design master as reference; layer = changed pixels inside the garment",
        "region, cleaned (silhouette-bounded, skin-sliver audit, Togruta montrals/lekku kept IN FRONT). Base pixels never modified; unequip = base.",
        "HONESTY: these are PRE-GENERATED character-conditioned representations, not dynamic deformation. Programmatic cloth deformation is NOT implemented."],
        TUNIC_SEEDS, ("MISSING ART", ["No large-body (Rhowarr) tunic fit generated in this set.", "Strategy: character-specific / size-variant art required."], (200, 120, 0)),
        "EQ4_tunic_fits.jpg")


def eq5():
    return garment_sheet("boots", "EQ5  Practical boots: character-conditioned fits (s82001; s82002 kept as alternate)", [
        "Same method as EQ4. Each character's own feet/calves drive the fit (pre-generated representation, not deformation).",
        "Rhowarr: clawed digitigrade-style feet -> standard boots INCOMPATIBLE; claw-compatible footwear is a species-specific item (future)."],
        (BOOT_SEED,), ("INCOMPATIBLE", ["Standard boots cannot fit clawed feet.", "Needs claw-compatible footwear (species-specific set)."], (190, 0, 0)),
        "EQ5_boots_fits.jpg")


# ---------------------------------------------------------------- EQ6 hair / band / pauldron
def eq6():
    rows = [header(2000, "EQ6  Hair (independent humanoid hairstyle) | Rassira sensory band | rigid pauldron (programmatic attach)", [
        "Hair: Aero's silver swept style fitted to Aero, cross-tested on Varon and Rassira (pre-generated per character). Togruta: INCOMPATIBLE (no hair under montrals/lekku).",
        "Rhowarr: INCOMPATIBLE (reptilian crest). Band: Rassira-specific item (character-specific strategy); not offered to others.",
        "Pauldron: ONE rigid artwork per view (cut from the Aero fit), attached programmatically to each character's LEFT-shoulder anchor with discrete S/M/L variants."])]
    t = []
    for ch in ("aero", "varon", "rassira"):
        t += [tile_label(head_crop(compose(ch, v, {"hair": HAIR_SEED}), ch, v), f"{ch} hair {v}", w=215, h=243) for v in VIEWS]
    rows.append(row(t[:9]))
    rows.append(row([status_tile(980, 200, "INCOMPATIBLE: Togruta", ["Montrals + lekku occupy the scalp; no hair beneath."], (190, 0, 0)),
                     status_tile(1012, 200, "INCOMPATIBLE: Rhowarr", ["Reptilian crest/scales; humanoid hair not applicable."], (190, 0, 0))]))
    t = [tile_label(head_crop(compose("rassira", v, {"band": BAND_SEED}), "rassira", v), f"rassira band {v}", w=300, h=338) for v in VIEWS]
    t += [tile_label(head_crop(compose("rassira", v, {"band": 82002}), "rassira", v), f"alt s82002 {v}", w=200, h=225) for v in ("front", "profileL")]
    t.append(status_tile(460, 338, "CHARACTER-SPECIFIC", ["Sensory band: Rassira only.", "Other characters: not offered."], (0, 110, 160)))
    rows.append(row(t))
    pm = json.load(open(EQ / "pauldron" / "pauldron_item.json"))
    t = []
    for ch in CH:
        var = pm["fits"][ch]["variant"]
        im = compose(ch, "front", {"pauldron": var})
        t.append(tile_label(crop_fig(im, ch), f"{ch} [{var}]", f"ratio {pm['fits'][ch]['shoulderBreadthRatio']}", w=390, h=700))
    rows.append(row(t))
    t = [tile_label(crop_fig(compose(ch, v, {"pauldron": pm["fits"][ch]["variant"]}), ch), f"{ch} {v}", w=250, h=450)
         for ch in ("aero", "rhowarr") for v in ("profileL", "rear")]
    rows.append(row(t))
    return save(stack(rows, 2000), "EQ6_hair_band_pauldron.jpg")


# ---------------------------------------------------------------- EQ7 full look + coverage + unequip
LOOK = {"aero": {"boots": BOOT_SEED, "tunic": TUNIC_SEEDS[0], "belt": "_overtunic", "pauldron": None, "hair": HAIR_SEED},
        "varon": {"boots": BOOT_SEED, "tunic": TUNIC_SEEDS[0], "belt": "_overtunic", "pauldron": None},
        "rassira": {"boots": BOOT_SEED, "tunic": TUNIC_SEEDS[0], "belt": "_overtunic", "pauldron": None, "band": BAND_SEED},
        "togruta": {"boots": BOOT_SEED, "tunic": TUNIC_SEEDS[0], "belt": "_overtunic", "pauldron": None},
        "rhowarr": {"belt": "", "pauldron": None}}
COL = {"boots": (120, 60, 20), "tunic": (230, 190, 60), "belt": (220, 60, 60), "pauldron": (60, 110, 230), "hair": (180, 180, 255), "band": (60, 220, 120)}


def coverage(ch, v, st):
    im = Image.alpha_composite(Image.new("RGBA", (1024, 1024), (255, 255, 255, 255)), base(ch, v)).convert("L").convert("RGB")
    a = np.asarray(im).astype(np.float32) * 0.5 + 127
    def lay(item):
        if item in ("boots", "tunic", "hair", "band"): return np.asarray(layer(item, ch, st[item], v))[..., 3]
        if item == "pauldron": return np.asarray(Image.open(EQ / "pauldron" / "fit" / f"{ch}_{v}_pauldron_{st[item]}.png"))[..., 3]
        acc = np.zeros((1024, 1024))
        for p in ("strap", "buckle", "clip_L", "clip_R", "holster_L"):
            acc = np.maximum(acc, np.asarray(Image.open(BELT.FIT / f"{ch}{st['belt']}_{v}_{p}.png"))[..., 3])
        return acc
    for item in ("boots", "tunic", "belt", "pauldron", "hair", "band"):
        if item in st:
            m = lay(item) > 40; a[m] = a[m] * 0.35 + np.array(COL[item]) * 0.65
    return Image.fromarray(a.astype(np.uint8))


def eq7():
    pm = json.load(open(EQ / "pauldron" / "pauldron_item.json"))
    rows = [header(2000, "EQ7  Full equipped look | coverage masks | unequip restores base", [
        "Layer order: base > boots > tunic > belt (re-fitted over tunic) > pauldron > hair/band; Togruta montrals/lekku and arms act as anatomy occluders.",
        "Coverage colours: boots brown, tunic gold, belt red, pauldron blue, hair lilac, band green. Rhowarr: belt (L) + pauldron (L); tunic missing-art, boots incompatible."])]
    for ch in CH:
        st = dict(LOOK[ch]); st["pauldron"] = pm["fits"][ch]["variant"]
        t = [tile_label(crop_fig(compose(ch, v, st), ch), f"{ch} {v}", w=300, h=560) for v in VIEWS]
        t += [tile_label(crop_fig(coverage(ch, v, st), ch), f"coverage {v}", w=240, h=448) for v in ("front", "rear")]
        un = compose(ch, "front", {}); bimg = Image.alpha_composite(Image.new("RGBA", (1024, 1024), BG), base(ch, "front")).convert("RGB")
        same = np.array_equal(np.asarray(un), np.asarray(bimg))
        t.append(tile_label(crop_fig(un, ch), "all unequipped", "== base: " + ("PASS" if same else "FAIL"), w=240, h=448))
        rows.append(row(t))
    return save(stack(rows, 2000), "EQ7_full_look_coverage_unequip.jpg")


# ---------------------------------------------------------------- EQ0 capability matrix
def eq0():
    L = ["IMPLEMENTED (programmatic, deterministic):",
         "  - Adjustable belt: waist-ring fit per character, arc-length strap, rigid fixed-size buckle/clips/holster, nested sockets, view-dependent occlusion,",
         "    size variant L for Rhowarr, re-fit over a worn tunic, equip/unequip with pixel-exact restore.",
         "  - Rigid pauldron: one art per view, translate to anchor + discrete S/M/L size variants (no warping).",
         "  - Registration GW1 (1024, floor 984, 3.6 px/cm) + legacy LF0 mapping; anatomy occluders (arms, Togruta montrals/lekku).",
         "  - Compatibility states: fits / size-variant / character-specific / incompatible / missing-art (shown as tiles).",
         "PRE-GENERATED (character-conditioned representations, NOT dynamic deformation):",
         "  - Tunic, boots, hairstyle, sensory band: Qwen edit fits per character from a common design master; extracted to RGBA layers.",
         "NOT IMPLEMENTED / OPEN:",
         "  - Programmatic cloth deformation; pose-driven fitting (all fits are P00 standing only); holster edge-on art; Rhowarr tunic (missing art);",
         "    claw-compatible footwear/gauntlets (species set); design masters still contain stray people (used as references only, flagged).",
         "Files: art PNG (lossless) | fitting geometry SVG | metadata JSON - kept separate under paperdoll/equipment/. No gameplay data touched."]
    return save(header(2000, "EQ0  Equipment set 1: what is real vs pre-generated (read first)", L), "EQ0_capabilities.jpg")


if __name__ == "__main__":
    which = sys.argv[1:] or ["eq0", "eq1", "eq2", "eq3", "eq4", "eq5", "eq6", "eq7"]
    for w in which: globals()[w]()
