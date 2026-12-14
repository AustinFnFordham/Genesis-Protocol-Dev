"""Review sheets + looping previews for the Aero 8-frame walk thin slice (WebP / PNG only)."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_rig as RG

D = Path("E:/StarWars/visual-forge/paperdoll/rig/walk_aero"); F = D / "frames"
A = json.load(open(D / "aero_walk_anchors.json"))
X0, Y0, TW, TH = 330, 296, 400, 704
BG = (246, 244, 239, 255)
INK = (24, 24, 24)


def tile(kind, i, bg=True):
    im = Image.open(F / f"aero_walk_{kind}_f{i}.png").crop((X0, Y0, X0 + TW, Y0 + TH))
    if not bg: return im
    b = Image.new("RGBA", im.size, BG); b.alpha_composite(im); return b


def floor(im, s=1.0):
    d = ImageDraw.Draw(im); y = (984 - Y0) * s; d.line([(0, y), (im.width, y)], fill=(150, 146, 138), width=1)


def overlay_rig(im, fr, s=1.0, sockets=True):
    J = fr["joints"]
    RG.draw_overlay(im, J, s, X0, Y0, max(2, int(3 * s)))
    if sockets:
        d = ImageDraw.Draw(im)
        for k, v in fr["sockets"].items():
            x, y = (v["xy"][0] - X0) * s, (v["xy"][1] - Y0) * s
            d.rectangle([x - 4, y - 4, x + 4, y + 4], outline=(200, 120, 0), width=2)
        for k, v in fr["belt"].items():
            if "socket_xy" in v and v.get("visible_bbox_px"):
                x, y = (v["socket_xy"][0] - X0) * s, (v["socket_xy"][1] - Y0) * s
                d.ellipse([x - 5, y - 5, x + 5, y + 5], outline=(160, 0, 160), width=2)


def sprite_sheets():
    for kind in ("bare", "dressed", "gearonly"):
        sh = Image.new("RGBA", (TW * 8, TH), (0, 0, 0, 0))
        for i in range(1, 9): sh.alpha_composite(tile(kind, i, False), ((i - 1) * TW, 0))
        sh.save(D / f"aero_walk_{kind}_8f_sprites.png", optimize=True)
        tile(kind, 0, False).save(D / f"aero_walk_{kind}_bind.png", optimize=True)


def hw_area(i, part):
    # rigid-part constancy: count of opaque pixels of the part placed alone (art is pasted at scale 1.0)
    fr = A["frames"][i]["belt"].get(part, {})
    return fr.get("visible_bbox_px")


def review_sheet():
    s = 0.5; tw, th = int(TW * s), int(TH * s)
    rows = [("bare + bind rig + sockets", "bare", True), ("dressed: tunic s82001 + belt (strap, clip, holster)", "dressed", False),
            ("gear only (same skeleton, same frames)", "gearonly", True)]
    W = 40 + 9 * (tw + 8); Hh = 110 + len(rows) * (th + 54) + 150
    out = Image.new("RGB", (W, Hh), (236, 234, 228)); d = ImageDraw.Draw(out)
    d.text((20, 14), "MO1  Aero walk thin slice: 1 fixed skeleton, frame 0 = bind/standing pose (all deltas 0), frames 1-8 = in-place walk, profileL facing screen-left.", fill=INK)
    d.text((20, 32), "Body = layered linear-blend skinning of the approved base pixels; uncovered torso comes from an armless fill plate (only inside the arm region). Far limbs are the near limbs, darkened.", fill=INK)
    d.text((20, 50), "Gear rides the same bones: tunic bodice = pelvis, skirt = pelvis 25-100% + near thigh 45% + far thigh 30% (cloth flexes); belt strap rigid to pelvis; clip/holster re-placed at their transformed sockets, scale 1.0.", fill=INK)
    d.text((20, 68), "Squares = rig sockets (head, neck, shoulders, waist, hands, feet) per frame; magenta circles = belt hardware sockets. Per-frame coordinates: aero_walk_anchors.json.", fill=INK)
    y = 100
    for title, kind, ov in rows:
        d.text((20, y), title, fill=INK); y += 18
        for i in range(9):
            t = tile(kind, i).resize((tw, th), Image.LANCZOS)
            floor(t, s)
            if ov: overlay_rig(t, A["frames"][i], s, sockets=True)
            out.paste(t.convert("RGB"), (20 + i * (tw + 8), y))
            fr = A["frames"][i]
            lab = "frame 0 = bind" if i == 0 else f"frame {i}   bob {fr['bob_px'] / 3.6:+.1f} cm"
            d.text((24 + i * (tw + 8), y + th + 3), lab, fill=INK)
            if kind == "gearonly":
                h = fr["belt"]["holster_L"]; c = fr["belt"]["clip_L"]
                d.text((24 + i * (tw + 8), y + th + 17), f"holster {h['visible_bbox_px'][0]}x{h['visible_bbox_px'][1]}px rot {h['rotation_deg']:+.1f}", fill=(90, 0, 90))
                d.text((24 + i * (tw + 8), y + th + 31), f"clip {c['visible_bbox_px'][0]}x{c['visible_bbox_px'][1]}px  scale 1.0", fill=(90, 0, 90))
        y += th + 54
    notes = ["Known limits of this slice (for review, not fixed yet):",
             " - Profile only. Front/rear walks need the far/near overlap solved per view (rigs for all 5 characters x 3 views are in RG1).",
             " - Far limbs are darkened duplicates of the near limbs (no separate far-side art); sleeve cap and skirt hem show small stretch where bones open.",
             " - Buckle is edge-on in profile and clip_R sits behind the body, so neither is visible in this view (same as Equipment Set 1).",
             " - Holster bbox varies 1-3 px only because a rotated rectangle's bounding box changes; the art itself is never rescaled.",
             " - Tunic s82001 layer keeps a thin skin fringe at the hem from the Equipment Set 1 extraction; the rig-based re-extraction (next step) replaces it.",
             " - Bind frame vs approved base: mean abs difference 1.8/255 per channel (resampling at the arm-fill seam)."]
    for k, n in enumerate(notes): d.text((20, y + k * 18), n, fill=INK)
    out.save(D / "MO1_aero_walk_review.webp", "WEBP", quality=92)


def hip_zoom_sheet():
    # 2x zoom on the hip: rigid hardware keeps its pixels; skirt cloth flexes with the thighs
    x0, y0, w, h = 420, 560, 200, 200; z = 2
    out = Image.new("RGB", (40 + 9 * (w * z // 1 + 8) // 1, 90 + 2 * (h * z + 30)), (236, 234, 228)); d = ImageDraw.Draw(out)
    d.text((20, 14), "MO2  Hip close-up (2x): top = dressed, bottom = gear only. Clip and holster art is pasted at scale 1.0 at the moving socket (holster may only rotate rigidly);", fill=INK)
    d.text((20, 32), "the tunic skirt is skinned to pelvis + both thighs, so it bends. Frame 0 = bind.", fill=INK)
    for r, kind in enumerate(("dressed", "gearonly")):
        for i in range(9):
            im = Image.open(F / f"aero_walk_{kind}_f{i}.png").crop((x0, y0, x0 + w, y0 + h))
            b = Image.new("RGBA", im.size, BG); b.alpha_composite(im)
            out.paste(b.resize((w * z, h * z), Image.NEAREST).convert("RGB"), (20 + i * (w * z + 8), 60 + r * (h * z + 30)))
            d.text((24 + i * (w * z + 8), 60 + r * (h * z + 30) + h * z + 4), f"f{i}", fill=INK)
    out.save(D / "MO2_aero_walk_hip_zoom.webp", "WEBP", quality=92)


def previews():
    s = 0.75; tw, th = int(TW * s), int(TH * s)
    frames = []
    for i in range(1, 9):
        c = Image.new("RGB", (3 * tw + 40, th + 40), (236, 234, 228)); d = ImageDraw.Draw(c)
        for j, (kind, ov, lab) in enumerate((("bare", True, "body + rig"), ("dressed", False, "tunic s82001 + belt"), ("gearonly", True, "gear only"))):
            t = tile(kind, i).resize((tw, th), Image.LANCZOS); floor(t, s)
            if ov: overlay_rig(t, A["frames"][i], s, sockets=(kind == "gearonly"))
            c.paste(t.convert("RGB"), (10 + j * (tw + 10), 30)); d.text((14 + j * (tw + 10), 10), lab, fill=INK)
        d.text((3 * tw - 30, 10), f"frame {i}/8", fill=INK)
        frames.append(c)
    frames[0].save(D / "aero_walk_preview_loop.webp", "WEBP", save_all=True, append_images=frames[1:], duration=125, loop=0, quality=90)
    big = [tile("dressed", i).convert("RGB") for i in range(1, 9)]
    for b in big: floor(b)
    big[0].save(D / "aero_walk_dressed_loop.webp", "WEBP", save_all=True, append_images=big[1:], duration=125, loop=0, lossless=True)


if __name__ == "__main__":
    sprite_sheets(); review_sheet(); hip_zoom_sheet(); previews(); print("ok")
