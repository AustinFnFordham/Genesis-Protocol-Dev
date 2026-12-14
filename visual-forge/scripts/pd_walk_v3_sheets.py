"""WK5 review: walk v2 (8 frames, key poses only) vs v3 (16 frames, smooth curves through the same keys).
Writes rig/walk_aero_v3/: WK5 sheet, leg-angle curve chart (PNG), side-by-side loop at equal cycle time, v3 loops, sprites."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_walk_v3 as V3
import pd_walk as W

R = W.R; D2 = R / "rig" / "walk_aero_v2"; D3 = R / "rig" / "walk_aero_v3"
X0, Y0, TW, TH = 330, 296, 400, 704; INK = (24, 24, 24); BGC = (236, 234, 228); PAPER = (246, 244, 239, 255)
N = V3.N


def fr(d, name):
    im = Image.open(d / "frames" / name).crop((X0, Y0, X0 + TW, Y0 + TH)); b = Image.new("RGBA", im.size, PAPER); b.alpha_composite(im); return b


def v2(i, tag="starter"): return fr(D2, f"aero_walk_{tag}_f{i}.png")
def v3(i, tag="starter"): return fr(D3, f"aero_walk3_{tag}_f{i:02d}.png")


def chart():
    w, h = 1200, 420; im = Image.new("RGB", (w, h), (250, 249, 246)); d = ImageDraw.Draw(im)
    x0, x1 = 60, w - 20
    series = [("thigh", W.THIGH, (200, 60, 40), lambda t: V3.cr(W.THIGH, t)),
              ("knee flex", W.KNEE, (40, 90, 190), lambda t: max(0, V3.cr(W.KNEE, t))),
              ("foot pitch", W.FOOT, (40, 140, 70), lambda t: V3.cr(W.FOOT, t))]
    ymin, ymax = -30, 60
    Y = lambda v: 30 + (ymax - v) / (ymax - ymin) * (h - 80)
    X = lambda t: x0 + t / 8 * (x1 - x0)
    d.line([(x0, Y(0)), (x1, Y(0))], fill=(180, 180, 180))
    for k in range(9): d.line([(X(k), 30), (X(k), h - 50)], fill=(225, 225, 225)); d.text((X(k) - 3, h - 44), str(k), fill=INK)
    for v in (-20, 0, 20, 40, 60): d.text((8, Y(v) - 6), f"{v}", fill=INK)
    for i in range(N): d.line([(X(i * 8 / N), h - 52), (X(i * 8 / N), h - 58)], fill=(120, 120, 120))
    for j, (name, keys, col, f) in enumerate(series):
        ts = np.linspace(0, 8, 400); pts = [(X(t), Y(f(t))) for t in ts]; d.line(pts, fill=col, width=2)
        kp = [(X(k), Y(v)) for k, v in enumerate(keys + [keys[0]])]; d.line(kp, fill=col + (0,), width=1)
        for (x, y) in kp: d.ellipse([x - 4, y - 4, x + 4, y + 4], outline=col, width=2)
        d.text((x0 + 10 + j * 160, 8), name, fill=col)
    d.text((x0 + 500, 8), "degrees vs. walk phase (near leg). circles = v2 key poses (unchanged); thin = v2 straight jumps; thick = v3 curve; ticks = v3 frames", fill=INK)
    im.save(D3 / "aero_walk3_leg_curves.png"); return im


def sheet():
    s = 0.36; tw, th = int(TW * s), int(TH * s)
    W_ = 30 + 16 * (tw + 4); out = Image.new("RGB", (W_, 120 + 3 * (th + 40) + 440 + 140), BGC); d = ImageDraw.Draw(out)
    d.text((20, 12), "WK5  Leg fix: Aero walk v3. Same rig and the same 8 approved key poses as v2; the legs now move on smooth curves through those keys,", fill=INK)
    d.text((20, 28), f"sampled at {N} frames per cycle (v2 jumped straight from key to key at 8 frames), and the pelvis bob is smoothed so the body no longer pops.", fill=INK)
    y = 52
    d.text((20, y), "v2 (8 frames per cycle; each shown twice so both rows line up in time)", fill=INK); y += 16
    for i in range(16): out.paste(v2(i // 2 + 1).resize((tw, th)).convert("RGB"), (20 + i * (tw + 4), y))
    y += th + 24; d.text((20, y), f"v3 ({N} frames per cycle; odd frames are the v2 keys, even frames are new in-betweens)", fill=INK); y += 16
    for i in range(16): out.paste(v3(i + 1).resize((tw, th)).convert("RGB"), (20 + i * (tw + 4), y))
    y += th + 24; d.text((20, y), "v3 bare body, legs only (same frames)", fill=INK); y += 16
    for i in range(16):
        b = v3(i + 1, "bare").crop((0, 330, TW, TH)); out.paste(b.resize((tw, int(th * (TH - 330) / TH))).convert("RGB"), (20 + i * (tw + 4), y))
    y += int(th * (TH - 330) / TH) + 24
    out.paste(chart(), (20, y)); y += 430
    ct = json.load(open(D3 / "aero_walk3_starter_frames.json"))["contact"]
    for k, l in enumerate([
        f"- Foot-on-floor error over the whole continuous cycle: {ct['foot_floor_err_px_min']} to {ct['foot_floor_err_px_max']} px (under 1 cm). Knee never hyper-extends between keys.",
        "- Gear rides through: boots, trousers, tunic and belt follow the same smoothed bones (no new gear-specific code).",
        "- Play at 16 fps (62.5 ms) for the same 1 s cycle as v2 at 8 fps. Later animations reuse this interpolation (pd_walk_v3.cr / pose).",
        "- v2 frames and files are unchanged; v3 is in rig/walk_aero_v3/."]):
        d.text((20, y + k * 16), l, fill=INK)
    out.save(D3 / "WK5_aero_walk_v3_smooth_legs.webp", "WEBP", quality=92)


def loops():
    fr2 = [v2(i // 2 + 1) for i in range(16)]; fr3 = [v3(i + 1) for i in range(16)]
    cmp_ = []
    for a, b in zip(fr2, fr3):
        c = Image.new("RGB", (630, 558), BGC); dd = ImageDraw.Draw(c)
        c.paste(a.resize((300, 528)).convert("RGB"), (10, 24)); c.paste(b.resize((300, 528)).convert("RGB"), (320, 24))
        dd.text((14, 6), "v2 (8 frames)", fill=INK); dd.text((324, 6), "v3 smooth (16 frames)", fill=INK); cmp_.append(c)
    cmp_[0].save(D3 / "aero_walk_v2_vs_v3_loop.webp", "WEBP", save_all=True, append_images=cmp_[1:], duration=62, loop=0, quality=90)
    for tag in ("starter", "bare"):
        f = [v3(i + 1, tag).resize((300, 528)).convert("RGB") for i in range(16)]
        f[0].save(D3 / f"aero_walk3_{tag}_loop.webp", "WEBP", save_all=True, append_images=f[1:], duration=62, loop=0, quality=90)
        sh = Image.new("RGBA", (TW * 16, TH), (0, 0, 0, 0))
        for i in range(16): sh.alpha_composite(Image.open(D3 / "frames" / f"aero_walk3_{tag}_f{i + 1:02d}.png").crop((X0, Y0, X0 + TW, Y0 + TH)), (i * TW, 0))
        sh.save(D3 / f"aero_walk3_{tag}_16f_sprites.png", optimize=True)


if __name__ == "__main__":
    sheet(); loops(); print("ok")
