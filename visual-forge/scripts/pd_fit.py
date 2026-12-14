"""Cross-character fitment test (programmatic only: no image generation).

Each cut starter-outfit item of a SOURCE character is fitted onto a TARGET character's base, using both rigs and
both body silhouettes, in GW1 (3.6 px/cm, same floor for everyone, so absolute sizes are comparable).

Two fit modes, chosen by the item's binding class:
  * fitted  (cloth_full, legwear, torso_cloth): limb-relative tailoring. For every target pixel, take the nearest bone
    (arm-band parts use only arm bones, the rest only trunk/leg/head bones; blended across joints). Position along the
    bone maps by bone-length ratio; position across the bone maps by the local body half-width ratio (measured on both
    sides from each silhouette). Cloth that hangs past the body edge keeps its absolute overhang (cm). This is
    "the tailor re-cut it": the garment follows the new body; its art stretches or compresses (shown as stretch maps).
  * as-made (rigid, rigid_seg): no tailoring. The piece keeps its real size (scale 1.0 in cm), placed on the same
    bone at the same relative position and rotated with it (rigid_seg: each bone's plates separately).

Diagnostics (target space, standing views):
  POKE  (red)     target body showing past the item edge where the item covered the source body (body too big / item too small)
  FLOAT (cyan)    item pixels that sat on the source body but now hang over empty space (item too big / body too small)
  HOLE  (magenta) target body exposed inside the item's coverage (cut-layer holes, misregistration)
  UNSEEN (yellow) area the source cut never saw (under the Togruta's lekku); left empty, not invented
  stretch         fitted items: red = art stretched > 12 %, blue = compressed > 12 % (along or across the bone)
Species features: the Togruta's montrals and lekku are drawn over all clothing (never covered); Rassira's sensory band
(Equipment Set 1, s82001) stays on her head above everything. Hair is not part of these swaps.
Outputs: paperdoll/fit/{src}_on_{tgt}/ layers (GW1), composites, fit report JSON; bind json for the walk test."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_pauldron as P

R = Path("E:/StarWars/visual-forge/paperdoll"); G = R / "gear"; FIT = R / "fit"
REG = P.REG; FLOOR = REG["floorY"]; PX = REG["pxPerCm"]
VIEWS = ("front", "profileL", "rear")
SETS = {"aero": ["trousers", "boots", "tunic", "belt"], "varon": ["bodysuit", "boots", "chestplate", "belt"],
        "rassira": ["bodysuit", "boots", "bracers", "harness", "cape"],
        "togruta": ["leggings", "boots", "bodice", "sleeves", "skirt", "hipchain"]}
PAIRS = [("varon", "aero"), ("aero", "varon"), ("rassira", "togruta"), ("togruta", "rassira")]
ARMB = {"upperarm_L", "forearm_L", "hand_L", "upperarm_R", "forearm_R", "hand_R"}
FITTED = {"cloth_full", "legwear", "torso_cloth", "handwear"}
K = 41
YY, XX = np.mgrid[0:1024, 0:1024].astype(np.float32)
BONES = json.load(open(R / "rig" / "rig_aero.json"))["bones"]


def rgba(p): return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32) / 255.0
def L8(p): return np.asarray(Image.open(p).convert("L")).astype(np.float32) / 255.0


class Body:
    def __init__(self, ch, v):
        self.ch, self.v = ch, v
        seed = REG["characters"][ch]["seed"]
        self.base = rgba(R / "selected" / f"{ch}_s{seed}_{v}_GW1.png")
        self.body = self.base[..., 3] > 0.5
        self.H = REG["characters"][ch]["heightCm"] * PX
        self.J = {k: np.array(x, np.float32) for k, x in json.load(open(R / "rig" / f"rig_{ch}.json"))["views"][v]["joints"].items()}
        self.arm = cv2.dilate((P.gw1_mask(ch, v) & self.body).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        self.lekku = (cv2.dilate(P.gw1_mask(ch, v, "lekku").astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & self.body if ch == "togruta" else np.zeros_like(self.body)
        self.bones = [(b["name"], b["from"], b["to"]) for b in BONES if not (v == "profileL" and b["name"].endswith("_R"))]
        self.flagged = any("estimated" in f for f in json.load(open(R / "rig" / f"rig_{ch}.json"))["views"][v]["flags"])
        self.lat = np.zeros_like(self.body)
        if v != "profileL":   # lateral shoulder zone: outside the shoulder joints, neck to hip (deltoid / sleeve cap)
            nx = self.J["neck"][0]
            for sd in ("L", "R"):
                sx = self.J[f"shoulder_{sd}"][0]; sg = np.sign(sx - nx)
                self.lat |= (sg * (XX - nx) > sg * (sx - nx) - 4) & (YY > self.J["neck"][1]) & (YY < self.J[f"shoulder_{sd}"][1] + 0.06 * self.H)
            flags = json.load(open(R / "rig" / f"rig_{ch}.json"))["views"][v]["flags"]
            if any("estimated" in f for f in flags): self.arm |= self.lat & self.body & ~self.lekku
        self.wbody = self.body & ~self.lekku              # width measurements ignore montrals / lekku
        self._label(); self._widths()

    def seg(self, name):
        n, a, b = next(x for x in self.bones if x[0] == name)
        A, B = self.J[a], self.J[b]; d = B - A; L = float(np.hypot(*d)) or 1.0; dh = d / L
        return A, L, dh, np.array([-dh[1], dh[0]], np.float32)

    def frame(self, name):
        A, L, dh, nh = self.seg(name)
        u = (XX - A[0]) * dh[0] + (YY - A[1]) * dh[1]; v = (XX - A[0]) * nh[0] + (YY - A[1]) * nh[1]
        tc = np.clip(u / L, 0, 1); dist = np.hypot(XX - (A[0] + tc * L * dh[0]), YY - (A[1] + tc * L * dh[1]))
        return u, v, dist

    def _label(self):
        names = [b[0] for b in self.bones]; D = np.stack([self.frame(n)[2] for n in names])
        armidx = np.array([n in ARMB for n in names])
        Da = np.where(armidx[:, None, None], D, 1e9); Dn = np.where(~armidx[:, None, None], D, 1e9)
        lab = np.where(self.arm, Da.argmin(0), Dn.argmin(0))
        self.armvor = armidx[D.argmin(0)] & (self.v != "profileL")   # nearest bone of all is an arm bone (front/rear)
        self.names = names; self.label = np.where(self.wbody, lab, -1)

    def adjacent(self, name):
        par = {b["name"]: b["parent"] for b in BONES}
        s = {name, par.get(name)} | {k for k, p in par.items() if p == name}
        if name not in ARMB: s -= ARMB
        return {self.names.index(x) for x in s if x in self.names}

    def _widths(self):
        self.W = {}
        ts = np.linspace(0, 1, K); r = np.arange(0, 260, dtype=np.float32)
        for n in self.names:
            A, L, dh, nh = self.seg(n); ok = self.adjacent(n); out = np.zeros((K, 2), np.float32)
            for si, sg in enumerate((1.0, -1.0)):
                P0 = A[None] + ts[:, None] * L * dh[None]
                pts = P0[:, None, :] + sg * r[None, :, None] * nh[None, None, :]
                xi = np.clip(np.round(pts[..., 0]).astype(int), 0, 1023); yi = np.clip(np.round(pts[..., 1]).astype(int), 0, 1023)
                lab = self.label[yi, xi]; inside = np.isin(lab, list(ok))
                if self.v == "profileL" and n not in ARMB:    # the arm hangs in front of the trunk: look through it
                    inside |= self.arm[yi, xi] & self.body[yi, xi]
                first_out = np.where(~inside, np.arange(len(r))[None], len(r)).min(1)
                out[:, si] = first_out
            for si in range(2):     # fill zero widths (bone end outside the silhouette) from neighbours
                w = out[:, si]; good = w > 2
                if good.sum() >= 2: out[:, si] = np.interp(ts, ts[good], w[good])
                w = out[:, si].copy()
                w = np.array([np.median(w[max(0, i - 3):i + 4]) for i in range(K)], np.float32)
                out[:, si] = cv2.GaussianBlur(w.reshape(-1, 1), (1, 9), 0, sigmaY=2.0).ravel()
            self.W[n] = np.maximum(out, 3.0)

    def width_at(self, n, t, side):
        w = self.W[n]; tc = np.clip(t, 0, 1) * (K - 1); i0 = np.floor(tc).astype(int); i1 = np.minimum(i0 + 1, K - 1); f = tc - i0
        w0 = np.where(side, w[i0, 0], w[i0, 1]); w1 = np.where(side, w[i1, 0], w[i1, 1])
        return w0 * (1 - f) + w1 * f


def fitted_map(S, T, group_arm, tau=5.0):
    """Inverse map target pixel -> source pixel. Returns mapx, mapy, along ratio, across ratio, dominant bone index."""
    names = [n for n in T.names if (n in ARMB) == group_arm and n in S.names]
    sx = np.zeros((1024, 1024), np.float32); sy = np.zeros_like(sx); wsum = np.zeros_like(sx)
    al = np.zeros_like(sx); ac = np.zeros_like(sx)
    F = {n: T.frame(n) for n in names}; dmin = np.min(np.stack([F[n][2] for n in names]), 0)
    dom = np.argmin(np.stack([F[n][2] for n in names]), 0)
    for n in names:
        u, v, dist = F[n]; At, Lt, dht, nht = T.seg(n); As, Ls, dhs, nhs = S.seg(n)
        t = u / Lt; side = v >= 0
        us = np.where(t < 0, u, np.where(t > 1, Ls + (u - Lt), t * Ls))
        wt = T.width_at(n, t, side); ws = S.width_at(n, t, side); av = np.abs(v)
        vs = np.sign(v) * np.where(av <= wt, av * ws / wt, ws + (av - wt))
        px = As[0] + us * dhs[0] + vs * nhs[0]; py = As[1] + us * dhs[1] + vs * nhs[1]
        w = np.exp(-(dist - dmin) / tau) * ((dist - dmin) < 40)
        sx += w * px; sy += w * py; wsum += w
        inb = (t >= 0) & (t <= 1)
        al += w * np.where(inb, Lt / Ls, 1.0); ac += w * np.where(av <= wt, wt / ws, 1.0)
    wsum = np.maximum(wsum, 1e-6)
    return sx / wsum, sy / wsum, al / wsum, ac / wsum, dom


def rigid_map(S, T, bone, src_alpha, scale=1.0):
    """As-made: rotation + translation only (scale 1.0), anchored at the piece's own centroid on the same bone."""
    ys, xs = np.nonzero(src_alpha > 0.3)
    if len(xs) == 0: return None
    c = np.array([xs.mean(), ys.mean()], np.float32)
    As, Ls, dhs, nhs = S.seg(bone); At, Lt, dht, nht = T.seg(bone)
    us = float((c - As) @ dhs); vs = float((c - As) @ nhs); t = us / Ls
    side = vs >= 0; r = float(T.width_at(bone, np.array([t]), np.array([side]))[0] / S.width_at(bone, np.array([t]), np.array([side]))[0])
    ct = At + t * Lt * dht + vs * r * nht
    ang = np.arctan2(dht[1], dht[0]) - np.arctan2(dhs[1], dhs[0]); ca, sa = np.cos(-ang), np.sin(-ang)
    dx, dy = (XX - ct[0]) / scale, (YY - ct[1]) / scale
    return (c[0] + ca * dx - sa * dy).astype(np.float32), (c[1] + sa * dx + ca * dy).astype(np.float32)


