"""Draw an OpenPose (COCO-18) three-view turnaround skeleton sheet:
front | anatomical-left profile (facing screen-left) | rear.
Used as an OpenPoseXL2 control image so pose, facing and ground line are locked.

Character left = the character's anatomical left.
  front: character's right limbs appear on screen-left.
  left profile: character faces screen-left; their left side faces camera.
  rear: character's right limbs appear on screen-right; no face keypoints.
"""
import math
import sys
from PIL import Image, ImageDraw

COLORS = [[255, 0, 0], [255, 85, 0], [255, 170, 0], [255, 255, 0], [170, 255, 0], [85, 255, 0],
          [0, 255, 0], [0, 255, 85], [0, 255, 170], [0, 255, 255], [0, 170, 255], [0, 85, 255],
          [0, 0, 255], [85, 0, 255], [170, 0, 255], [255, 0, 255], [255, 0, 170], [255, 0, 85]]
# 1-indexed COCO limb pairs, in the canonical controlnet_aux order (index -> colour)
LIMBS = [[2, 3], [2, 6], [3, 4], [4, 5], [6, 7], [7, 8], [2, 9], [9, 10], [10, 11], [2, 12],
         [12, 13], [13, 14], [2, 1], [1, 15], [15, 17], [1, 16], [16, 18]]
# keypoints: 0 nose 1 neck 2 Rsho 3 Relb 4 Rwri 5 Lsho 6 Lelb 7 Lwri 8 Rhip 9 Rkne 10 Rank
#            11 Lhip 12 Lkne 13 Lank 14 Reye 15 Leye 16 Rear 17 Lear


def figure_front(cx, top, H):
    u = H / 920.0
    def p(dx, y):
        return (cx + dx * u, top + y * u)
    k = [None] * 18
    k[0] = p(0, 72); k[1] = p(0, 142)
    k[14] = p(-16, 58); k[15] = p(16, 58); k[16] = p(-34, 66); k[17] = p(34, 66)
    k[2] = p(-104, 152); k[3] = p(-118, 288); k[4] = p(-122, 412)
    k[5] = p(104, 152); k[6] = p(118, 288); k[7] = p(122, 412)
    k[8] = p(-50, 440); k[9] = p(-46, 664); k[10] = p(-44, 876)
    k[11] = p(50, 440); k[12] = p(46, 664); k[13] = p(44, 876)
    return k


def figure_rear(cx, top, H):
    k = figure_front(cx, top, H)
    # mirror horizontally around cx (character's right now on screen-right), drop face points
    m = [None if pt is None else (2 * cx - pt[0], pt[1]) for pt in k]
    m[0] = m[14] = m[15] = None
    return m


def figure_left_profile(cx, top, H):
    """Character faces screen-left; their anatomical left side faces the camera."""
    u = H / 920.0
    def p(dx, y):
        return (cx + dx * u, top + y * u)
    k = [None] * 18
    k[0] = p(-44, 74); k[15] = p(-30, 58); k[17] = p(6, 66)  # nose, left eye, left ear
    k[1] = p(4, 142)
    k[5] = p(8, 154); k[6] = p(14, 290); k[7] = p(2, 414)      # left arm (visible)
    k[2] = p(12, 150); k[3] = p(18, 286); k[4] = p(8, 410)     # right arm (behind)
    k[11] = p(6, 440); k[12] = p(-6, 664); k[13] = p(8, 876)   # left leg
    k[8] = p(10, 438); k[9] = p(-2, 662); k[10] = p(12, 874)   # right leg (behind)
    return k


def draw(canvas, kps, stickwidth=5, order=None):
    W, H = canvas.size
    over = Image.new("RGB", canvas.size, (0, 0, 0))
    d = ImageDraw.Draw(over)
    order = order or range(len(LIMBS))
    for i in order:
        a, b = LIMBS[i][0] - 1, LIMBS[i][1] - 1
        if kps[a] is None or kps[b] is None:
            continue
        (x1, y1), (x2, y2) = kps[a], kps[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        length = math.hypot(x2 - x1, y2 - y1)
        ang = math.atan2(y2 - y1, x2 - x1)
        pts = []
        for t in range(0, 360, 10):
            r = math.radians(t)
            ex, ey = (length / 2) * math.cos(r), stickwidth * math.sin(r)
            pts.append((mx + ex * math.cos(ang) - ey * math.sin(ang),
                        my + ex * math.sin(ang) + ey * math.cos(ang)))
        col = tuple(int(c * 0.6) for c in COLORS[i])
        d.polygon(pts, fill=col)
    canvas.paste(Image.blend(canvas, over, 1.0), (0, 0), mask=over.convert("L").point(lambda v: 255 if v else 0))
    d = ImageDraw.Draw(canvas)
    for i, pt in enumerate(kps):
        if pt is None:
            continue
        x, y = pt
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=tuple(COLORS[i]))


def sheet(width=1536, height=1024, out="pose_sheet.png"):
    img = Image.new("RGB", (width, height), (0, 0, 0))
    col = width / 3
    top, H = 50, 900
    draw(img, figure_front(col * 0.5, top, H))
    # profile: draw hidden right side limbs first, visible left side last
    right_first = [0, 2, 3, 6, 7, 8, 1, 4, 5, 9, 10, 11, 12, 13, 14, 15, 16]
    draw(img, figure_left_profile(col * 1.5, top, H), order=right_first)
    draw(img, figure_rear(col * 2.5, top, H))
    img.save(out)
    return out


if __name__ == "__main__":
    print(sheet(out=sys.argv[1] if len(sys.argv) > 1 else "pose_sheet.png"))
