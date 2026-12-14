"""Build labelled side-by-side comparison sheets for the comparison studio.
usage: compare.py OUT.png "label=path" "label=path" ... [--h 960]
"""
import sys
from PIL import Image, ImageDraw, ImageFont


def build(out, items, h=960):
    tiles = []
    for label, path in items:
        im = Image.open(path).convert("RGB")
        im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
        tiles.append((label, im))
    pad, top = 12, 44
    W = sum(t[1].width for t in tiles) + pad * (len(tiles) + 1)
    sheet = Image.new("RGB", (W, h + top + pad), (24, 28, 36))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    x = pad
    for label, im in tiles:
        sheet.paste(im, (x, top))
        d.text((x + 4, 10), label, fill=(220, 230, 240), font=font)
        x += im.width + pad
    sheet.save(out)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    h = 960
    if "--h" in args:
        i = args.index("--h"); h = int(args[i + 1]); del args[i:i + 2]
    out, rest = args[0], args[1:]
    print(build(out, [a.split("=", 1) for a in rest], h))
