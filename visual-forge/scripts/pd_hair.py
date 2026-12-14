"""Round 2, step 3: hair, 20 options per sex for the humanoids (owner: "Hair: 20 options per sex for the humanoids, on the
head anchor; montrals and lekku stay on their own layer").

Same mannequin method as the gear sets: each hairstyle is drawn ONCE on the bald magenta key mannequin (male styles on
the male mannequin, female styles on the female mannequin), cut by chroma key, then fitted by code as a rigid piece on
the HEAD bone (size S/M/L/XL by head width) onto the humanoids Aero, Varon and Rassira. Every style is fitted to all
three (styles are grouped by the mannequin they were made on, not locked to a sex). Togruta montrals/lekku and Rhowarr's
crest are species anatomy, never covered by a hair layer. Hair is a separate layer (z 85, under head gear); nothing is
baked onto a base.
Outputs: paperdoll/hair/gen (stage "hair"), hair/cut/{hid}/, hair/fit/{hid}/{ch}/, hair/review/HR_*.webp.
Env HAIR_STEP=gen|fit|sheet|all, HAIR_ONLY=hid,hid."""
import json, os, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G

R = Path("E:/StarWars/visual-forge/paperdoll"); H = R / "hair"
SEED0 = 89500
HUMANOIDS = ["aero", "varon", "rassira"]

M = ["short cropped black hair, neat and close to the head",
     "tousled medium-length dark-brown hair falling over the brow",
     "slicked-back dark hair, combed straight back",
     "shaved sides with a short dark top knot",
     "long straight black hair to the shoulders, loose",
     "shoulder-length wavy auburn hair",
     "a very short grey buzz cut",
     "short brown hair cropped close with one thin braid hanging behind the right ear",
     "short sandy hair, messy and windblown",
     "dark dreadlocks tied back at the nape, reaching the shoulder blades",
     "short tight black curls",
     "an undercut with longer blond hair swept to one side",
     "long white hair worn loose past the shoulders",
     "a low dark-brown ponytail at the nape",
     "a short dark-red crest of hair down the centre of the head, sides shaved",
     "receding short grey hair",
     "chin-length wavy black hair parted in the middle",
     "long dark hair pulled into a high warrior knot",
     "short copper-red hair with a side part",
     "rows of tight dark braids pulled back along the scalp"]
F_ = ["long straight black hair falling past the shoulders",
      "a high brown ponytail",
      "two low coiled buns at the nape of the neck, dark brown",
      "an auburn braid wound around the crown of the head like a circlet",
      "a short platinum pixie cut",
      "a chin-length dark bob",
      "long wavy red hair worn loose",
      "a single long dark plait hanging down the back",
      "an undercut with long dark hair on top swept to one side",
      "a rounded natural black afro",
      "two high coiled buns on top of the head, black",
      "layered shoulder-length blond hair",
      "long silver-white hair worn loose",
      "half-up dark-brown hair, the top tied back and the rest loose to the shoulders",
      "a side-swept asymmetric black bob",
      "long dark locs gathered loosely behind the shoulders",
      "box braids pulled up into a high bun",
      "short tousled light-brown hair",
      "an elaborate braided crown with two looped braids at the sides, dark brown",
      "a low smooth chignon at the nape, black"]
HAIR = {**{f"hm{i + 1:02d}": ("m", d) for i, d in enumerate(M)}, **{f"hf{i + 1:02d}": ("f", d) for i, d in enumerate(F_)}}

ON = ("Edit image 1, which shows a bald featureless magenta mannequin in three panels (front, left profile, back). Give "
      "the mannequin ONLY this hairstyle: {d}, the same hairstyle seen from each side, natural and realistic, growing from "
      "the scalp. Nothing else: no clothing, no hat, no headband, no jewellery, no face features, no text. The hair keeps "
      "its own true colour (no magenta tint or reflections in it). Keep the magenta mannequin, its pose, panel layout, "
      "framing and the plain light background exactly as in image 1.")


def gen(ids):
    import pd_sets_gen as SG
    for n, (hid, (sx, d)) in enumerate(HAIR.items(), 1):
        if hid not in ids: continue
        mk = "human_f" if sx == "f" else "human"
        p = G.run("hair", hid, ON.format(d=d), [SG.KEY / f"mannequin_key_{mk}.png"], SEED0 + n, resolution=0,
                  extra={"hair": hid, "description": d, "mannequin": mk})
        print(hid, p, flush=True)


