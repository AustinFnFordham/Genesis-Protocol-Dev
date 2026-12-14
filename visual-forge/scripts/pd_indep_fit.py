"""Independent-gear test, step 2: cut each mannequin piece by code, then fit it to all five characters (no generation).

Cut: piece = |mannequin-wearing-piece - bare mannequin| (blurred, cleaned, clipped to the piece's body region).
Fit: pd_fit (fitted cloth: jacket, gloves; rigid at real size with manufactured size variants: chest plate, helmet).
Size variants are uniform rescales of the same rigid design: S 0.82, M 1.00, L 1.15, XL 1.45 (large / Rhowarr);
each character gets the variant nearest its measured chest / head width (problem pixels for every size are kept in the report).
Species rules: Togruta montrals + lekku are drawn over everything (a helmet they pierce is marked incompatible);
Rassira's sensory band stays on her head (a helmet overlapping it is flagged); Rhowarr's crest spikes and claws
show as poke-through (marked incompatible rather than forced).
Outputs: paperdoll/indep/gear/mannequin/ (cut layers, GW1), paperdoll/indep/fit/{piece}_on_{ch}/, report JSON."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_gear_extract as X
import pd_fit as F

R = Path("E:/StarWars/visual-forge/paperdoll"); I = R / "indep"; GM = I / "gear" / "mannequin"; GM.mkdir(parents=True, exist_ok=True)
FO = I / "fit"; FO.mkdir(exist_ok=True)
VIEWS = F.VIEWS
CHARS = ["aero", "varon", "rassira", "togruta", "rhowarr"]
PIECES = {"jacket": ("torso_cloth", None, 40, (0.08, 0.62)), "chestplate": ("rigid", "spine", 60, (0.08, 0.48)),
          "gloves": ("handwear", None, 70, (0.33, 0.64)), "helmet": ("rigid", "head", 90, (-0.06, 0.17))}
SIZES = {"S": 0.82, "M": 1.00, "L": 1.15, "XL": 1.45}


def nearest_fill(rgb, good, where):
    from scipy import ndimage
    _, (iy, ix) = ndimage.distance_transform_edt(~good, return_indices=True)
    out = rgb.copy(); out[where] = rgb[iy[where], ix[where]]; return out


def cut():
    man = X.load(I / "pd_indep_mannequin_s87000_00.png")
    mm = X.mattes(man)
    ARM = np.asarray(Image.open(R / "occluders" / "arms_aero_panel_mask.png").convert("L").resize((1536, 960))) > 127
    ARM = cv2.dilate(ARM.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    # bare mannequin GW1 plates (the source body)
    a = np.dstack([man.astype(np.uint8), (mm * 255).astype(np.uint8)])
    for v, im in X.gw1(a, "aero").items(): im.save(GM / f"mannequin_{v}_GW1.png")
    ys = np.where(mm.any(1))[0]; top, bot = ys.min(), ys.max(); Hf = bot - top
    stats = {}
    for k, (cls, bone, z, (r0, r1)) in PIECES.items():
        pc = X.load(I / f"pd_indep_on_mannequin_{k}_s87001_00.png"); pm = X.mattes(pc)
        d = np.abs(pc - man).sum(-1).astype(np.float32)
        m = (cv2.GaussianBlur(d, (9, 9), 0) > 45) & pm
        reg = np.zeros_like(m); reg[max(0, int(top + r0 * Hf)):int(top + r1 * Hf)] = True
        if k == "gloves": reg &= cv2.dilate(ARM.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0
        m = X.clean(m & reg)
        rgb = pc.astype(np.uint8)
        bgw = (rgb.min(2) > 230) & (np.ptp(rgb, axis=2) < 12); m &= ~bgw
        if k != "chestplate":   # mannequin grey caught under brims / inside collars (the pieces themselves are coloured)
            hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV); mg = (hsv[..., 1] < 22) & (hsv[..., 2] > (85 if k == "helmet" else 140))
            m &= ~mg; m = X.clean(m)
        alpha = (cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0) * m)
        lay = np.dstack([rgb, (alpha * 255).astype(np.uint8)])
        Image.fromarray(lay, "RGBA").save(GM / f"{k}_panel.png")
        for v, im in X.gw1(lay, "aero").items(): im.save(GM / f"{k}_{v}_GW1.png")
        ab = (m & ARM) if k in ("jacket", "gloves") else np.zeros_like(m)
        if k == "gloves": ab = m.copy()
        abl = np.dstack([np.zeros_like(rgb), (ab * 255).astype(np.uint8)])
        for v, im in X.gw1(abl, "aero").items(): im.getchannel("A").save(GM / f"{k}_armband_{v}_GW1.png")
        if k == "jacket":   # torso fabric behind the hanging arms: nearest-fabric fill (shows when an arm swings away)
            shape = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
            hole = shape & ARM          # everything behind the arm, including behind the sleeve (profile)
            fill = cv2.GaussianBlur(nearest_fill(rgb, m & ~ARM, hole), (0, 0), 4)
            ul = np.dstack([fill, ((hole | (m & ~ARM)) * 255).astype(np.uint8)])
            for v, im in X.gw1(ul, "aero").items(): im.save(GM / f"{k}_under_{v}_GW1.png")
        stats[k] = {"class": cls, "bone": bone, "z": z, "panel_px": int(m.sum())}
    bind = {"character": "mannequin (Aero pose/proportions, no identity)", "items": {}}
    for k, s in stats.items():
        e = {"z": s["z"], "class": s["class"]}
        if s["bone"]: e["bone"] = s["bone"]
        bind["items"][k] = e
    (GM / "bind_mannequin.json").write_text(json.dumps(bind, indent=1))
    return stats


class MBody(F.Body):
    """Mannequin: Aero's rig, registration and arm occluder (same pose); its own plate as the silhouette."""
    def __init__(self, v):
        super().__init__("aero", v)
        self.ch = "mannequin"
        self.base = F.rgba(GM / f"mannequin_{v}_GW1.png"); self.body = self.base[..., 3] > 0.5
        self.arm = cv2.dilate((F.P.gw1_mask("aero", v) & self.body).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        self.lekku = np.zeros_like(self.body); self.wbody = self.body
        self._label(); self._widths()


def run_width(B, bone):
    """Silhouette width (front view) of the run through the body midline: chest height for spine pieces (arms and
    lekku excluded), mid-head height for head pieces (lekku/montrals excluded)."""
    if bone == "head": y = int((B.J["neck"][1] + B.J["head_top"][1]) / 2)
    else: y = int(B.J["chest"][1])
    ws = []
    for yy in range(y - 6, y + 7):
        row = B.body[yy] & ~B.arm[yy] & ~B.lekku[yy] if bone != "head" else B.body[yy] & ~B.lekku[yy]
        x0 = int(B.J["neck"][0])
        if not row[x0]: continue
        l = x0
        while l > 0 and row[l - 1]: l -= 1
        r_ = x0
        while r_ < 1023 and row[r_ + 1]: r_ += 1
        ws.append(r_ - l + 1)
    return float(np.median(ws)) if ws else 1.0


def score(st): return 2 * st["poke_px"] + st["float_px"] + st["hole_px"]


def run():
    F.G = I / "gear"            # pd_fit reads layers from G/src/...
    report = {"pieces": {}, "sizes": SIZES}
    bindm = json.load(open(GM / "bind_mannequin.json"))["items"]
    for k, e in bindm.items():
        report["pieces"][k] = {"class": e["class"], "targets": {}}
    for ch in CHARS:
        bands = {}
        for v in VIEWS:
            S, T = MBody(v), F.Body(ch, v)
            band = F.rgba(R / "equipment" / "layers" / f"band_rassira_s82001_{v}_GW1.png") if ch == "rassira" else None
            for k, e in bindm.items():
                out = FO / f"{k}_on_{ch}"; out.mkdir(exist_ok=True)
                rigid = e["class"] == "rigid"
                trials = {}
                for sz, sc in (SIZES.items() if rigid else [("fitted", 1.0)]):
                    f = F.fit_item(S, T, "mannequin", k, e["class"], e.get("bone"), scale=sc)
                    trials[sz] = f
                tr = report["pieces"][k]["targets"].setdefault(ch, {"views": {}, "size_scores": {}})
                for sz, f in trials.items(): tr["size_scores"].setdefault(sz, 0); tr["size_scores"][sz] += score(f["stats"])
                tr["views"][v] = {sz: f["stats"] for sz, f in trials.items()}
                for sz, f in trials.items():
                    tag = "" if sz == "fitted" else f"_{sz}"
                    F.save(F.compose(T, {k: f}, [k], band), out / f"solo{tag}_{v}.png")
                    Image.fromarray((F.diag_img(T, f) * 255).astype(np.uint8)).save(out / f"diag{tag}_{v}.png")
                    si = F.stretch_img(T, f)
                    if si is not None: Image.fromarray((si * 255).astype(np.uint8)).save(out / f"stretch_{v}.png")
                    lay = F.over(f["rest"], f["arm"]); F.save(lay, out / f"{k}{tag}_{v}_GW1.png")
                    Image.fromarray((np.clip(f["arm"][..., 3], 0, 1) * 255).astype(np.uint8), "L").save(out / f"{k}{tag}_armband_{v}_GW1.png")
                    F.save(f["rest"], out / f"{k}{tag}_under_{v}_GW1.png")
                    Image.fromarray(np.zeros((1024, 1024), np.uint8), "L").save(out / f"{k}{tag}_hide_{v}_GW1.png")
                    # species checks
                    it = f["item"]
                    if ch == "togruta":
                        head_lk = T.lekku & (F.YY < T.J["neck"][1])
                        tr.setdefault("montral_overlap_px", {}).setdefault(sz, 0)
                        tr["montral_overlap_px"][sz] += int((head_lk & cv2.dilate(it.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)).sum())
                    if ch == "rassira" and band is not None:
                        tr.setdefault("band_overlap_px", {}).setdefault(sz, 0)
                        tr["band_overlap_px"][sz] += int(((band[..., 3] > 0.3) & it).sum())
            print(ch, v, flush=True)
        for k in bindm:
            tr = report["pieces"][k]["targets"][ch]
            if bindm[k]["class"] == "rigid":   # size by measured body width on the piece's bone (front view), not by score
                b = bindm[k]["bone"]; Sf, Tf = MBody("front"), F.Body(ch, "front")
                ref = F.Body("aero", "front") if b == "head" else Sf   # the mannequin head lost Aero's ears: size heads against Aero
                ratio = run_width(Tf, b) / run_width(ref, b)
                tr["width_ratio_vs_mannequin"] = round(ratio, 3)
                tr["chosen_size"] = min(SIZES, key=lambda z: abs(SIZES[z] - ratio))
                tr["size_note"] = "needs a larger or bespoke size than XL" if ratio > SIZES["XL"] * 1.08 else ""
            else: tr["chosen_size"] = "fitted"
    (FO / "indep_fit_report.json").write_text(json.dumps(report, indent=1))
    # walk bind for Aero wearing all four pieces (chosen sizes)
    wb = {"character": "aero", "source": "independent mannequin gear", "space": "GW1", "items": {}}
    for k, e in bindm.items():
        sz = report["pieces"][k]["targets"]["aero"]["chosen_size"]; tag = "" if sz == "fitted" else f"_{sz}"
        ent = {"z": e["z"], "class": e["class"],
               "layers": {v: f"indep/fit/{k}_on_aero/{k}{tag}_{v}_GW1.png" for v in VIEWS},
               "armband": {v: f"indep/fit/{k}_on_aero/{k}{tag}_armband_{v}_GW1.png" for v in VIEWS},
               "hide": {v: f"indep/fit/{k}_on_aero/{k}{tag}_hide_{v}_GW1.png" for v in VIEWS}}
        if "bone" in e: ent["bone"] = e["bone"]
        wb["items"][k] = ent
    (FO / "bind_indep_on_aero.json").write_text(json.dumps(wb, indent=1))
    # walk loader looks for {layer}_under_{view}: name the under layers to match
    return report


if __name__ == "__main__":
    import os; step = os.environ.get("INDEP_STEP", "all")
    if step in ("all", "cut"): print(cut())
    if step in ("all", "fit"): run()
