"""Normalise P00 turnarounds into registered paper-doll frames (derivatives; sources untouched).
Each 1536x960 turnaround -> 3 RGBA frames 1024x1024: figure scaled to true height (3.6 px/cm), feet on y=984,
horizontally centred on the figure's foot midpoint. Alpha: background flood-filled from the border (tolerance) --
a review-grade matte, not final production cut-out."""
import sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_poses as P

def matte(rgb):
    a = rgb.astype(np.int16); h, w, _ = a.shape
    bg = np.median(np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)]), 0)
    near = (np.abs(a - bg).sum(-1) < 28).astype(np.uint8)
    ff = near.copy(); mask = np.zeros((h + 2, w + 2), np.uint8)
    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if ff[y, x]:
            cv2.floodFill(ff, mask, (x, y), 2)
    fg = (ff != 2).astype(np.uint8)
    # enclosed background pockets (between legs/arms, closed by a floor line): large near-bg components -> background
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats((near & (ff != 2)).astype(np.uint8), 4)
    for k in range(1, n2):
        if st2[k, cv2.CC_STAT_AREA] > 600:
            fg[lab2 == k] = 0
    # drop the thin generated floor line
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, 8)
    if n > 1:
        keep = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); fg = (lab == keep).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    alpha = cv2.GaussianBlur(fg.astype(np.float32) * 255, (3, 3), 0)
    return alpha.astype(np.uint8)

def normalize(src, ch, outdir):
    height = P.CHARACTERS[ch][1]
    im = np.asarray(Image.open(src).convert("RGB"))
    outs = []
    for i, vw in enumerate(("front", "profileL", "rear")):
        panel = im[:, i * 512:(i + 1) * 512]
        al = matte(panel)
        ys, xs = np.where(al > 128)
        top, bot = ys.min(), ys.max()
        foot = xs[ys > bot - 12]; cx = (foot.min() + foot.max()) / 2 if vw != "profileL" else xs.mean()
        s = height * P.PX_PER_CM / (bot - top)
        rgba = np.dstack([panel, al])
        pil = Image.fromarray(rgba, "RGBA").resize((round(512 * s), round(960 * s)), Image.LANCZOS)
        canvas = Image.new("RGBA", (P.W, P.H), (0, 0, 0, 0))
        canvas.alpha_composite(pil, (round(P.W / 2 - cx * s), round(P.FLOOR - bot * s)))
        out = Path(outdir) / f"{Path(src).stem.replace('_00', '')}_{vw}_norm.png"
        canvas.save(out); outs.append(out)
    return outs

if __name__ == "__main__":
    out = Path("E:/StarWars/visual-forge/paperdoll/normalized"); out.mkdir(exist_ok=True)
    for f in sorted(Path("E:/StarWars/visual-forge/paperdoll/bases").glob("pd_bases_*_00.png")) + \
             sorted(Path("E:/StarWars/visual-forge/paperdoll/underwear").glob("*_00.png")):
        ch = f.name.split("_")[2]
        normalize(f, ch, out)
    print("ok")
