"""Round 2 gear, step 2: cut the 10 mannequin-made gear sets (pd_sets_gen.py) and fit every piece by code onto all five
characters (no generation per character).

Cut  : chroma key. Pieces are drawn on a magenta-keyed copy of the mannequin (pd_sets_gen KEY); garment = figure
       pixels that are not magenta, clipped to the piece's body region, with magenta spill removed at the edges.
Fit  : pd_fit. Cloth (torso, gloves, trousers, boots) is tailored along/across every bone; rigid pieces (head piece,
       armour) are placed at real size with the manufactured size nearest the measured width (S 0.82 / M 1.00 /
       L 1.15 / XL 1.45).
Species variants (own mannequins, scale 1.0 on their own rig): the Togruta wears each set's montral-cut head piece,
       Rhowarr the crest-slot head piece and the open-finger claw gloves. Togruta lekku/montrals are drawn over the
       body gear (the montral head piece goes over them, its openings let them through); Rassira's band stays on top.
Outputs: paperdoll/sets/cut/{sid}[_{species}]/ (cut layers), paperdoll/sets/fit/{sid}/{ch}/ (fitted layers, composites,
         diagnostics), sets_fit_report.json, binds for the walk. Env SETS_ONLY=sid,sid ; SETS_STEP=cut|fit|all."""
import json, os, sys, time
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_gear_extract as X
import pd_fit as F
import pd_indep_fit as IF
import pd_sets_gen as SG

R = Path("E:/StarWars/visual-forge/paperdoll"); S_ = R / "sets"; CUT = S_ / "cut"; FIT = S_ / "fit"
VIEWS = F.VIEWS; CHARS = ["aero", "varon", "rassira", "togruta", "rhowarr"]
if os.environ.get("FIT_CHARS"): CHARS = os.environ["FIT_CHARS"].split(",")   # round 3 gowns: female characters only
SIZES = IF.SIZES
REGION = {"head": (-0.06, 0.31), "torso": (0.08, 0.86), "armor": (0.08, 0.64), "gloves": (0.33, 0.68),
          "trousers": (0.38, 1.02), "boots": (0.60, 1.02),
          "outer": (0.06, 1.02), "belt": (0.10, 0.74)}
Z = {"trousers": 20, "boots": 30, "torso": 40, "armor": 50, "outer": 55, "belt": 65, "gloves": 70, "head": 90}
MAN_IMG = {"human": R / "indep" / "pd_indep_mannequin_s87000_00.png",
           "togruta": S_ / "pd_sets_mannequin_togruta_s88000_00.png", "rhowarr": S_ / "pd_sets_mannequin_rhowarr_s88000_00.png",
           "human_f": S_ / "pd_sets_mannequin_female_s88000_00.png"}
MAN_RIG = {"human": "aero", "togruta": "togruta", "rhowarr": "rhowarr", "human_f": "rassira"}
VARIANT_FOR = {("togruta", "head"): "montral", ("rhowarr", "head"): "crest", ("rhowarr", "gloves"): "claw"}
SP_OF = {"montral": "togruta", "crest": "rhowarr", "claw": "rhowarr"}


def nearest_fill(rgb, good, where): return IF.nearest_fill(rgb, good, where)


_mcache = {}


