"""Round 2, step 4 (thin slice): facial expressions on the head anchor, Aero first.

Each expression is an edit of Aero's approved base sheet (front / left profile / back) that asks for a change of facial
expression only. By code, the edited sheet is mapped to GW1 and compared with the approved base inside the head region
(above the neck joint). Only the pixels that changed there are kept, feathered, as a separate expression layer on the
head anchor. The base itself is never modified; the expression layer is drawn over it (under hair and head gear).
Outputs: paperdoll/expr/ (stage "expr" generations), expr/layers/aero/{eid}_{view}_GW1.png, expr/review/EX_aero.webp.
Env EXPR_STEP=gen|cut|all."""
import json, os, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G

R = Path("E:/StarWars/visual-forge/paperdoll"); E = R / "expr"; SEED = 89600
EXPR = {"ex01_neutral_calm": "calm and neutral, relaxed mouth",
        "ex02_smile": "a warm closed-mouth smile",
        "ex03_grin": "a broad open grin showing teeth",
        "ex04_anger": "angry: furrowed brows, narrowed eyes, clenched jaw",
        "ex05_determined": "determined and focused: slightly lowered brows, firm mouth",
        "ex06_surprise": "surprised: raised eyebrows, wide eyes, mouth slightly open",
        "ex07_sad": "sad: inner brows raised, downturned mouth",
        "ex08_shout": "shouting a battle cry: mouth wide open, brows down"}
ON = ("Edit image 1, which shows one character in three panels (front, left profile, back). Change ONLY the facial "
      "expression to: {e}, in the front and left-profile panels. Keep everything else exactly the same: the same person, "
      "face shape, skin, hair, eyes colour, pose, body, underwear, lighting, colours, panel layout, framing and plain "
      "background. Do not move the head.")


def base_png(ch):
    import pd_gear_extract as X
    reg = X.REG["characters"][ch]
    return R / "bases" / f"pd_bases_{ch}_s{reg['seed']}_00.png"


def gen(ch="aero"):
    for n, (eid, e) in enumerate(EXPR.items(), 1):
        p = G.run("expr", f"{ch}_{eid}", ON.format(e=e), [base_png(ch)], SEED + n, resolution=0,
                  extra={"character": ch, "expression": eid, "description": e})
        print(eid, p, flush=True)


def cut(ch="aero"):
    import pd_gear_extract as X, pd_fit as F
    od = E / "layers" / ch; od.mkdir(parents=True, exist_ok=True); rep = {}
    for n, eid in enumerate(EXPR, 1):
        src = R / "expr" / f"pd_expr_{ch}_{eid}_s{SEED + n}_00.png"
        a = np.asarray(Image.open(src).convert("RGB").resize((1536, 960), Image.LANCZOS))
        lay = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
        ed = X.gw1(lay, ch); rep[eid] = {}
        for v in ("front", "profileL"):
            T = F.Body(ch, v); e_ = np.asarray(ed[v]).astype(np.float32) / 255
            head = T.body & ~T.lekku & (F.YY < T.J["neck"][1] - 0.01 * T.H)   # montrals / lekku keep their own layer
            d = np.abs(e_[..., :3] - T.base[..., :3]).sum(-1)
            d = cv2.GaussianBlur(d, (0, 0), 1.5)
            m = (d > 0.10) & head
            m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) > 0
            n_, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
            keep = np.zeros_like(m)
            for k in range(1, n_):
                if st[k, cv2.CC_STAT_AREA] >= 40: keep |= lab == k
            keep = cv2.dilate(keep.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
            keep &= head
            al = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 2.0) * head
            out = np.dstack([e_[..., :3], al]); F.save(out, od / f"{eid}_{v}_GW1.png")
            look = F.over(T.base.copy(), out); F.save(look, od / f"look_{eid}_{v}.png")
            rep[eid][v] = {"changed_px": int(keep.sum()), "head_px": int(head.sum())}
        print(eid, rep[eid], flush=True)
    (od / "expr_report.json").write_text(json.dumps(rep, indent=1))


def sheet(ch="aero"):
    od = E / "layers" / ch; tw, th = 180, 200
    out = Image.new("RGB", (40 + 8 * (tw + 6), 120 + 2 * (th + 20)), (238, 236, 232)); d = ImageDraw.Draw(out)
    d.text((20, 10), f"EX  facial expressions, {ch} (thin slice). Each is an edit of the approved base; only the changed face pixels are kept as a separate layer on the head anchor.", fill=(30, 30, 30))
    d.text((20, 26), "Row 1 front, row 2 left profile. The base is never modified.", fill=(30, 30, 30))
    for i, eid in enumerate(EXPR):
        for j, v in enumerate(("front", "profileL")):
            im0 = Image.open(od / f"look_{eid}_{v}.png").convert("RGBA"); top = im0.getchannel("A").getbbox()[1]
            im = im0.crop((412, top - 10, 612, top + 212)).resize((tw, th))
            bg = Image.new("RGBA", im.size, (246, 245, 242, 255)); bg.alpha_composite(im)
            out.paste(bg.convert("RGB"), (20 + i * (tw + 6), 50 + j * (th + 20)))
        d.text((20 + i * (tw + 6), 50 + 2 * (th + 20) - 14), eid, fill=(30, 30, 30))
    p = E / "review" / f"EX_{ch}.webp"; p.parent.mkdir(parents=True, exist_ok=True); out.save(p, "WEBP", quality=90); print(p)


if __name__ == "__main__":
    st = os.environ.get("EXPR_STEP", "all")
    chs = os.environ.get("EXPR_CHARS", "aero").split(",")
    for c in chs:
        if st in ("gen", "all"): gen(c)
    for c in chs:
        if st in ("cut", "all"): cut(c); sheet(c)
