"""Fitted equipment, set 1 (VF-03 fitted-garment method ported to Qwen-Image 2.1 edit mode).

Per item x character: Qwen edit of the selected P00 turnaround (native 1536x960, resolution=0) with the item's design
master as second reference -> 'fitted' image. Extraction: pixels that changed (|fit-base| > T) inside the item's region
(fractions of the figure's height per view), cleaned (open/close, small islands dropped) -> item layer RGBA in panel
space, then the registration transform -> GW1 layers. Composite = base outside the layer, so unequip restores the base
exactly (base files are never modified).
"""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G               # noqa: E402
import pd_normalize as N         # noqa: E402

R = Path("E:/StarWars/visual-forge/paperdoll")
EQ = R / "equipment"; FIT = EQ / "fitted"; LAY = EQ / "layers"
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
SEL = {c: e["seed"] for c, e in REG["characters"].items()}
M = EQ / "masters"
MASTERS = {"tunic": M / "pd_master_tunic_s81002_00.png", "boots": M / "pd_master_boots_s81002_00.png",
           "pauldron": M / "pd_master_pauldron_s81002_00.png",
           "hair": Path("E:/StarWars/visual-forge/refs/aero/aero-front-hair.webp"),
           "band": Path("E:/StarWars/visual-forge/refs/rassira/originals/fitting-bases__rassira-front-band.webp")}
KEEP = " Keep everything else exactly the same: head, face, skin, markings, pose, body shape, background and framing. No text."
PROMPTS = {
    "tunic": ("Edit image 1: in all three views, dress the person in the Jedi-style wrap tunic from image 2 only: the "
              "warm oatmeal and sand long-sleeved, hip-length wrap tunic with a crossed front over a high-collared "
              "undertunic, WITHOUT any belt or sash. Fit it naturally to this body's own shape and volume with folds, "
              "seams and garment tension. Hands, legs, bare feet and the underwear below the hem stay visible and "
              "unchanged. No belt, no trousers, no boots." + KEEP),
    "boots": ("Edit image 1: in all three views, put the knee-high dark brown leather travel boots from image 2 on both "
              "feet and lower legs, fitted to this person's own feet and calves. Everything above the knees stays "
              "exactly the same." + KEEP),
    "hair": ("Edit image 1: in all three views (front, left profile, back), give the bald person the short silver-white "
             "swept hairstyle of the young man in image 2: a prominent forward sweep across the brow, tousled crown, "
             "controlled nape, ears visible. Hair only." + KEEP),
    "band": ("Edit image 1: in the front and left profile views, place a sensory band over her eye area like the black "
             "band in image 2: a solid opaque matte obsidian band, contour-fitted from temple to temple across the eye "
             "region, with fine engraved metal ritual lines and one tiny acid-green light at her left temple. No eye "
             "holes, lenses or slits. In the back view only the thin band ends are visible at the temples." + KEEP),
    "pauldron_v": ("Edit image 1, which shows the same man in three panels (left panel: front view; middle panel: left profile; "
                   "right panel: back view). Add ONE rigid gunmetal shoulder plate with bronze trim, like image 2, to his LEFT shoulder in "
                   "EVERY panel: in the LEFT panel it sits on the shoulder on the right-hand side of that panel; in the MIDDLE panel on the "
                   "visible near shoulder; in the RIGHT panel on the shoulder on the left-hand side of that panel. A dark leather strap "
                   "runs under the arm. His other shoulder stays bare in all panels." + KEEP),
    "pauldron": ("Edit image 1: add the single rigid gunmetal shoulder plate with bronze trim from image 2 on this "
                 "person's LEFT shoulder only (on the right side of the picture in the front view, on the near "
                 "shoulder in the middle left-profile view, on the left side of the picture in the back view), held "
                 "by a dark leather strap under the arm. Nothing on the other shoulder." + KEEP),
}
# item region per view as fractions of figure height from the top (y0, y1); x is unrestricted
REGION = {"tunic": (0.135, 0.62), "boots": (0.66, 1.01), "hair": (-0.03, 0.16), "band": (0.02, 0.15),
          "pauldron": (0.11, 0.34)}
T = 22
SKIN_CLEAN = {"boots": 30, "tunic": 16, "pauldron": 34}
COLOR_KEEP = {"pauldron": lambda h: (h[..., 1] < 50) | (h[..., 2] < 80),
              "hair": lambda h: (h[..., 1] < 60) & (h[..., 2] > 95),                      # silver-white, low saturation
              "band": lambda h: (h[..., 2] < 95) | ((h[..., 0] > 30) & (h[..., 0] < 80) & (h[..., 1] > 120))}  # obsidian + acid-green light


def fit(item, ch, seed, ref=None):
    base = R / "bases" / f"pd_bases_{ch}_s{SEL[ch]}_00.png"
    ref = ref or MASTERS[item]
    extra = ""
    if ch == "togruta":
        extra = " Her montrals and striped lekku are her own anatomy: keep them unchanged and in front of the garment."
    if ch == "rassira" and item != "band":
        extra = " She has no eyes (smooth sealed skin below the brows): keep that unchanged."
    return G.run("equipment_fitted", f"{item}_{ch}", PROMPTS[item] + extra, [base, ref], seed, resolution=0,
                 extra={"item": item, "character": ch, "base": str(base), "master": str(ref), "method": "VF-03 port: Qwen edit fit"})