def remap(img, mx, my, nearest=False):
    if img.ndim == 3 and img.shape[2] == 4:
        pm = img.copy(); pm[..., :3] *= pm[..., 3:4]
        o = cv2.remap(pm, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        a = np.maximum(o[..., 3:4], 1e-6); o[..., :3] = np.where(o[..., 3:4] > 1e-4, o[..., :3] / a, 0); return o
    return cv2.remap(img.astype(np.float32), mx, my, cv2.INTER_NEAREST if nearest else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def over(dst, src):
    a = src[..., 3:4]; o = dst.copy(); o[..., :3] = src[..., :3] * a + dst[..., :3] * (1 - a); o[..., 3:4] = a + dst[..., 3:4] * (1 - a); return o


def gw(ch, item, kind, v):
    p = G / ch / (f"{item}_{v}_GW1.png" if kind == "layer" else f"{item}_{kind}_{v}_GW1.png")
    return p if p.exists() else None


KEEP_WHITE = False   # set True by callers whose cut layers are chroma-keyed (no background-white fringe to drop)


def fit_item(S, T, src, item, cls, bone, scale=1.0):
    v = S.v; lay = rgba(gw(src, item, "layer", v))
    if not KEEP_WHITE and not (src == "togruta" and item in ("sleeves", "skirt")):   # drop background-white fringe carried by some cut layers
        bgw = (lay[..., :3].min(2) > 0.90) & (np.ptp(lay[..., :3], axis=2) < 0.045); lay[..., 3] *= ~bgw
    ab = L8(gw(src, item, "armband", v)) if gw(src, item, "armband", v) else np.zeros(lay.shape[:2], np.float32)
    up = gw(src, item, "under", v); under = rgba(up) if up else None
    dropped = 0
    if cls in FITTED:   # stray cut fragments: detached pieces < 3 % of the item are not part of the garment
        m = (lay[..., 3] > 0.3).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        if n > 2:
            big = st[1:, cv2.CC_STAT_AREA].max()
            for k in range(1, n):
                if st[k, cv2.CC_STAT_AREA] < 0.03 * big:
                    lay[..., 3][lab == k] = 0; dropped += int(st[k, cv2.CC_STAT_AREA])
    arm = lay.copy(); arm[..., 3] *= ab; rest = lay.copy(); rest[..., 3] *= 1 - ab
    cover_s = (cv2.morphologyEx((lay[..., 3] > 0.3).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8)) > 0) & S.body
    unseen_s = cover_s & S.lekku
    res = {}
    if cls in FITTED:
        mr = fitted_map(S, T, False); ma = fitted_map(S, T, True)
        R_ = remap(rest, mr[0], mr[1]); A_ = remap(arm, ma[0], ma[1])
        U_ = remap(under, mr[0], mr[1]) if under is not None else None
        if (ab > 0.5).sum() > 200:   # item covers arms: partition source by arm zone, sleeves follow the TARGET's arm
            sa = np.clip(cv2.dilate(S.arm.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32) + S.lat
                         + (S.armvor & ~S.body), 0, 1)   # sleeve cloth hanging past the source body edge is sleeve too
            zone = (cv2.dilate(T.arm.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) | (T.lat & (cv2.dilate(T.body.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0))
            if S.v != "profileL":   # keep it where it lands on the target's trunk; drop it on the target's arms / off the body
                trunk = (T.body & ~zone).astype(np.float32)
                keep = 1 - np.clip(remap(sa, mr[0], mr[1]), 0, 1) * (1 - trunk)
                R_[..., 3] *= keep
                if U_ is not None: U_[..., 3] *= keep      # the behind-arm fill obeys the same rule
            ls = lay.copy()
            if not (S.v == "profileL" and cls == "cloth_full" and S.flagged):   # profile bodysuit: the whole suit is sleeve-coloured; take all of it
                ls[..., 3] *= np.maximum(sa, (YY < S.J["shoulder_L"][1] + 0.06 * S.H).astype(np.float32))
            AF = remap(ls, ma[0], ma[1]); AF[..., 3] *= zone; A_ = over(AF, A_)
        bodyS = np.maximum(remap(S.body.astype(np.float32), mr[0], mr[1]), remap((S.body & S.arm).astype(np.float32), ma[0], ma[1])) > 0.5
        cov = np.maximum(remap(cover_s.astype(np.float32), mr[0], mr[1]), remap((cover_s & S.arm).astype(np.float32), ma[0], ma[1])) > 0.5
        uns = remap(unseen_s.astype(np.float32), mr[0], mr[1]) > 0.5
        a_r, a_a = R_[..., 3] > 0.3, A_[..., 3] > 0.3
        along = np.where(a_a, ma[2], mr[2]); across = np.where(a_a, ma[3], mr[3])
        res["mode"] = "fitted"
    else:
        if cls == "rigid_seg":
            bm = np.asarray(Image.open(G / src / f"{item}_bones_{v}_GW1.png"))
            segs = json.load(open(G / src / f"bind_{src}.json"))["items"][item]["bones"]
            R_ = np.zeros_like(lay); A_ = np.zeros_like(lay); bodyS = np.zeros(lay.shape[:2], bool); cov = bodyS.copy(); uns = bodyS.copy()
            for i, bn in enumerate(segs):
                if bn not in S.names: continue
                piece = (bm == i);
                if piece.sum() < 30: continue
                m = rigid_map(S, T, bn, piece.astype(np.float32))
                pr = rest.copy(); pr[..., 3] *= piece; pa = arm.copy(); pa[..., 3] *= piece
                R_ = over(R_, remap(pr, *m)); A_ = over(A_, remap(pa, *m))
                near = cv2.dilate(piece.astype(np.uint8), np.ones((41, 41), np.uint8)) > 0
                bodyS |= remap((S.body & near).astype(np.float32), *m) > 0.5
                cov |= remap((cover_s & piece).astype(np.float32), *m) > 0.5
        else:
            m = rigid_map(S, T, bone, lay[..., 3], scale)
            R_ = remap(rest, *m); A_ = remap(arm, *m)
            bodyS = remap(S.body.astype(np.float32), *m) > 0.5; cov = remap(cover_s.astype(np.float32), *m) > 0.5
            uns = remap(unseen_s.astype(np.float32), *m) > 0.5
        U_ = None; along = across = None; res["mode"] = "as-made (scale 1.0)"
    if U_ is not None:
        a = U_[..., 3:4]; R2 = R_.copy(); R2[..., :3] = U_[..., :3] * a + R_[..., :3] * (1 - a); R2[..., 3] = np.maximum(R_[..., 3], U_[..., 3]); R_ = R2
    item_t = (R_[..., 3] > 0.3) | (A_[..., 3] > 0.3)
    near = cv2.dilate(item_t.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    poke = T.body & ~T.lekku & ~bodyS & near & ~item_t
    poke &= cv2.dilate((cov | item_t).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    if cls not in ("cloth_full",) and not item in ("sleeves", "bracers", "gloves", "jacket"): poke &= ~T.arm     # arms legitimately pass over trunk items
    flt = item_t & ~T.body & bodyS
    hole = T.body & ~T.lekku & cov & ~item_t
    unseen = uns & ~item_t
    for k in ("poke", "flt", "hole"):
        m = locals()[k] if k != "flt" else flt
    clean = lambda m: cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    poke, flt, hole, unseen = clean(poke), clean(flt), clean(hole) & ~unseen, clean(unseen)
    res.update(rest=R_, arm=A_, item=item_t, poke=poke, float=flt, hole=hole, unseen=unseen, along=along, across=across)
    st = {"source_fragments_dropped_px": dropped, "item_px": int(item_t.sum()), "poke_px": int(poke.sum()), "float_px": int(flt.sum()), "hole_px": int(hole.sum()), "unseen_px": int(unseen.sum())}
    if along is not None:
        sel = item_t
        st["along_p5_p95"] = [round(float(np.percentile(along[sel], 5)), 3), round(float(np.percentile(along[sel], 95)), 3)] if sel.any() else None
        st["across_p5_p95"] = [round(float(np.percentile(across[sel], 5)), 3), round(float(np.percentile(across[sel], 95)), 3)] if sel.any() else None
        worst = np.maximum(np.abs(np.log(np.maximum(along, 1e-3))), np.abs(np.log(np.maximum(across, 1e-3))))
        st["stretch_gt12pct_frac"] = round(float((worst[sel] > np.log(1.12)).mean()), 3) if sel.any() else None
    res["stats"] = st
    return res


def footwear_hide(T):
    h = np.zeros(T.body.shape, np.float32); h[int(FLOOR - 0.075 * T.H):] = 1; h *= T.body & ~T.arm; return h


def compose(T, fits, order, band=None):
    cv = T.base.copy()
    if any(it == "boots" for it in order): cv[..., 3] *= 1 - footwear_hide(T)
    for it in order: cv = over(cv, fits[it]["rest"])
    arm = T.base.copy(); arm[..., 3] *= T.arm; cv = over(cv, arm)
    for it in order: cv = over(cv, fits[it]["arm"])
    if T.lekku.any():
        lk = T.base.copy(); lk[..., 3] *= T.lekku; cv = over(cv, lk)
    if band is not None: cv = over(cv, band)
    return cv


def save(a, p): Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGBA").save(p, optimize=True)


def diag_img(T, f):
    base = np.full((1024, 1024, 3), 0.97, np.float32); base[T.body] = 0.86
    base[f["item"]] = 0.55
    for k, c in (("hole", (0.85, 0.1, 0.85)), ("unseen", (0.95, 0.8, 0.05)), ("float", (0.0, 0.75, 0.85)), ("poke", (0.9, 0.1, 0.1))):
        base[f[k]] = c
    return base


def stretch_img(T, f):
    base = np.full((1024, 1024, 3), 0.97, np.float32); base[T.body] = 0.86
    if f["along"] is None: return None
    a, c = np.log(np.maximum(f["along"], 1e-3)), np.log(np.maximum(f["across"], 1e-3))
    s = np.where(np.abs(a) > np.abs(c), a, c); m = f["item"]
    g = np.clip(np.abs(s) / np.log(1.35), 0, 1)
    col = np.where((s > 0)[..., None], np.array([0.9, 0.15, 0.1]), np.array([0.1, 0.35, 0.9]))
    neutral = np.array([0.55, 0.55, 0.55])
    k = np.where(np.abs(s) > np.log(1.12), 0.35 + 0.65 * g, 0.0)[..., None]
    base[m] = (neutral * (1 - k) + col * k)[m]
    return base


def run_pair(src, tgt):
    out = FIT / f"{src}_on_{tgt}"; out.mkdir(parents=True, exist_ok=True)
    sbind = json.load(open(G / src / f"bind_{src}.json"))["items"]
    items = sorted(SETS[src], key=lambda k: sbind[k]["z"])
    report = {"source": src, "target": tgt, "items": {k: {"class": sbind[k]["class"], "views": {}} for k in items}}
    band = None
    for v in VIEWS:
        S, T = Body(src, v), Body(tgt, v)
        if tgt == "rassira": band = rgba(R / "equipment" / "layers" / f"band_rassira_s82001_{v}_GW1.png")
        fits = {}
        for it in items:
            e = sbind[it]; f = fit_item(S, T, src, it, e["class"], e.get("bone"))
            fits[it] = f; report["items"][it]["mode"] = f["mode"]; report["items"][it]["views"][v] = f["stats"]
            save(f["rest"], out / f"{it}_{v}_GW1.png")
            Image.fromarray((np.clip(f["arm"][..., 3], 0, 1) * 255).astype(np.uint8), "L").save(out / f"{it}_armband_{v}_GW1.png")
            lay = over(f["rest"], f["arm"]); save(lay, out / f"{it}_full_{v}_GW1.png")
            hide = footwear_hide(T) if it == "boots" else np.zeros((1024, 1024), np.float32)
            Image.fromarray((hide * 255).astype(np.uint8), "L").save(out / f"{it}_hide_{v}_GW1.png")
            save(compose(T, fits, [it], band), out / f"solo_{it}_{v}.png")
            Image.fromarray((diag_img(T, f) * 255).astype(np.uint8)).save(out / f"diag_{it}_{v}.png")
            si = stretch_img(T, f)
            if si is not None: Image.fromarray((si * 255).astype(np.uint8)).save(out / f"stretch_{it}_{v}.png")
            # full layer for the walk (rest + armband in one file, armband mask separate); the fitted rest layer is also
            # stored as the "under" layer so fabric beneath the arm stays when the arm swings away
            save(lay, out / f"{it}_{v}_GW1.png"); save(f["rest"], out / f"{it}_under_{v}_GW1.png")
        save(compose(T, fits, items, band), out / f"all_{v}.png")
        print(src, "->", tgt, v, {k: fits[k]["stats"] for k in items}, flush=True)
    bind = {"character": tgt, "source_outfit": src, "space": "GW1", "items": {}}
    for it in items:
        e = sbind[it]; ent = {"z": e["z"], "class": e["class"],
                              "layers": {v: f"fit/{src}_on_{tgt}/{it}_{v}_GW1.png" for v in VIEWS},
                              "armband": {v: f"fit/{src}_on_{tgt}/{it}_armband_{v}_GW1.png" for v in VIEWS},
                              "hide": {v: f"fit/{src}_on_{tgt}/{it}_hide_{v}_GW1.png" for v in VIEWS}}
        if "bone" in e: ent["bone"] = e["bone"]
        if "bones" in e: ent["bones"] = e["bones"]
        bind["items"][it] = ent
    (out / f"bind_{src}_on_{tgt}.json").write_text(json.dumps(bind, indent=1))
    (out / f"fit_report_{src}_on_{tgt}.json").write_text(json.dumps(report, indent=1))


if __name__ == "__main__":
    import os; pairs = [tuple(p.split(":")) for p in os.environ["FIT_PAIRS"].split(",")] if os.environ.get("FIT_PAIRS") else PAIRS
    for s, t in pairs: run_pair(s, t)
