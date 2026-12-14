"""Starter-outfit gear cut, step 2: item layers from the APPROVED concept + isolation fits.

Per character (panel space 1536x960, then GW1 per view):
  C   = concept outfit mask: pixels where the approved concept differs from the bare base (inside the concept matte).
  M_i = isolation mask of item i: pixels where its isolation fit differs from the bare base (inside the fit's matte).
  Visible ownership: every concept-outfit pixel belongs to the highest-z item whose (dilated) isolation mask holds it;
  unclaimed outfit pixels go to the nearest item mask (distance <= 18 px).
  Item layer i = (visible pixels of i, concept colours)  U  (M_i pixels covered in the concept by a higher item,
  isolation-fit colours: the hidden part needed when the upper item moves or is unequipped).
Approved concept pixels are never repainted; bases and concepts are never modified.
Checks: full stack over base == concept inside C (restore check); each item alone over base (equip/unequip).
Outputs: paperdoll/gear/{ch}/{item}_panel.png, {item}_{view}_GW1.png, gear_{ch}.json."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_normalize as N
import pd_gear_cut as C

R = Path("E:/StarWars/visual-forge/paperdoll"); OUT = R / "gear"
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
VIEWS = ("front", "profileL", "rear")
T = 26
# expected vertical extent of each item (fractions of the figure height from its top); keeps line drift elsewhere out
REGION = {"hair": (-0.03, 0.20), "trousers": (0.40, 1.01), "boots": (0.60, 1.01), "tunic": (0.10, 0.68), "belt": (0.38, 0.60),
          "bodysuit": (0.10, 1.01), "chestplate": (0.10, 0.52), "bracers": (0.25, 0.64), "harness": (0.12, 0.62),
          "cape": (0.10, 1.01), "leggings": (0.42, 1.01), "bodice": (0.10, 0.60), "sleeves": (0.12, 0.64),
          "skirt": (0.38, 1.01), "hipchain": (0.40, 0.64), "undersuit": (0.08, 1.01), "legarmour": (0.42, 0.97),
          "feet": (0.80, 1.01), "chest": (0.06, 0.60), "gauntlets": (0.28, 0.70), "pauldrons": (0.05, 0.42)}
HAND_ITEMS = {"gauntlets", "bracers", "sleeves"}
FOOTWEAR = {"boots"}
OVER_ARM = {"tunic", "bodysuit", "undersuit", "sleeves", "cape", "gauntlets", "bracers", "pauldrons", "hair", "chest", "chestplate", "harness"}
CLOTHLIKE = {"bodysuit", "undersuit", "trousers", "leggings", "tunic", "bodice", "skirt", "cape"}          # hides the bare foot below the ankle (Rhowarr's "feet" leave the toe claws exposed)
REGION_CH = {("rassira", "hair"): (-0.03, 0.62)}


def load(p): return np.asarray(Image.open(p).convert("RGB").resize((1536, 960), Image.LANCZOS)).astype(np.int16)


def mattes(img):
    m = np.concatenate([N.matte(img[:, i * 512:(i + 1) * 512].astype(np.uint8)) > 128 for i in range(3)], 1)
    # pixels enclosed by the figure that the background matte dropped (light speculars, pale cloth): any pixel that is
    # not exactly background-toned inside a 21 px closing of the matte is figure
    bg = np.median(img[:8].reshape(-1, 3), 0)
    notbg = np.abs(img - bg).sum(-1) > 10
    closed = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))) > 0
    return m | (closed & notbg)


def clean(m, close=9, min_area=300):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= min_area
    m = keep[lab].astype(np.uint8)
    # fill enclosed holes smaller than ~2500 px (garment interiors that matched the base colour by chance)
    inv = 1 - m; n, lab, st, _ = cv2.connectedComponentsWithStats(inv, 4)
    holes = np.zeros(n, bool); holes[1:] = st[1:, cv2.CC_STAT_AREA] < 2500
    for k in range(1, n):
        x, y, w, h = st[k, :4]
        if x == 0 or y == 0 or x + w >= m.shape[1] or y + h >= m.shape[0]: holes[k] = False
    return (m.astype(bool) | holes[lab])


def gw1(layer, ch):
    reg = REG["characters"][ch]; outs = {}
    for i, vw in enumerate(VIEWS):
        t = reg["views"][vw]["panelToGW1"]; s = t["scale"]
        pl = Image.fromarray(layer[:, i * 512:(i + 1) * 512], "RGBA").resize((round(512 * s), round(960 * s)), Image.LANCZOS)
        cv_ = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); cv_.paste(pl, (t["dx"], t["dy"]), pl); outs[vw] = cv_
    return outs


def run(ch):
    od = OUT / ch; od.mkdir(parents=True, exist_ok=True)
    base = load(R / "bases" / f"pd_bases_{ch}_s{C.SEL[ch]}_00.png")
    concept = load(R / "outfits" / f"pd_outfits_{ch}_s{C.CONCEPT[ch]}_00.png")
    bm, cm = mattes(base), mattes(concept)
    global bm_
    bm_ = bm
    cm = clean(cm, 5, 50)     # fill matte pin-holes (specular highlights close to the background tone)
    rawc = np.abs(concept - base).sum(-1).astype(np.float32)
    Cmask = clean(((rawc > T) & (cv2.GaussianBlur(rawc, (9, 9), 0) > 40) & cm) | (cm & ~bm), 7)
    # body pixels that merely shifted a few px in the concept (hands, face) are not gear: concept matches the base
    # somewhere within +-5 px
    best_shift = np.full(Cmask.shape, 1e9, np.float32)
    for dy in range(-5, 6, 1):
        for dx in range(-5, 6, 1):
            sh = np.roll(np.roll(base, dy, 0), dx, 1)
            best_shift = np.minimum(best_shift, np.abs(concept - sh).sum(-1).astype(np.float32))
    lb_ = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32); lc_ = cv2.cvtColor(concept.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    ys_ = np.where(bm[:, 512:1024].any(1))[0]; t_, b_ = ys_.min(), ys_.max()
    bnd = bm.copy(); bnd[:int(t_ + 0.55 * (b_ - t_))] = False; bnd[int(t_ + 0.62 * (b_ - t_)):] = False
    sref = np.median(lb_[bnd], 0)
    skinlike = (np.linalg.norm((lc_ - sref)[..., 1:], axis=-1) < 16) & (lc_[..., 0] > 0.55 * sref[0])   # only skin can be "shifted body"
    shifted_body = cv2.morphologyEx(((best_shift < 24) & bm & skinlike).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    Cmask &= ~shifted_body
    am = R / "occluders" / f"arms_{ch}_panel_mask.png"
    global ARM
    ARM = (cv2.dilate((np.asarray(Image.open(am).convert("L")) > 127).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) if am.exists() else np.zeros((960, 1536), bool)
    global ARM_OUTSIDE
    ARM_OUTSIDE = ~bm_
    lk = R / "occluders" / f"lekku_{ch}_panel_mask.png"
    lekku = np.asarray(Image.open(lk).convert("L")) > 127 if lk.exists() else np.zeros(Cmask.shape, bool)
    items = sorted(C.ITEMS[ch].items(), key=lambda kv: kv[1][1])
    iso, M, skin_iso = {}, {}, {}
    for it, (d, z, kind) in items:
        g = load(R / "gear_iso" / f"pd_gear_iso_{ch}_{it}_s{C.SEED}_00.png"); iso[it] = g
        gm = clean(mattes(g), 5, 50)
        raw = np.abs(g - base).sum(-1).astype(np.float32)
        sm = cv2.GaussianBlur(raw, (9, 9), 0)
        m = ((raw > T) & (sm > 48) & gm) | (gm & ~bm)                   # thin line drift blurs below 48
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)).astype(bool)
        y0f, y1f = REGION_CH.get((ch, it), REGION[it])
        for i in range(3):
            sl = slice(i * 512, (i + 1) * 512); ys = np.where(bm[:, sl].any(1))[0]; top, bot = ys.min(), ys.max(); h = bot - top
            m[:max(0, int(top + y0f * h)), sl] = False; m[min(960, int(top + y1f * h)):, sl] = False
        m = clean(m)
        if it != "hair": m &= ~lekku
        M[it] = m
        li_ = cv2.cvtColor(g.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32); skin_iso[it] = li_
    Cmask &= ~lekku
    labc = cv2.cvtColor(concept.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    bl = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    ys = np.where(bm[:, 512:1024].any(1))[0]; top, bot = ys.min(), ys.max(); hh = bot - top
    band = bm.copy(); band[:int(top + 0.55 * hh)] = False; band[int(top + 0.62 * hh):] = False
    skin_ref = np.median(bl[band], 0)
    # rig zones: hands and the face (below the cranial top, above the neck) are body; skin-coloured pixels there never
    # become gear unless the item's own isolation mask holds them (the concept re-rendered hands/face slightly differently from the base)
    rig = json.load(open(R / "rig" / f"rig_{ch}.json")); Hpx = REG["characters"][ch]["heightCm"] * REG["pxPerCm"]
    zone = np.zeros(Cmask.shape, np.uint8)
    for i, vw in enumerate(VIEWS):
        t = REG["characters"][ch]["views"][vw]["panelToGW1"]; J = rig["views"][vw]["joints"]
        P = lambda q: (int(round((q[0] - t["dx"]) / t["scale"] + i * 512)), int(round((q[1] - t["dy"]) / t["scale"])))
        r = int(0.055 * Hpx / t["scale"])
        for sd in "LR":
            a, b = np.array(J[f"wrist_{sd}"]), np.array(J[f"hand_tip_{sd}"])
            for u in np.linspace(0.15, 1.25, 8): cv2.circle(zone, P(a + u * (b - a)), r, 1, -1)   # hands (cuffs stay gear)
        nx, ny = P(J["neck"]); zone[:ny, i * 512:(i + 1) * 512] = 2                                   # head
    for it_ in list(skin_iso):
        li_ = skin_iso[it_]; skin_iso[it_] = (np.linalg.norm((li_ - skin_ref)[..., 1:], axis=-1) < 24) & (li_[..., 0] > 0.45 * skin_ref[0])
    skin_z = (np.linalg.norm((labc - skin_ref)[..., 1:], axis=-1) < 24) & (labc[..., 0] > 0.45 * skin_ref[0])
    skin_zd = (cv2.dilate(skin_z.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & bm   # hand outline goes with the hand; outside the bare silhouette nothing is body
    # visible ownership: among items whose (dilated) isolation mask holds the pixel, the one whose isolation-fit colour
    # best matches the approved concept colour there (small bias toward higher z, which sits on top)
    names = [it for it, _ in items]
    cost = np.full((len(names),) + Cmask.shape, 1e9, np.float32)
    for k, it in enumerate(names):
        dil = cv2.dilate(M[it].astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
        li = cv2.cvtColor(iso[it].astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
        dist = cv2.GaussianBlur(np.linalg.norm(li - labc, axis=-1), (7, 7), 0)
        if it == "hair":   # head zone: hair-coloured pixels of the hair isolation mask (crown sample)
            ys_h = np.where(M[it].any(1))[0]
            crown = M[it].copy(); crown[int(ys_h.min() + 0.25 * (ys_h.max() - ys_h.min()) if len(ys_h) else 0):] = False
            crown &= Cmask
            hmed = np.median(labc[crown], 0) if crown.any() else labc[M[it]].mean(0)
            hairlike = np.linalg.norm(labc - hmed, axis=-1) < 40
            hairlike = cv2.morphologyEx(hairlike.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0
            ok_ = dil & Cmask & M[it] & (hairlike | (zone != 2))
        elif it in HAND_ITEMS: ok_ = dil & Cmask & ((zone == 0) | ((zone == 1) & M[it]))
        else: ok_ = dil & Cmask & ((zone == 0) | ~skin_zd)
        cost[k][ok_] = dist[ok_]
    best = cost.min(0)
    owner = np.full(Cmask.shape, -1, np.int16)
    for k in range(len(names)):                       # ascending z: highest z within tolerance of the best match wins
        owner[(cost[k] < 1e8) & (cost[k] <= best + 10)] = k
    un = Cmask & (owner < 0)
    if un.any():
        dists = np.stack([cv2.distanceTransform((~M[it]).astype(np.uint8), cv2.DIST_L2, 5) for it in names], 0)
        near = dists.argmin(0); ok = un & (dists.min(0) <= 60) & ((zone == 0) | ~skin_zd)
        owner[ok] = near[ok]
    # skin stays with the body: concept pixels that read as this character's skin are not gear
    # (skipped for an item whose own colour is close to the skin colour)
    skin = cv2.morphologyEx((np.linalg.norm((labc - skin_ref)[..., 1:], axis=-1) < 14) & (np.abs(labc[..., 0] - skin_ref[0]) < 70).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    for k, it in enumerate(names):
        mine = owner == k
        if mine.sum() and np.linalg.norm((np.median(labc[mine], 0) - skin_ref)[1:]) > 18: owner[mine & skin & bm & (zone > 0)] = -1
    meta = {"character": ch, "concept": f"outfits/pd_outfits_{ch}_s{C.CONCEPT[ch]}_00.png",
            "base": f"bases/pd_bases_{ch}_s{C.SEL[ch]}_00.png", "iso_seed": C.SEED, "T": T,
            "outfit_px": int(Cmask.sum()), "unassigned_px": int((Cmask & (owner < 0)).sum()), "items": {}}
    stack = base.astype(np.float32).copy(); front_parts = []; hides = []
    near_bg = cv2.dilate((~bm).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    skin_b = (np.linalg.norm((bl - skin_ref)[..., 1:], axis=-1) < 22) & bm
    for k, (it, (d, z, kind)) in enumerate(items):
        vis = owner == k
        higher = np.isin(owner, list(range(k + 1, len(names))))
        hidden = M[it] & higher & ~vis & ~((zone > 0) & skin_iso[it]) & ~((zone == 1) & (it not in HAND_ITEMS) & skin_iso[it])
        a = (vis | hidden)
        # garments continue behind the arms: everything of a cloth item inside the (dilated) arm region that is not
        # its own arm band (sleeve) is re-filled from the surrounding fabric, so the hand / arm leaves no hole or
        # fragments when it swings away (arms and arm bands are drawn over it)
        armzone = cv2.dilate((ARM | ((zone == 1) & skin_zd)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        own_band = vis & ARM
        if it in CLOTHLIKE:
            shape = cv2.morphologyEx((a | (armzone & ~ARM_OUTSIDE)).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
            shape &= cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
            under = shape & armzone & own_band          # fabric continuing beneath the item's own sleeve
            arm_holes = shape & armzone & ~own_band
        else:
            under = np.zeros_like(a)
            arm_holes = (cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))) > 0) & ~a & (ARM | ((zone == 1) & skin_zd))
        fill_rgb = None
        if (arm_holes.any() or under.any()) and it not in HAND_ITEMS and it != "hair":
            src = np.where(vis[..., None], concept, iso[it]).astype(np.uint8)
            from scipy import ndimage as ndi
            good = a & ~arm_holes & ~under & ~ARM       # only the item's own fabric outside the arm may seed the fill
            if good.any():                              # ... and only pixels close to its typical colour (no edge glints)
                ls = cv2.cvtColor(src, cv2.COLOR_RGB2LAB).astype(np.float32)
                good &= np.linalg.norm(ls - np.median(ls[good], 0), axis=-1) < 38
            _, (iy, ix) = ndi.distance_transform_edt(~good, return_indices=True)
            near = src[iy, ix]
            fill_rgb = cv2.GaussianBlur(near.astype(np.float32), (0, 0), 4)
            fill_rgb = np.where(good[..., None], src, fill_rgb).astype(np.uint8)
            a = a | arm_holes
            if under.any():
                ua = cv2.GaussianBlur(under.astype(np.float32) * 255, (3, 3), 0).astype(np.uint8)
                Image.fromarray(np.dstack([fill_rgb, ua]), "RGBA").save(od / f"{it}_under_panel.png")
                for vw, im in gw1(np.dstack([fill_rgb, ua]), ch).items(): im.save(od / f"{it}_under_{vw}_GW1.png")
        if it == "hair":   # drop thin face-outline fragments the isolation edit redrew
            a = cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
        rgb = np.where(vis[..., None], concept, iso[it]).astype(np.uint8)
        if fill_rgb is not None: rgb = np.where(arm_holes[..., None], fill_rgb, rgb)
        alpha = cv2.GaussianBlur(a.astype(np.float32) * 255, (3, 3), 0)
        alpha[~cv2.dilate(a.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)] = 0
        layer = np.dstack([rgb, alpha.astype(np.uint8)])
        # hide mask: body pixels this item covers (skin slivers along its edges; the bare foot for footwear)
        hide = cv2.dilate(a.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        hide &= skin_b & (zone == 0) & near_bg      # only thin slivers on the silhouette edge, never interior skin
        if it == "hair": hide[:] = False
        if it in FOOTWEAR:
            for i in range(3):
                sl = slice(i * 512, (i + 1) * 512); ys = np.where(bm[:, sl].any(1))[0]; top, bot = ys.min(), ys.max()
                foot = np.zeros_like(hide); foot[int(bot - 0.075 * (bot - top)):, sl] = True
                hide |= foot & bm
        hide &= ~a
        hide_img = (hide * 255).astype(np.uint8)
        Image.fromarray(hide_img, "L").save(od / f"{it}_hide_panel.png")
        for vw, im in gw1(np.dstack([hide_img] * 4), ch).items(): im.getchannel("A").save(od / f"{it}_hide_{vw}_GW1.png")
        hides.append(hide)
        # arm band: pixels of this item drawn ABOVE the body's arms (sleeves, bracers, gauntlets: visible inside the arm region)
        # (legwear and footwear never sit over the arms; the cape lies over the arm but rides the torso: see bind)
        armband = ((vis & ARM) if it in OVER_ARM else np.zeros_like(vis)) | ((hidden & ARM) if it in HAND_ITEMS else np.zeros_like(vis))
        armband &= ~arm_holes
        if it not in HAND_ITEMS: armband &= (zone != 1)     # only hand-worn items sit over the hands
        armband = cv2.morphologyEx(armband.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        armband_img = (armband * 255).astype(np.uint8)
        Image.fromarray(armband_img, "L").save(od / f"{it}_armband_panel.png")
        for vw, im in gw1(np.dstack([armband_img] * 3 + [armband_img]), ch).items(): im.getchannel("A").save(od / f"{it}_armband_{vw}_GW1.png")
        Image.fromarray(layer, "RGBA").save(od / f"{it}_panel.png")
        for vw, im in gw1(layer, ch).items(): im.save(od / f"{it}_{vw}_GW1.png")
        af = alpha[..., None] / 255.0 * (~armband)[..., None]; stack = rgb * af + stack * (1 - af)
        front_parts.append((rgb, alpha[..., None] / 255.0 * armband[..., None]))
        meta["items"][it] = {"z": z, "binding": kind, "description": d, "visible_px": int(vis.sum()), "hidden_px": int(hidden.sum()),
                             "iso_fit": f"gear_iso/pd_gear_iso_{ch}_{it}_s{C.SEED}_00.png"}
    # arms (and hands) are drawn over the gear stack, as in the studio / game renderer
    hid = np.any(hides, 0) if hides else np.zeros(ARM.shape, bool)
    bgc = np.median(base[:8].reshape(-1, 3), 0)
    af = (ARM & ~hid & bm)[..., None] * 1.0; stack = base * af + stack * (1 - af)   # the arm layer carries the base alpha
    # body pixels hidden by worn items and not covered by any item -> background
    cover = np.zeros(ARM.shape, bool)
    for it_ in names: cover |= np.asarray(Image.open(od / f"{it_}_panel.png"))[..., 3] > 127
    stack[hid & ~cover] = bgc
    import os
    if os.environ.get("GDEBUG"): np.savez_compressed(od / "debug.npz", C=Cmask, owner=owner, hid=hid, cover=cover, bm=bm, cm=cm, zone=zone)
    for rgb_, af_ in front_parts: stack = rgb_ * af_ + stack * (1 - af_)
    # restore check: whole stack over base vs approved concept, inside the outfit mask
    inner = cv2.erode(Cmask.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (owner >= 0)
    meta["restore_check_meanabs_in_outfit"] = round(float(np.abs(stack - concept)[inner].mean()), 3)
    Image.fromarray(stack.astype(np.uint8)).save(od / "stack_check_panel.png")
    (od / f"gear_{ch}.json").write_text(json.dumps(meta, indent=1))
    print(ch, {k: (v["visible_px"], v["hidden_px"]) for k, v in meta["items"].items()}, "unassigned", meta["unassigned_px"],
          "restore", meta["restore_check_meanabs_in_outfit"], flush=True)


if __name__ == "__main__":
    for ch in (sys.argv[1:] or C.ITEMS): run(ch)