def mannequin(kind):
    if kind in _mcache: return _mcache[kind]
    man = X.load(MAN_IMG[kind]); mm = X.mattes(man); rig = MAN_RIG[kind]
    ARM = np.asarray(Image.open(R / "occluders" / f"arms_{rig}_panel_mask.png").convert("L").resize((1536, 960))) > 127
    ARM = cv2.dilate(ARM.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    d = CUT / f"_mannequin_{kind}"; d.mkdir(parents=True, exist_ok=True)
    a = np.dstack([man.astype(np.uint8), (mm * 255).astype(np.uint8)])
    for v, im in X.gw1(a, rig).items():
        if not (d / f"mannequin_{v}_GW1.png").exists(): im.save(d / f"mannequin_{v}_GW1.png")   # parallel workers: write once
    # registration check: mannequin silhouette vs the character's approved base silhouette (GW1)
    iou = {}
    for v in VIEWS:
        mb = np.asarray(Image.open(d / f"mannequin_{v}_GW1.png"))[..., 3] > 127
        bb = F.Body(rig, v).body
        iou[v] = round(float((mb & bb).sum() / max(1, (mb | bb).sum())), 3)
    _mcache[kind] = (man, mm, ARM, rig, iou); return _mcache[kind]


def cut_piece(src_png, kind, piece, outdir):
    man, mm, ARM, rig, _ = mannequin(kind)
    ys = np.where(mm.any(1))[0]; top, bot = ys.min(), ys.max(); Hf = bot - top
    pc = X.load(src_png); pm = X.mattes(pc)
    rgb = pc.astype(np.uint8); hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    # figure = everything that is not the flat background: flood-fill the background from the panel borders with a
    # small neighbour tolerance (smooth gradients and floor shadows fill; garment outlines stop it). This keeps white
    # and pale cloth that a colour matte reads as background.
    sm = cv2.GaussianBlur(rgb, (3, 3), 0); fl = np.zeros((962, 1538), np.uint8); bgm = np.zeros((960, 1536), bool)
    for i in range(3):
        sub = np.ascontiguousarray(sm[:, i * 512:(i + 1) * 512]); msk = np.zeros((962, 514), np.uint8)
        for seed_ in ((2, 2), (509, 2), (2, 957), (509, 957), (256, 2)):
            if msk[seed_[1] + 1, seed_[0] + 1] == 0:
                cv2.floodFill(sub, msk, seed_, (0, 0, 0), (3, 3, 3), (3, 3, 3), 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
        bgm[:, i * 512:(i + 1) * 512] = msk[1:-1, 1:-1] > 0
    fg = ~bgm
    fg = cv2.morphologyEx(fg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    # background enclosed by the figure (between the legs, under an arm) is unreachable from the border: drop large
    # flat regions that match the background colour
    bgc = np.median(pc[:8].reshape(-1, 3), 0)
    flat = fg & (np.abs(pc - bgc).sum(-1) < 15) & (hsv[..., 1] < 20)
    n_, lab_, st_, _ = cv2.connectedComponentsWithStats(flat.astype(np.uint8), 4)
    keyish = (hsv[..., 0] >= 132) & (hsv[..., 0] <= 172) & (hsv[..., 1] > 50)
    for k_ in range(1, n_):
        if st_[k_, cv2.CC_STAT_AREA] <= 300: continue
        x_, y_, w_, h_ = st_[k_, :4]; sl = (slice(max(0, y_ - 3), y_ + h_ + 3), slice(max(0, x_ - 3), x_ + w_ + 3))
        comp = lab_[sl] == k_; ring = (cv2.dilate(comp.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0) & ~comp
        lum = pc[sl].mean(-1)[comp]
        if keyish[sl][ring].mean() > 0.3 or lum.std() < 2.5:   # walled in by limbs, or dead-flat (no cloth shading)
            fg[sl] &= ~comp
    pm = pm | (fg & (cv2.dilate(pm.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)) | fg
    # chroma key: the mannequin is magenta (hue ~150 on OpenCV's 0-180 scale); every non-magenta figure pixel is garment
    key = (hsv[..., 0] >= 132) & (hsv[..., 0] <= 172) & (hsv[..., 1] > 50) & (hsv[..., 2] > 30)
    # dark plum / purple / wine cloth shares the key's hue: the mannequin's green/max(red,blue) is ~0.1 even in shadow,
    # such cloth is 0.3-0.5. Dark pixels well above the mannequin's ratio are cloth, not key (bright edge fringe stays key).
    gr = rgb[..., 1].astype(np.float32) / np.maximum(1, rgb[..., [0, 2]].max(-1).astype(np.float32))
    key &= ~((hsv[..., 2] < 120) & (gr > 0.25))
    # crimson / wine / violet cloth: the mannequin's blue/red is 0.85-1.03; crimson is 0.26-0.75
    br = rgb[..., 2].astype(np.float32) / np.maximum(1, rgb[..., 0].astype(np.float32))
    key &= (br > 0.72) & (br < 1.3)
    m = pm & ~key
    r0, r1 = REGION[piece]
    reg = np.zeros_like(m); reg[max(0, int(top + r0 * Hf)):min(960, int(top + r1 * Hf))] = True
    if piece == "gloves": reg &= cv2.dilate(ARM.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0
    m = X.clean(m & reg)
    # (no background-white filter: the matte already excludes the background, and white garments must survive)
    m &= ~key; m = X.clean(m, close=5); m &= ~key   # clean() fills small enclosed holes: never with key pixels
    if os.environ.get("GROUND_CLEAN") and piece in ("outer", "boots", "trousers", "torso"):
        # round 3 gowns: the generator draws a pale floor line under hems/shoes; drop light near-neutral pixels and thin
        # horizontal runs in the lowest band of the mask (silver embroidery higher up is untouched)
        ys = np.where(m.any(1))[0]
        if len(ys):
            y1 = ys.max(); band = np.zeros_like(m); band[max(0, y1 - int(0.035 * Hf)):y1 + 1] = True
            f0 = rgb.astype(np.int16); lightn = (f0.min(-1) > 140) & ((f0.max(-1) - f0.min(-1)) < 28)
            thick = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 1), np.uint8)) > 0
            m &= ~(band & (lightn | ~thick)); m = X.clean(m)
    # despill: garment pixels next to the key lose their magenta cast (R and B pulled down toward G)
    edge = m & (cv2.dilate(key.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    f_ = rgb.astype(np.float32); mn = np.minimum(f_[..., 0], f_[..., 2]); sp = np.clip(mn - f_[..., 1], 0, None)
    for c in (0, 2): f_[..., c] = np.where(edge, f_[..., c] - 0.85 * sp, f_[..., c])
    rgb = np.clip(f_, 0, 255).astype(np.uint8)
    alpha = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0) * m
    lay = np.dstack([rgb, (alpha * 255).astype(np.uint8)])
    outdir.mkdir(parents=True, exist_ok=True)
    Image.fromarray(lay, "RGBA").save(outdir / f"{piece}_panel.png")
    for v, im in X.gw1(lay, rig).items(): im.save(outdir / f"{piece}_{v}_GW1.png")
    if piece == "gloves": ab = m.copy()
    elif piece in ("torso", "armor", "outer"): ab = m & ARM
    else: ab = np.zeros_like(m)
    abl = np.dstack([np.zeros_like(rgb), (ab * 255).astype(np.uint8)])
    for v, im in X.gw1(abl, rig).items(): im.getchannel("A").save(outdir / f"{piece}_armband_{v}_GW1.png")
    if piece in ("torso", "outer"):
        shape = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
        hole = shape & ARM
        if (m & ~ARM).any():
            fl = cv2.GaussianBlur(nearest_fill(rgb, m & ~ARM, hole), (0, 0), 4)
            fill = np.where(hole[..., None], fl, rgb)     # blur only the invented behind-arm fill, never the garment
            ul = np.dstack([fill, ((hole | (m & ~ARM)) * 255).astype(np.uint8)])
            for v, im in X.gw1(ul, rig).items(): im.save(outdir / f"{piece}_under_{v}_GW1.png")
    return {"panel_px": int(m.sum())}


def gen_png(sid, piece, seed, variant=None):
    nm = f"{sid}_{piece}" + (f"_{variant}" if variant else "")
    return R / SG.STAGE / f"pd_{SG.STAGE}_{nm}_s{seed}_00.png"


def cut(sids):
    st = {"mannequins": {}}
    for k in MAN_IMG:
        if MAN_IMG[k].exists(): st["mannequins"][k] = {"iou_vs_base": mannequin(k)[4], "rig": MAN_RIG[k]}
    for n, (sid, S) in enumerate(SG.SETS.items(), 1):
        if sid not in sids: continue
        seed = SG.SEED0 + n; st[sid] = {}
        for piece in SG.KIND:
            if piece in S: st[sid][piece] = cut_piece(gen_png(sid, piece, seed), base_kind(sid), piece, CUT / sid)
        for vk, (piece, sp, _) in SG.VARIANT.items():
            if piece not in S or not gen_png(sid, piece, seed, vk).exists(): continue   # variant not generated (species not targeted)
            st[sid][f"{piece}_{vk}"] = cut_piece(gen_png(sid, piece, seed, vk), sp, piece, CUT / f"{sid}_{sp}")
    return st


def base_kind(sid): return "human_f" if SG.SETS[sid].get("sex") == "f" else "human"


class SBody(F.Body):
    """A mannequin as the fit source: its own species rig/registration/arm occluder, its own plate as the silhouette."""
    def __init__(self, kind, v):
        rig = MAN_RIG[kind]; super().__init__(rig, v); self.ch = f"mannequin_{kind}"
        self.base = F.rgba(CUT / f"_mannequin_{kind}" / f"mannequin_{v}_GW1.png"); self.body = self.base[..., 3] > 0.5
        self.arm = cv2.dilate((F.P.gw1_mask(rig, v) & self.body).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        if kind != "togruta": self.lekku = np.zeros_like(self.body)
        else: self.lekku = self.lekku & self.body
        self.wbody = self.body & ~self.lekku
        self._label(); self._widths()


_ratio = {}


def size_for(ch, bone, kind="human"):
    """size vs the mannequin the piece was made on (heads vs that mannequin's character: the mannequin heads lost the ears)"""
    if (ch, bone, kind) not in _ratio:
        Tf = F.Body(ch, "front"); ref = F.Body(MAN_RIG[kind], "front") if bone == "head" else SBody(kind, "front")
        _ratio[(ch, bone, kind)] = IF.run_width(Tf, bone) / IF.run_width(ref, bone)
    r = _ratio[(ch, bone, kind)]
    return min(SIZES, key=lambda z: abs(SIZES[z] - r)), round(r, 3)


def shoe_hide(T, f):
    """footwear hide mask. Default (boots): everything from the ankle down. SLIPPER_HIDE=1 (round 3 gowns: slippers,
    heels, sandals): only the body under the footwear's own silhouette (+3 px), so the bare shin above a low shoe stays."""
    h = F.footwear_hide(T)
    if os.environ.get("SLIPPER_HIDE"):
        h = h * (cv2.dilate(f["item"].astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
    return h


def compose(T, fits, band=None, head_over_lekku=False):
    order = sorted(fits, key=lambda k: Z[k])
    cv = T.base.copy()
    if "boots" in fits: cv[..., 3] *= 1 - shoe_hide(T, fits["boots"])
    for it in order:
        if not (head_over_lekku and it == "head"): cv = F.over(cv, fits[it]["rest"])
    arm = T.base.copy(); arm[..., 3] *= T.arm; cv = F.over(cv, arm)
    for it in order: cv = F.over(cv, fits[it]["arm"])
    if T.lekku.any():
        lk = T.base.copy(); lk[..., 3] *= T.lekku; cv = F.over(cv, lk)
    if head_over_lekku and "head" in fits: cv = F.over(cv, fits["head"]["rest"])
    if band is not None: cv = F.over(cv, band)
    return cv


def score(st): return 2 * st["poke_px"] + st["float_px"] + st["hole_px"]


def fit(sids):
    F.G = CUT; F.KEEP_WHITE = True
    report = {"sizes": SIZES, "sets": {}}
    srcb = {}
    for n, (sid, S) in enumerate(SG.SETS.items(), 1):
        if sid not in sids: continue
        t0 = time.time(); rs = report["sets"][sid] = {"title": S["title"], "targets": {}}
        pieces = [p for p in SG.KIND if p in S]
        for ch in CHARS:
            od = FIT / sid / ch; od.mkdir(parents=True, exist_ok=True)
            rc = rs["targets"][ch] = {"pieces": {}}
            for v in VIEWS:
                T = F.Body(ch, v)
                band = F.rgba(R / "equipment" / "layers" / f"band_rassira_s82001_{v}_GW1.png") if ch == "rassira" else None
                fits = {}
                for p in pieces:
                    cls, bone = SG.KIND[p]; var = VARIANT_FOR.get((ch, p))
                    kind = SP_OF[var] if var else base_kind(sid)
                    src = f"{sid}_{kind}" if var else sid
                    key = (kind, v)
                    if key not in srcb: srcb[key] = SBody(kind, v)
                    if cls == "rigid" and not var: sz, ratio = size_for(ch, bone, kind); sc = SIZES[sz]
                    else: sz, ratio, sc = ("own-species" if var else "fitted"), None, 1.0
                    try:
                        f = F.fit_item(srcb[key], T, src, p, cls, bone, scale=sc)
                    except TypeError:   # empty cut layer in this view (nothing survived the key): record it, draw nothing
                        z4 = np.zeros((1024, 1024, 4), np.float32); zb = np.zeros((1024, 1024), bool)
                        f = {"rest": z4, "arm": z4.copy(), "item": zb, "poke": zb, "float": zb, "hole": zb, "unseen": zb,
                             "along": None, "across": None, "stats": {"empty_cut": True}}
                    if p == "gloves":   # detached glove fragments that land off the target's body (far hand seen in profile) are dropped
                        near = cv2.dilate(T.body.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
                        n_, lab_ = cv2.connectedComponents(f["item"].astype(np.uint8), connectivity=8)
                        for k_ in range(1, n_):
                            c_ = lab_ == k_
                            if not (c_ & near).any():
                                for q in ("rest", "arm"): f[q][..., 3] *= ~c_
                                f["item"] &= ~c_
                    fits[p] = f
                    e = rc["pieces"].setdefault(p, {"class": cls, "size": sz, "width_ratio": ratio, "variant": var, "views": {}})
                    e["views"][v] = f["stats"]
                    if ch == "togruta":
                        head_lk = T.lekku & (F.YY < T.J["neck"][1])
                        e.setdefault("montral_overlap_px", 0)
                        e["montral_overlap_px"] += int((head_lk & cv2.dilate(f["item"].astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)).sum())
                    if band is not None:
                        e.setdefault("band_overlap_px", 0); e["band_overlap_px"] += int(((band[..., 3] > 0.3) & f["item"]).sum())
                    F.save(F.over(f["rest"], f["arm"]), od / f"{p}_{v}_GW1.png")
                    Image.fromarray((np.clip(f["arm"][..., 3], 0, 1) * 255).astype(np.uint8), "L").save(od / f"{p}_armband_{v}_GW1.png")
                    F.save(f["rest"], od / f"{p}_under_{v}_GW1.png")
                    hide = shoe_hide(T, f) if p == "boots" else np.zeros((1024, 1024), np.float32)
                    Image.fromarray((hide * 255).astype(np.uint8), "L").save(od / f"{p}_hide_{v}_GW1.png")
                    if v == "front":
                        Image.fromarray((F.diag_img(T, f) * 255).astype(np.uint8)).save(od / f"diag_{p}_front.png")
                        si = F.stretch_img(T, f)
                        if si is not None: Image.fromarray((si * 255).astype(np.uint8)).save(od / f"stretch_{p}_front.png")
                hol = ch == "togruta"
                F.save(compose(T, fits, band, hol), od / f"set_{v}.png")
                # combined diagnostics for the whole set (union of problem marks)
                dg = np.full((1024, 1024, 3), 0.97, np.float32); dg[T.body] = 0.86
                for f in fits.values(): dg[f["item"]] = 0.55
                for k_, c in (("hole", (0.85, 0.1, 0.85)), ("float", (0.0, 0.75, 0.85)), ("poke", (0.9, 0.1, 0.1))):
                    for f in fits.values(): dg[f[k_]] = c
                Image.fromarray((dg * 255).astype(np.uint8)).save(od / f"diag_set_{v}.png")
            # walk bind (any character; the walk itself currently exists for Aero)
            wb = {"character": ch, "source": f"gear set {sid} (mannequin-made, code-fitted)", "space": "GW1", "items": {}}
            for p in pieces:
                cls, bone = SG.KIND[p]
                ent = {"z": Z[p], "class": cls, "size": rc["pieces"][p]["size"], "variant": rc["pieces"][p]["variant"],
                       "layers": {v: f"sets/fit/{sid}/{ch}/{p}_{v}_GW1.png" for v in VIEWS},
                       "armband": {v: f"sets/fit/{sid}/{ch}/{p}_armband_{v}_GW1.png" for v in VIEWS},
                       "hide": {v: f"sets/fit/{sid}/{ch}/{p}_hide_{v}_GW1.png" for v in VIEWS}}
                if bone: ent["bone"] = bone
                wb["items"][p] = ent
            (od / f"bind_{sid}_{ch}.json").write_text(json.dumps(wb, indent=1))
            print(sid, ch, f"{time.time() - t0:.0f}s", flush=True)
        (FIT / sid / "fit_report.json").write_text(json.dumps({"sizes": SIZES, "set": sid, **rs}, indent=1))
    return report


if __name__ == "__main__":
    only = os.environ.get("SETS_ONLY"); sids = only.split(",") if only else list(SG.SETS)
    step = os.environ.get("SETS_STEP", "all")
    if step in ("all", "cut"):
        st = cut(sids); CUT.mkdir(parents=True, exist_ok=True)
        tag = "_".join(sids) if len(sids) < 4 else "all"
        (CUT / f"cut_stats_{tag}.json").write_text(json.dumps(st, indent=1)); print(json.dumps(st["mannequins"]))
    if step in ("all", "fit"): fit(sids)
