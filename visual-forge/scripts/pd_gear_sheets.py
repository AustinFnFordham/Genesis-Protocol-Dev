"""Review sheets for the starter-outfit gear cut (GC1-GC5) and Aero's v2 walk in the starter outfit (WK2). WebP / PNG only."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_rig as RG

R = Path("E:/StarWars/visual-forge/paperdoll")
G = R / "gear"; OUTD = G / "review"; OUTD.mkdir(exist_ok=True)
W2 = R / "rig" / "walk_aero_v2"; F = W2 / "frames"
INK = (24, 24, 24); BGC = (236, 234, 228); PAPER = (246, 244, 239, 255)
CHARS = ["aero", "varon", "rassira", "togruta", "rhowarr"]
BONE_COL = [(220, 60, 60), (60, 140, 220), (60, 180, 90), (210, 160, 40), (160, 80, 200), (40, 190, 190)]


def checker(size, c=16):
    w, h = size; a = np.indices((h, w)).sum(0) // c % 2
    arr = np.where(a[..., None] == 0, 250, 222).astype(np.uint8).repeat(3, 2)
    return Image.fromarray(arr).convert("RGBA")


def on(im, bg=None):
    b = checker(im.size) if bg is None else Image.new("RGBA", im.size, bg)
    b.alpha_composite(im.convert("RGBA")); return b.convert("RGB")


def half(im): return im.resize((im.width // 2, im.height // 2), Image.LANCZOS)


def mask_tile(ch, it):
    lay = np.array(Image.open(G / ch / f"{it}_panel.png").convert("RGBA"))
    out = np.full(lay.shape[:2] + (3,), 245, np.uint8)
    out[lay[..., 3] > 0] = (150, 150, 150)
    for suf, col in (("under", (70, 170, 90)), ("hide", (60, 110, 220)), ("armband", (220, 60, 60))):
        p = G / ch / f"{it}_{suf}_panel.png"
        if p.exists():
            m = np.array(Image.open(p))
            m = m[..., 3] if m.ndim == 3 and m.shape[2] == 4 else (m if m.ndim == 2 else m[..., 0])
            out[m > 0] = col
    return Image.fromarray(out)


def bones_tile(ch, it):
    tiles = []
    for v in ("front", "profileL", "rear"):
        lay = np.array(Image.open(G / ch / f"{it}_{v}_GW1.png").convert("RGBA"))
        b = np.array(Image.open(G / ch / f"{it}_bones_{v}_GW1.png"))
        out = np.full(lay.shape[:2] + (3,), 245, np.uint8)
        vis = lay[..., 3] > 0
        for k in np.unique(b[vis]):
            out[vis & (b == k)] = BONE_COL[int(k) % len(BONE_COL)] if k != 255 else (150, 150, 150)
        tiles.append(Image.fromarray(out).crop((112, 40, 912, 1000)).resize((256, 307), Image.LANCZOS))
    t = Image.new("RGB", (768, 480), (245, 245, 245))
    for i, im in enumerate(tiles): t.paste(im, (i * 256, 80))
    return t


def gear_sheet(ch):
    meta = json.load(open(G / ch / f"gear_{ch}.json")); bind = json.load(open(G / ch / f"bind_{ch}.json"))
    items = sorted(meta["items"], key=lambda k: meta["items"][k]["z"])
    concept = Image.open(R / meta["concept"]); base = Image.open(R / meta["base"])
    stack = Image.open(G / ch / "stack_check_panel.png")
    W = 20 + 3 * (768 + 10); Hh = 120 + 520 + len(items) * 540 + 120
    out = Image.new("RGB", (W, Hh), BGC); d = ImageDraw.Draw(out)
    d.text((20, 12), f"GC  {ch}: starter outfit cut into equip layers (concept s{meta['concept'].split('_s')[1][:5]}, isolation fits s{meta['iso_seed']}).", fill=INK)
    d.text((20, 30), "Visible pixels come from the approved concept; pixels the next layer hides come from a one-item isolation fit (base wearing only that item). Faces/hands/skin stay the base's.", fill=INK)
    d.text((20, 48), f"Outfit pixels {meta['outfit_px']}, unassigned {meta['unassigned_px']} (skin, face differences, fringe).  Unequip-all restores the base: mean abs diff {meta['restore_check_meanabs_in_outfit']}/255 inside the outfit area.", fill=INK)
    d.text((20, 66), "Mask tiles: grey = layer, red = arm band (drawn over the arm), blue = hides base pixels (slivers / bare foot), green = under-fill behind the arm (shows only when the arm swings).", fill=INK)
    d.text((20, 84), "Classes: legwear = skinned to thigh/shin/foot; torso_cloth = pelvis + thighs (hem flexes); cloth_full = whole-body skinned; rigid = one bone; rigid_seg = rigid pieces per bone (bone maps).", fill=INK)
    y = 120
    for j, (lab, im) in enumerate((("approved concept", concept), ("re-stacked layers on base (equip all)", stack), ("base (unequip all)", base))):
        d.text((20 + j * 778, y), lab, fill=INK); out.paste(half(on(im, PAPER)), (20 + j * 778, y + 18))
    y += 520
    for it in items:
        m = meta["items"][it]; b = bind["items"][it]
        d.text((20, y), f"{it}   z {m['z']}   class {b['class']}   visible {m['visible_px']} px  hidden(from iso fit) {m['hidden_px']} px   arm band rides: {b.get('armband_rides', '-')}", fill=INK)
        d.text((20, y + 16), f"\"{m['description']}\"", fill=(80, 80, 80))
        out.paste(half(on(Image.open(G / ch / f"{it}_panel.png"))), (20, y + 34))
        out.paste(half(mask_tile(ch, it)), (798, y + 34))
        if b["class"] == "rigid_seg":
            out.paste(bones_tile(ch, it), (1576, y + 34)); d.text((1580, y + 40), "bone ownership (GW1 front / profileL / rear)", fill=INK)
        else:
            iso = R / m["iso_fit"]
            out.paste(half(Image.open(iso).convert("RGB")), (1576, y + 34)); d.text((1580, y + 40), "isolation fit (source of hidden pixels)", fill=INK)
        y += 540
    notes = {"aero": "Concept face differs from the base; the base face is kept. Belt is rigid to the pelvis (lightsaber is not part of this outfit cut).",
             "varon": "Chestplate is rigid to the spine; bodysuit is cloth_full.",
             "rassira": "Known flaw: a thin orange strip on the front bottom-left leg and the rear right leg (bodysuit/boots seam). The eye band is the Equipment Set 1 item, not cut here.",
             "togruta": "Skirt panels are torso_cloth; sleeves are hand-worn (they sit over the hands).",
             "rhowarr": "Armour is rigid_seg per bone. The armour covers the existing lettering, as before; lettering itself is untouched. Rig is provisional (estimated shoulders)."}
    d.text((20, y + 10), "Notes: " + notes[ch], fill=INK)
    p = OUTD / f"GC_{ch}_gear_cut.webp"; out.save(p, "WEBP", quality=90); return p


X0, Y0, TW, TH = 330, 296, 400, 704


def tile(kind, i, bg=True):
    im = Image.open(F / f"aero_walk_{kind}_f{i}.png").crop((X0, Y0, X0 + TW, Y0 + TH))
    if not bg: return im
    b = Image.new("RGBA", im.size, PAPER); b.alpha_composite(im); return b


def floor(im, s=1.0):
    ImageDraw.Draw(im).line([(0, (984 - Y0) * s), (im.width, (984 - Y0) * s)], fill=(150, 146, 138), width=1)


def walk_sheet(A):
    s = 0.5; tw, th = int(TW * s), int(TH * s)
    rows = [("bare body + rig", "bare", True), ("starter outfit (trousers, boots, tunic, belt, hair)", "starter", False), ("gear only (same skeleton, same frames)", "gearonly", True)]
    W = 40 + 9 * (tw + 8); Hh = 100 + len(rows) * (th + 40) + 140
    out = Image.new("RGB", (W, Hh), BGC); d = ImageDraw.Draw(out)
    d.text((20, 14), "WK2  Aero walk v2 in the cut starter outfit. Frame 0 = bind, 1-8 = walk, profileL facing screen-left. Every gear layer is driven by the same per-frame bone matrices (aero_walk_v2_frames.json).", fill=INK)
    d.text((20, 32), "Limp fix: terminal-stance knee 5 -> 14 deg, so the pelvis bob is now even across both halves of the stride (frames 1-4 mirror 5-8).", fill=INK)
    d.text((20, 50), "Boots ride the shin/foot rigidly; trousers bend at the knee; tunic hem flexes with both thighs; belt and hair are rigid (pelvis / head).", fill=INK)
    y = 80
    for title, kind, ov in rows:
        d.text((20, y), title, fill=INK); y += 18
        for i in range(9):
            t = tile(kind, i).resize((tw, th), Image.LANCZOS); floor(t, s)
            if ov: RG.draw_overlay(t, A["frames"][i]["joints"], s, X0, Y0, 2)
            out.paste(t.convert("RGB"), (20 + i * (tw + 8), y))
            fr = A["frames"][i]
            d.text((24 + i * (tw + 8), y + th + 3), "frame 0 = bind" if i == 0 else f"frame {i}  bob {fr['bob_px'] / 3.6:+.1f} cm", fill=INK)
        y += th + 22
    notes = ["Known limits (for review):",
             " - Hands keep a faint halo / dark edge fragment where the sleeve cuff meets the wrist in some frames.",
             " - When the near arm swings back, the under-fill behind it (tunic back) is a soft blurred fabric patch, visible in frames 4-6.",
             " - Small flat light patch at the neck/collar seam; far limbs are darkened copies of the near limbs.",
             " - Profile only; front/rear walks and the other four characters' walks are not done yet."]
    for k, n in enumerate(notes): d.text((20, y + 10 + k * 18), n, fill=INK)
    p = W2 / "WK2_aero_starter_walk_review.webp"; out.save(p, "WEBP", quality=92); return p


def loops(A):
    s = 0.75; tw, th = int(TW * s), int(TH * s); frames = []
    for i in range(1, 9):
        c = Image.new("RGB", (3 * tw + 40, th + 40), BGC); d = ImageDraw.Draw(c)
        for j, (kind, ov, lab) in enumerate((("bare", True, "body + rig"), ("starter", False, "starter outfit"), ("gearonly", True, "gear only"))):
            t = tile(kind, i).resize((tw, th), Image.LANCZOS); floor(t, s)
            if ov: RG.draw_overlay(t, A["frames"][i]["joints"], s, X0, Y0, 2)
            c.paste(t.convert("RGB"), (10 + j * (tw + 10), 30)); d.text((14 + j * (tw + 10), 10), lab, fill=INK)
        d.text((3 * tw - 30, 10), f"frame {i}/8", fill=INK); frames.append(c)
    frames[0].save(W2 / "aero_walk_v2_3panel_loop.webp", "WEBP", save_all=True, append_images=frames[1:], duration=125, loop=0, quality=90)
    big = [tile("starter", i).convert("RGB") for i in range(1, 9)]
    for b in big: floor(b)
    big[0].save(W2 / "aero_walk_v2_starter_loop.webp", "WEBP", save_all=True, append_images=big[1:], duration=125, loop=0, lossless=True)
    for kind in ("bare", "starter", "gearonly"):
        sh = Image.new("RGBA", (TW * 8, TH), (0, 0, 0, 0))
        for i in range(1, 9): sh.alpha_composite(tile(kind, i, False), ((i - 1) * TW, 0))
        sh.save(W2 / f"aero_walk_v2_{kind}_8f_sprites.png", optimize=True)


if __name__ == "__main__":
    A = json.load(open(W2 / "aero_walk_v2_frames.json"))
    for ch in CHARS: print(gear_sheet(ch))
    print(walk_sheet(A)); loops(A); print("ok")
