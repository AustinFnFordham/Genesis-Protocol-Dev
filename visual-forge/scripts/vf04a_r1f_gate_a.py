"""VF-04A R1f: Gate A candidate sheet (hairstyle row + complexion row) and R1 hash list. Read-only on inputs."""
import hashlib, glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
VF = Path("E:/StarWars/visual-forge"); R1 = VF / "vf04a/r1-faces"
OUT = VF / "comparisons/rassira"; OUT.mkdir(parents=True, exist_ok=True)
hair = [(f"H{i}", R1 / f"banded-v2/vf04a_r1b2_H{i}_s42011_band2b_d35_s44001.png") for i in (1, 2, 3)]
LBL = {"H1": "H1 long straight, loose (record)", "H2": "H2 tied back, dark-metal rings", "H3": "H3 asymmetric",
       "C1_bronze": "C1 bronze (as rendered)", "C2_umber": "C2 umber", "C3_olive": "C3 light olive", "C4_moonpale": "C4 moon-pale"}
comp = [(c, R1 / f"complexion/vf04a_r1b2_H1_s42011_band2b_d35_s44001_{c}_m5.png")
        for c in ("C1_bronze", "C2_umber", "C3_olive", "C4_moonpale")]
try:
    F = ImageFont.truetype("arial.ttf", 22); FB = ImageFont.truetype("arialbd.ttf", 30)
except Exception:
    F = FB = ImageFont.load_default()
TW, TH = 792, 528
sheet = Image.new("RGB", (TW * 4 + 50, 80 + 2 * (TH + 40) + 60), (232, 228, 222))
d = ImageDraw.Draw(sheet)
d.text((20, 20), "VF-04A Rassira - Gate A face candidates (R1). Band v2b, same face; panels: front | left profile | right profile",
       fill=(20, 20, 20), font=FB)
for row, items in enumerate((hair, comp)):
    y = 80 + row * (TH + 40)
    for i, (k, p) in enumerate(items):
        x = 10 + i * (TW + 10)
        sheet.paste(Image.open(p).convert("RGB").resize((TW, TH), Image.LANCZOS), (x, y + 30))
        d.text((x, y + 2), LBL[k], fill=(20, 20, 20), font=F)
d.text((20, sheet.height - 45), "Row 1: hairstyle (C1 complexion). Row 2: complexion (H1 hair), deterministic Lab remap of one render. "
       "No eyes anywhere; status light on anatomical left only.", fill=(40, 40, 40), font=F)
sheet.save(OUT / "RASSIRA_R1_GATE_A_candidates.png")
files = sorted(set(glob.glob(str(R1 / "**/*.png"), recursive=True) + glob.glob(str(R1 / "**/*.json"), recursive=True)
                   + [str(OUT / "RASSIRA_R1_GATE_A_candidates.png")]))
with open(VF / "vf04a/HASHES_R1.txt", "w") as f:
    for p in files:
        f.write(f"{hashlib.sha256(Path(p).read_bytes()).hexdigest()}  {Path(p).relative_to(VF).as_posix()}\n")
print(len(files), "hashed")
