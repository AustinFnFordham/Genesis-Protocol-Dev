"""Labelled review sheets for the paper-doll milestone (owner review in private Drive)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import pd_poses as P
R = Path("E:/StarWars/visual-forge/paperdoll"); OUT = R / "sheets"; OUT.mkdir(exist_ok=True)
F = lambda n: ImageFont.truetype("arial.ttf", n)
FB = lambda n: ImageFont.truetype("arialbd.ttf", n)
CH = ["rassira", "aero", "varon", "togruta", "rhowarr"]
SEEDS = [77001, 77002, 77003, 77004]

def title(c, t, sub=""):
    d = ImageDraw.Draw(c); d.text((16, 10), t, fill=(0, 0, 0), font=FB(26)); d.text((16, 44), sub, fill=(70, 70, 70), font=F(16))
    return d

# 1 bases: 5 chars x 4 seeds
tw, th = 576, 360
c = Image.new("RGB", (4 * tw + 140, 5 * th + 80), "white")
d = title(c, "Paper-doll P00 base turnarounds - all 5 characters (pick one seed per character)",
          "Qwen-Image 2.1 Turbo, refs = identity image + P00 mannequin layout. Bald, underwear only, barefoot. "
          "Front | left profile (faces screen-left) | rear. Rassira: eyeless (sealed lids), no band (band is its own layer).")
for r, ch in enumerate(CH):
    d.text((8, 80 + r * th + th // 2), ch, fill=(0, 0, 0), font=FB(20))
    for i, s in enumerate(SEEDS):
        im = Image.open(R / "bases" / f"pd_bases_{ch}_s{s}_00.png").convert("RGB").resize((tw, th))
        c.paste(im, (140 + i * tw, 80 + r * th))
        d.text((146 + i * tw, 84 + r * th), f"s{s}", fill=(200, 0, 0), font=FB(18))
c.save(OUT / "PD1_bases_5chars.jpg", quality=90)

# 2 lineup: normalized true-height fronts
picks = {"rhowarr": 77001, "varon": 77001, "aero": 77002, "togruta": 77001, "rassira": 77002}
c = Image.new("RGBA", (5 * 360 + 40, 1110), (225, 225, 220, 255))
d = title(c, "Shared registration frame: true heights, one floor line (3.6 px/cm, floor y=984)",
          "Normalised transparent frames (pd_normalize.py). Provisional seed picks shown; Togruta height includes montrals.")
for i, (ch, s) in enumerate(picks.items()):
    im = Image.open(R / "normalized" / f"pd_bases_{ch}_s{s}_front_norm.png")
    c.alpha_composite(im.crop((242, 0, 782, 1024)), (i * 360 - 70, 80))
    ImageDraw.Draw(c).text((i * 360 + 120, 1080), f"{ch} {P.CHARACTERS[ch][1]} cm ({P.CHARACTERS[ch][0]})", fill=(0, 0, 0), font=F(18))
c.convert("RGB").save(OUT / "PD2_lineup_true_heights.jpg", quality=90)

# 3 underwear variants
fs = [("rassira s77001", "pd_underwear_rassira_s77001"), ("rassira s77002", "pd_underwear_rassira_s77002"),
      ("togruta s77001", "pd_underwear_togruta_s77001")]
c = Image.new("RGB", (3 * tw + 160, 3 * th + 120), "white")
d = title(c, "Women's base underwear - owner refs 3A and 2R (read as row 2, column g)",
          "Localized edit of the base: only the underwear changes. Pick one as the standard women's base layer.")
for j, lab in enumerate(["default (sports bra + boy-shorts)", "3A asymmetric lace-up bodysuit", "2R/2g strappy two-piece + thigh strap"]):
    d.text((160 + j * tw + 6, 84), lab, fill=(0, 0, 0), font=FB(18))
for r, (lab, stem) in enumerate(fs):
    d.text((8, 120 + r * th + th // 2), lab, fill=(0, 0, 0), font=FB(18))
    ch, s = lab.split(" ")
    srcs = [R / "bases" / f"pd_bases_{ch}_{s}_00.png", R / "underwear" / f"{stem}_uw3a_s79001_00.png",
            R / "underwear" / f"{stem}_uw2g_s79001_00.png"]
    for j, f in enumerate(srcs):
        c.paste(Image.open(f).convert("RGB").resize((tw, th)), (160 + j * tw, 120 + r * th))
c.save(OUT / "PD3_womens_underwear.jpg", quality=90)

# 4 pose library wireframes (3 body types for every pose)
poses = [p for p in P.POSES if p != "P00_base"]
cols = 6; tile = 300; rows = (len(poses) + cols - 1) // cols
c = Image.new("RGB", (cols * tile, rows * tile + 80), "white")
d = title(c, "Pose library v0.2 - 23 action poses (3/4 sprite view, faces screen-left), BT-M shown",
          "Deterministic 3D skeletons (pd_poses.py). Weapon guides are a separate layer. Lightsaber forms I-VII from the owner's form sheets.")
for i, pid in enumerate(poses):
    im = Image.open(R / "poses" / "BT-M" / "q34" / f"{pid}_BT-M_q34_wire.png").convert("RGB").crop((112, 60, 912, 1000))
    c.paste(im.resize((tile, tile)), ((i % cols) * tile, 80 + (i // cols) * tile))
    d.text(((i % cols) * tile + 6, 84 + (i // cols) * tile), pid + "  " + P.POSES[pid]["label"], fill=(0, 0, 160), font=F(12))
c.save(OUT / "PD4_pose_library_v02.jpg", quality=90)

# 5 body types side by side for 4 key poses
keys = ["S1_shii_cho", "S7_juyo_vaapad", "B03_rifle", "M04_leap"]
c = Image.new("RGB", (3 * 300, len(keys) * 300 + 80), "white")
d = title(c, "Same pose, three body types", "BT-F (female standard)  |  BT-M (male standard)  |  BT-L (large: Rhowarr)")
for r, pid in enumerate(keys):
    for j, bt in enumerate(["BT-F", "BT-M", "BT-L"]):
        im = Image.open(R / "poses" / bt / "q34" / f"{pid}_{bt}_q34_wire.png").convert("RGB").crop((112, 0, 912, 1000))
        c.paste(im.resize((300, 300)), (j * 300, 80 + r * 300))
c.save(OUT / "PD5_body_types.jpg", quality=90)
print("ok")