def extract(item, ch, fit_png):
    base = np.asarray(Image.open(R / "bases" / f"pd_bases_{ch}_s{SEL[ch]}_00.png").convert("RGB")).astype(np.int16)
    gen = np.asarray(Image.open(fit_png).convert("RGB").resize((1536, 960), Image.LANCZOS)).astype(np.int16)
    diff = np.abs(gen - base).sum(-1) > T
    mask = np.zeros(diff.shape, np.uint8)
    for i in range(3):
        sl = slice(i * 512, (i + 1) * 512)
        al = N.matte(base[:, sl].astype(np.uint8))
        ys = np.where(al.max(1) > 128)[0]; top, bot = ys.min(), ys.max(); h = bot - top
        y0, y1 = REGION[item]
        y0p, y1p = max(0, int(top + y0 * h)), min(960, int(top + y1 * h))
        m = diff[:, sl].astype(np.uint8); m[:y0p] = 0; m[y1p:] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
        # restrict to the fitted figure's silhouette (garment may extend beyond the bare body)
        fal = N.matte(gen[:, sl].astype(np.uint8)) > 128
        m = (m.astype(bool) & fal).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        keep = np.zeros_like(m)
        for k in range(1, n):
            if st[k, cv2.CC_STAT_AREA] >= 250:
                keep[lab == k] = 1
        # fill interior holes (garment interiors that matched the base colour by chance)
        cnts, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        filled = np.zeros_like(keep); cv2.drawContours(filled, cnts, -1, 1, -1)
        filled = filled.astype(bool) & fal
        if item in SKIN_CLEAN:   # foreign-pixel audit: drop pixels that read as this character's skin
            ref = base[int(top + 0.55 * h):int(top + 0.62 * h), sl][al[int(top + 0.55 * h):int(top + 0.62 * h)] > 128]
            ref = np.median(ref.reshape(-1, 3), 0)
            lab = cv2.cvtColor(gen[:, sl].astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
            rl = cv2.cvtColor(np.uint8([[ref]]), cv2.COLOR_RGB2LAB).astype(np.float32)[0, 0]
            skin = np.linalg.norm(lab - rl, axis=-1) < SKIN_CLEAN[item]
            fab = np.median(lab[filled], 0) if filled.any() else rl
            if np.linalg.norm(fab - rl) > 2.2 * SKIN_CLEAN[item]:   # skip when fabric colour ~ skin colour (audit unsafe)
                filled &= ~skin
            filled = cv2.morphologyEx(filled.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)).astype(bool)
        mask[:, sl] = filled.astype(np.uint8)
    if item in COLOR_KEEP:   # item-colour gate: never carry face/skin pixels into hair or band layers
        hsv = cv2.cvtColor(gen.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(int)
        keep = COLOR_KEEP[item](hsv).astype(np.uint8)
        keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        keep = cv2.dilate(keep, np.ones((3, 3), np.uint8))
        mask &= keep
        if item == "pauldron":   # rigid single piece: keep the largest component per view panel
            for i in range(3):
                sl = slice(i * 512, (i + 1) * 512); m = mask[:, sl].copy()
                m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
                n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
                if n > 1:
                    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
                    cc = (lab == k).astype(np.uint8)
                    cnts, _ = cv2.findContours(cc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                    cc2 = np.zeros_like(cc); cv2.drawContours(cc2, cnts, -1, 1, -1); mask[:, sl] = cc2
    lk = R / "occluders" / f"lekku_{ch}_panel_mask.png"
    if lk.exists() and item not in ("hair",):   # species anatomy (montrals/lekku) stays in front of garments
        mask[np.asarray(Image.open(lk).convert("L")) > 127] = 0
    alpha = cv2.GaussianBlur(mask.astype(np.float32) * 255, (3, 3), 0).astype(np.uint8)
    layer = np.dstack([gen.astype(np.uint8), alpha])
    tag = Path(fit_png).stem.replace("pd_equipment_fitted_", "").replace("_00", "")
    LAY.mkdir(parents=True, exist_ok=True)
    Image.fromarray(layer, "RGBA").save(LAY / f"{tag}_panel.png")
    # registered GW1 layers per view
    reg = REG["characters"][ch]
    outs = {}
    for i, vw in enumerate(("front", "profileL", "rear")):
        t = reg["views"][vw]["panelToGW1"]; s = t["scale"]
        pl = Image.fromarray(layer[:, i * 512:(i + 1) * 512], "RGBA").resize((round(512 * s), round(960 * s)), Image.LANCZOS)
        cv_ = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); cv_.paste(pl, (t["dx"], t["dy"]), pl)
        p = LAY / f"{tag}_{vw}_GW1.png"; cv_.save(p); outs[vw] = str(p)
    return outs, int(mask.sum())


if __name__ == "__main__":
    plan = {"tunic": ["aero", "varon", "rassira", "togruta"], "boots": ["aero", "varon", "rassira", "togruta"],
            "hair": ["aero", "varon", "rassira"], "band": ["rassira"], "pauldron": ["aero"]}
    only = sys.argv[1:]
    for item, chars in plan.items():
        if only and item not in only:
            continue
        for ch in chars:
            for seed in (82001, 82002):
                png = fit(item, ch, seed)
                outs, n = extract(item, ch, png)
                print(item, ch, seed, "layer px", n)