def gen_png(hid): return R / "hair" / f"pd_hair_{hid}_s{SEED0 + list(HAIR).index(hid) + 1}_00.png"


def fit(ids):
    import pd_sets_fit as SF, pd_fit as F
    SF.REGION["hair"] = (-0.06, 0.62); SF.Z["hair"] = 85
    CUT = H / "cut"; FIT = H / "fit"; F.G = CUT; F.KEEP_WHITE = True
    for hid in ids:
        sx, d = HAIR[hid]; kind = "human_f" if sx == "f" else "human"
        SF.cut_piece(gen_png(hid), kind, "hair", CUT / hid)
        rep = {"hair": hid, "description": d, "made_on": kind, "targets": {}}
        for ch in HUMANOIDS:
            od = FIT / hid / ch; od.mkdir(parents=True, exist_ok=True)
            sz, ratio = SF.size_for(ch, "head", kind); rep["targets"][ch] = {"size": sz, "width_ratio": ratio, "views": {}}
            for v in F.VIEWS:
                S = SF.SBody(kind, v); T = F.Body(ch, v)
                try:
                    f = F.fit_item(S, T, hid, "hair", "rigid", "head", scale=SF.SIZES[sz])
                except TypeError:   # nothing survived the cut in this view
                    rep["targets"][ch]["views"][v] = {"empty_cut": True}; continue
                F.save(F.over(f["rest"], f["arm"]), od / f"hair_{v}_GW1.png")
                cv = T.base.copy(); cv = F.over(cv, f["rest"]); arm = T.base.copy(); arm[..., 3] *= T.arm
                cv = F.over(cv, arm); cv = F.over(cv, f["arm"])
                if ch == "rassira":
                    cv = F.over(cv, F.rgba(R / "equipment" / "layers" / f"band_rassira_s82001_{v}_GW1.png"))
                F.save(cv, od / f"look_{v}.png")
                rep["targets"][ch]["views"][v] = f["stats"]
        (FIT / hid / "fit_report.json").write_text(json.dumps(rep, indent=1)); print(hid, "fit", flush=True)


def sheet(sx):
    FIT = H / "fit"; ids = [h for h, (s, _) in HAIR.items() if s == sx]
    tw, th = 150, 190; out = Image.new("RGB", (40 + 10 * (tw + 4), 70 + 6 * (th + 18)), (238, 236, 232)); d = ImageDraw.Draw(out)
    d.text((20, 10), f"HR  hair, {'female' if sx == 'f' else 'male'}-made styles (20). Drawn once on the bald key mannequin, fitted by code on the head bone to Aero, Varon, Rassira.", fill=(30, 30, 30))
    d.text((20, 26), "Each style: front / side on two characters per row block. Separate layer, nothing baked on.", fill=(30, 30, 30))
    for i, hid in enumerate(ids):
        col, row = i % 5, i // 5
        for j, (ch, v) in enumerate((("aero" if sx == "m" else "rassira", "front"), ("varon" if sx == "m" else "aero", "front"))):
            p = FIT / hid / ch / f"look_{v}.png"
            if not p.exists(): continue
            im0 = Image.open(p).convert("RGBA"); top = im0.getchannel("A").getbbox()[1]
            im = im0.crop((362, max(0, top - 20), 662, max(0, top - 20) + 380)).resize((tw, th - 10))
            bg = Image.new("RGBA", im.size, (246, 245, 242, 255)); bg.alpha_composite(im)
            out.paste(bg.convert("RGB"), (20 + (col * 2 + j) * (tw + 4), 50 + row * 2 * 0 + row * (th + 18) // 1))
        d.text((20 + col * 2 * (tw + 4), 50 + row * (th + 18) + th - 8), f"{hid}: {HAIR[hid][1][:44]}", fill=(30, 30, 30))
    o = H / "review" / f"HR_hair_{sx}.webp"; o.parent.mkdir(parents=True, exist_ok=True); out.save(o, "WEBP", quality=88); print(o)


if __name__ == "__main__":
    only = os.environ.get("HAIR_ONLY"); ids = only.split(",") if only else list(HAIR)
    step = os.environ.get("HAIR_STEP", "all")
    if step in ("gen", "all"): gen(ids)
    if step in ("fit", "all"): fit(ids)
    if step in ("sheet", "all"): sheet("m"); sheet("f")
