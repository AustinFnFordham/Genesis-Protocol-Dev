"""Scratch viewer: full image + front/profile head zooms for each file (for Claude's own visual check)."""
import sys
from PIL import Image
out = sys.argv[1]; fs = sys.argv[2:]
c = Image.new('RGB', (1152, len(fs) * 360))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); w, h = im.size
    c.paste(im.resize((576, 360)), (0, i * 360))
    c.paste(im.crop((int(w*0.08), 0, int(w*0.25), int(h*0.24))).resize((288, 360)), (576, i * 360))
    c.paste(im.crop((int(w*0.41), 0, int(w*0.58), int(h*0.24))).resize((288, 360)), (864, i * 360))
c.save(out, quality=88)
