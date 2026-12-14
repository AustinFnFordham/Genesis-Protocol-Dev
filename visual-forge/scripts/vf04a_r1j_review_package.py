"""VF-04A R1j: build the portable appearance-review package (comparator + assets + catalog + sheets +
manifest + provenance) and its ZIP. Read-only on every source; writes only under review/<PKG>/ and the zip.
Views are cut from the 3-panel head sheets (1584x1056): front [0,528), left profile [528,1056),
right profile [1056,1584). No 3/4 or rear exists yet for Rassira; the catalog says so (no mislabelling)."""
import hashlib, json, shutil, zipfile, datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

VF = Path("E:/StarWars/visual-forge")
PKG = "genesis-review-2026-12-13-stylelock"   # v1 package vf04a-rassira-review-2026-12-13 kept unchanged
ROOT = VF / "review" / PKG
APP = VF / "review/app"
A = ROOT / "assets"
R1 = VF / "vf04a/r1-faces"; HY = VF / "vf04a/r1i-hygiene"; RG = VF / "vf04a/r1g-render/candidates"
HK = R1 / "hair-klein"

DIMS = [("character", "Character"), ("revision", "Artwork revision"), ("render", "Rendering profile"),
        ("hair", "Hairstyle"), ("complexion", "Complexion"), ("band", "Sensory band"), ("accessories", "Accessories"),
        ("variant", "Candidate / seed")]
VIEWS = [("front", "Front"), ("leftProfile", "Anatomical left profile"), ("rightProfile", "Anatomical right profile"),
         ("threeQuarter", "Three-quarter"), ("rear", "Rear"), ("portrait", "Portrait (avatar)"),
         ("sheet", "Full head sheet")]
STATUSES = {"pending": {"label": "Candidate — pending owner review", "tone": "pending"},
            "superseded": {"label": "Superseded (retained)", "tone": "superseded"},
            "rejected": {"label": "Did not meet brief (retained)", "tone": "rejected"},
            "reference": {"label": "Approved reference (Aero/Varon)", "tone": "reference"}}
R1_RENDER = "R1 painterly (control)"
COMMON_LIMITS = ["No three-quarter or rear head view yet: the third panel is a right profile. A genuine 3/4 follows "
                 "after the rendering and identity direction is accepted.",
                 "Independent controls select between EXISTING images; they do not demonstrate modular runtime layers."]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rel(p):
    return Path(p).relative_to(VF).as_posix()


def cut_views(src, cid):
    im = Image.open(src).convert("RGB")
    d = A / cid; d.mkdir(parents=True, exist_ok=True)
    out = {}
    for k, x0 in (("front", 0), ("leftProfile", 528), ("rightProfile", 1056)):
        p = d / f"{cid}_{k}.png"; im.crop((x0, 0, x0 + 528, 1056)).save(p)
        out[k] = {"file": p.relative_to(ROOT).as_posix()}
    p = d / f"{cid}_sheet.png"; shutil.copy2(src, p)
    out["sheet"] = {"file": p.relative_to(ROOT).as_posix()}
    return out


def ras(cid, src, revision, render, hair, complexion, status, summary, limits=(), band="v2b",
        acc="earrings on", workflow=""):
    return {"id": cid, "dims": {"character": "Rassira", "revision": revision, "render": render, "hair": hair,
                                "complexion": complexion, "band": band, "accessories": acc, "variant": "—"},
            "views": cut_views(src, cid), "status": status, "summary": summary,
            "limitations": list(limits) + COMMON_LIMITS, "source": rel(src), "sha256": sha(src),
            "sheet": f"assets/{cid}/{cid}_sheet.png", "workflow": workflow}


def ref_char(name, files, summary):
    d = A / name.lower(); d.mkdir(parents=True, exist_ok=True)
    views = {}
    for k, src in files.items():
        p = d / f"{name.lower()}_{k}.png"; Image.open(src).convert("RGB").save(p)
        views[k] = {"file": p.relative_to(ROOT).as_posix()}
    first = list(files.values())[0]
    return {"id": f"{name.upper()}-REF", "dims": {"character": name, "revision": "approved reference",
            "render": "Genesis Kinetic Realism (approved)", "hair": "approved", "complexion": "approved",
            "band": "n/a", "accessories": "n/a", "variant": "—"}, "views": views, "status": "reference", "summary": summary,
            "limitations": ["Front/profile are the 480x900 fitting bases with hair; portrait is the approved avatar."],
            "source": "; ".join(rel(s) for s in files.values()), "sha256": sha(first)}


def build_catalog():
    H1 = R1 / "banded-v2/vf04a_r1b2_H1_s42011_band2b_d35_s44001.png"
    H1F = HY / "vf04a_r1b2_H1_s42011_band2b_d35_s44001_bandfix.png"
    c = []
    # --- R1 as presented at Gate A (retained, superseded by R1.1 hygiene) ---
    c.append(ras("RAS-R1-H1-C1", H1, "R1 (Gate A)", R1_RENDER, "H1 long straight loose", "C1 bronze", "superseded",
                 "Gate A control as presented.", ["Stray green tint on band studs (fixed in R1.1)."],
                 workflow="Qwen face s41021 -> hair Fill s42011 -> band v2b underpaint + Fill d0.35 s44001"))
    c.append(ras("RAS-R1-H2-C1", R1 / "banded-v2/vf04a_r1b2_H2_s42011_band2b_d35_s44001.png", "R1 (Gate A)",
                 R1_RENDER, "H2 low ponytail", "C1 bronze", "superseded", "Gate A H2 as presented."))
    c.append(ras("RAS-R1-H3orig-C1", R1 / "banded-v2/vf04a_r1b2_H3_s42011_band2b_d35_s44001.png", "R1 (Gate A)",
                 R1_RENDER, "H3 original (failed)", "C1 bronze", "rejected",
                 "Original H3: came out as a low tied-back tail; no shaved side. Retained separately."))
    for cn in ("C2 umber", "C3 light olive", "C4 moon-pale"):
        key = {"C2 umber": "C2_umber", "C3 light olive": "C3_olive", "C4 moon-pale": "C4_moonpale"}[cn]
        c.append(ras(f"RAS-R1-H1-{key.split('_')[0]}", R1 / f"complexion/vf04a_r1b2_H1_s42011_band2b_d35_s44001_{key}_m5.png",
                     "R1 (Gate A)", R1_RENDER, "H1 long straight loose", cn, "superseded",
                     "Gate A complexion remap (mask v5).", ["Remap artifacts on pale variants: silhouette halo, lip-edge greying (fixed in R1.1)."]))
    # --- R1.1: hygiene + hairstyle catalog + complexion v7b + accessories ---
    rv = "R1.1 (catalog round)"
    c.append(ras("RAS-R11-H1-C1", H1F, rv, R1_RENDER, "H1 long straight loose", "C1 bronze", "pending",
                 "Control configuration (H1/C1). Band green limited to the anatomical-left status light.",
                 workflow="R1 H1/C1 + deterministic band green removal (vf04a_r1i bandfix)"))
    c.append(ras("RAS-R11-H2-C1", HY / "vf04a_r1b2_H2_s42011_band2b_d35_s44001_bandfix.png", rv, R1_RENDER,
                 "H2 low ponytail", "C1 bronze", "pending", "Low tied-back ponytail with dark-metal rings (situational)."))
    c.append(ras("RAS-R11-H3b-C1", HY / "vf04a_r1h_H3b_s46002_comp_v2_bandfix.png", rv, R1_RENDER,
                 "H3 asymmetric shaved side", "C1 bronze", "pending",
                 "Asymmetric undercut: her LEFT side buzzed (seen in the left profile), long curtain swept to her right.",
                 ["Front view does not clearly show the shaved side (both sides read long from the front); one refinement pass would be needed if H3 is chosen.",
                  "The band's tucked end shows as a dark strap over the shaved scalp in the left profile."],
                 workflow="FLUX.2 Klein 4B edit s46002 on R1 H1/C1; source face skin + band restored (mask v2)"))
    c.append(ras("RAS-R11-H4-C1", HY / "vf04a_r1h_H4_s46002_comp_v2_bandfix.png", rv, R1_RENDER,
                 "H4 high ponytail", "C1 bronze", "pending", "High ponytail tied at the crown with dark-metal rings.",
                 ["Front view still shows the original faint earring chain on her right side (from the source face)."],
                 workflow="FLUX.2 Klein 4B edit s46002 on R1 H1/C1; source face skin + band restored (mask v2)"))
    c.append(ras("RAS-R11-H5-C1", HY / "vf04a_r1h_H5_s46001_comp_v2_bandfix.png", rv, R1_RENDER,
                 "H5 long flowing waves", "C1 bronze", "pending", "Long dark flowing waves, soft side part.",
                 workflow="FLUX.2 Klein 4B edit s46001 on R1 H1/C1; source face skin + band restored (mask v2)"))
    for key, cn in (("C2_umber", "C2 umber"), ("C3_olive", "C3 light olive"), ("C4_moonpale", "C4 moon-pale")):
        c.append(ras(f"RAS-R11-H1-{key.split('_')[0]}",
                     HY / f"vf04a_r1b2_H1_s42011_band2b_d35_s44001_bandfix_{key}_v7b.png", rv, R1_RENDER,
                     "H1 long straight loose", cn, "pending",
                     "Complexion v7b: continuous Lab remap (markings and band fixed, highlight roll-off, lips kept).",
                     ["Deterministic recolouring is a selection aid, not final rendering: the chosen complexion should be rendered properly with the accepted rendering profile."]
                     + (["~74 antialiased marking-edge pixels shift slightly."] if key == "C4_moonpale" else []),
                     workflow="vf04a_r1i_hygiene.py complexion (v7b)"))
    c.append(ras("RAS-R11-H1-C1-noear", HY / "vf04a_r1b2_H1_s42011_band2b_d35_s44001_bandfix_earoffK_s47003.png",
                 rv, R1_RENDER, "H1 long straight loose", "C1 bronze", "pending",
                 "Earrings off: localized Klein removal composited inside the earring boxes only.",
                 acc="earrings off", workflow="FLUX.2 Klein 4B edit s47003, composited through 4 earring boxes"))
    # --- R1g rendering-continuity candidates (H1/C1 only) ---
    c.append(ras("RAS-RC1-H1-C1", HY / "vf04a_r1g_A_s45006_00_bandfix.png", "R1g rendering correction",
                 "RC1 graphic comic ink", "H1 long straight loose", "C1 bronze", "pending",
                 "Strong correction toward the Aero/Varon avatar language: bold ink contours, flat planes, graphic highlights.",
                 ["Lips slightly thinner and face slightly more generic than R1.", "Band re-rendered by the model: reads closer to wraparound shades; sigil retained.",
                  "Flatter and more cel-like than the Aero avatar's painterly texture."],
                 band="v2b (model re-rendered)",
                 workflow="FLUX.2 Klein 4B, 2 reference latents (R1 H1/C1 + Aero/Varon avatars), prompt A, s45006"))
    c.append(ras("RAS-RC2-H1-C1", HY / "vf04a_r1g_C_s45011_00_bandfix.png", "R1g rendering correction",
                 "RC2 painterly ink", "H1 long straight loose", "C1 bronze", "pending",
                 "Moderate correction: selective ink contours, firmer planes, dry-brush texture, warmer rim light; keeps R1 realism.",
                 ["Face reads a little older/harder than R1.", "Band glossier, slightly shades-like."],
                 band="v2b (model re-rendered)",
                 workflow="FLUX.2 Klein 4B, 2 reference latents (R1 H1/C1 + Aero/Varon avatars), prompt C, s45011"))
    # --- approved references ---
    c.append(ref_char("Aero", {"portrait": VF / "refs/aero/aero-avatar.webp", "front": VF / "refs/aero/aero-front-hair.webp",
                               "leftProfile": VF / "refs/aero/aero-profile-hair.webp"}, "Approved Aero artwork (rendering reference)."))
    c.append(ref_char("Varon", {"portrait": VF / "refs/varon/varon-avatar.webp", "front": VF / "refs/varon/varon-front-hair.webp",
                                "leftProfile": VF / "refs/varon/varon-profile-hair.webp"}, "Approved Varon artwork (rendering reference)."))
    # comparable portrait crops (same square framing / head scale as the avatars) for R1, RC1, RC2
    for cand in c:
        if cand["id"] in ("RAS-R11-H1-C1", "RAS-RC1-H1-C1", "RAS-RC2-H1-C1"):
            import cv2, numpy as np
            src = np.asarray(Image.open(ROOT / cand["views"]["front"]["file"]).convert("RGB"))
            pad = Image.fromarray(cv2.copyMakeBorder(src, 172, 172, 336, 336, cv2.BORDER_REPLICATE))
            cx, cy, half = 336 + 290, 172 + 420, 310          # head ~ avatar scale
            p = A / cand["id"] / f"{cand['id']}_portrait.png"
            pad.crop((cx - half, cy - half, cx + half, cy + half)).resize((960, 960), Image.LANCZOS).save(p)
            cand["views"]["portrait"] = {"file": p.relative_to(ROOT).as_posix()}
            cand["limitations"] = cand["limitations"] + ["Portrait view = front panel edge-replicated and cropped square to the avatars' head scale (light background kept; not repainted)."]
    SL = VF / "style-lock/vfs01/candidates"
    VERD = {"A_klein": ("pending", "Experiment A, Klein ref-latents: candidate"), "B2_klein": ("pending", "Experiment B2, Klein ref-latents: candidate"),
            "A_uso": ("rejected", "USO: under-stylized generic painting, profiles"), "B_uso": ("rejected", "USO: generic, profiles"),
            "A_redux": ("rejected", "Redux: copies reference content, drifts to cel/anime"), "B_klein": ("rejected", "Feminine faces hardened/aged by masculine refs")}
    for f in sorted(SL.glob("vfs01_*_00.png")):
        job = f.stem[:-3]; parts = job.split("_")          # vfs01, EXP, method, stNN, sSEED
        exp, meth, st, seed = parts[1], parts[2], parts[3], parts[4]
        st_, summ = VERD.get(f"{exp}_{meth}", ("rejected", ""))
        who = "Noncanonical masculine (Exp A)" if exp == "A" else "Noncanonical feminine (Exp B)"
        render = {"klein": "Klein 4B ref-latents (Aero+Varon)", "uso": "USO style ref (FLUX.1-dev)",
                  "redux": f"Redux attn_bias {int(st[2:])/100:.2f} (FLUX.1-dev)"}[meth]
        cid = f"VFS01-{exp}-{meth}-{st}-{seed}"
        d = A / "style-lock"; d.mkdir(parents=True, exist_ok=True)
        p = d / f"{job}.png"; shutil.copy2(f, p)
        c.append({"id": cid, "dims": {"character": who, "revision": f"VF-STYLE-01 {'B2 (feminine-structure prompt)' if exp == 'B2' else exp}",
                  "render": render, "hair": "n/a", "complexion": "n/a", "band": "n/a", "accessories": "n/a", "variant": seed},
                  "views": {"portrait": {"file": p.relative_to(ROOT).as_posix()}}, "status": st_, "summary": summ,
                  "limitations": ["Noncanonical test subject for rendering reproducibility only (not a character).",
                                  "Style conditioning = approved Aero + Varon avatars only."],
                  "source": rel(f), "sha256": sha(f), "workflow": f"scripts/vfs01_style_lock.py {exp} {meth}; sidecar {rel(f.with_name(job + '.json'))}"})
    R = lambda **k: dict(character="Rassira", **k)
    base = dict(revision=rv, render=R1_RENDER, hair="H1 long straight loose", complexion="C1 bronze", band="v2b",
                accessories="earrings on", variant="—")
    aero = dict(character="Aero", revision="approved reference", render="Genesis Kinetic Realism (approved)",
                hair="approved", complexion="approved", band="n/a", accessories="n/a", variant="—")
    fem = dict(character="Noncanonical feminine (Exp B)", revision="VF-STYLE-01 B2 (feminine-structure prompt)",
               render="Klein 4B ref-latents (Aero+Varon)", hair="n/a", complexion="n/a", band="n/a", accessories="n/a", variant="s50003")
    modes = [
        {"key": "stylelock", "label": "0. Genesis Style Lock (VF-STYLE-01)", "view": "portrait", "left": aero, "right": fem,
         "note": "Approved Aero/Varon vs style-reproduction candidates (Exp A masculine, Exp B/B2 feminine), Rassira R1, RC1, RC2 - all in the same square portrait framing. Change character/revision/rendering/seed on either side."},
        {"key": "render", "label": "1. Rendering-style continuity", "view": "front",
         "left": R(**{**base}), "right": R(**{**base, "revision": "R1g rendering correction", "render": "RC2 painterly ink",
                                             "band": "v2b (model re-rendered)"}),
         "note": "Control (R1 painterly) vs a rendering-correction candidate. Switch the right panel's rendering profile to RC1, or use mode 6 to compare against Aero/Varon."},
        {"key": "hair", "label": "2. Hairstyle selection", "view": "leftProfile",
         "left": R(**base), "right": R(**{**base, "hair": "H4 high ponytail"}), "note": "Hairstyles H1-H5 on the same face (C1). The left profile shows the H3 shave and the H4 tie point."},
        {"key": "complexion", "label": "3. Complexion selection", "view": "front",
         "left": R(**base), "right": R(**{**base, "complexion": "C3 light olive"}), "note": "C1-C4 on the same H1 render (v7b remap)."},
        {"key": "accessory", "label": "4. Accessory selection", "view": "front",
         "left": R(**base), "right": R(**{**base, "accessories": "earrings off"}), "note": "Earrings are optional, not identity."},
        {"key": "identity", "label": "5. Character identity (original vs revised)", "view": "sheet",
         "left": R(**{**base, "revision": "R1 (Gate A)"}), "right": R(**base), "note": "Gate A original vs the R1.1 hygiene revision."},
        {"key": "cross", "label": "6. Cross-character consistency", "syncView": False, "leftView": "front", "rightView": "portrait",
         "left": R(**{**base, "revision": "R1g rendering correction", "render": "RC2 painterly ink", "band": "v2b (model re-rendered)"}),
         "right": dict(character="Aero", revision="approved reference", render="Genesis Kinetic Realism (approved)",
                       hair="approved", complexion="approved", band="n/a", accessories="n/a", variant="—"),
         "note": "Rassira beside the approved Aero/Varon artwork. Change the right panel's character to Varon; views unsynced."},
    ]
    return {"title": "Genesis Visual Forge — review", "subtitle": "Genesis Style Lock · Rassira appearance (rendering, hairstyle, complexion, accessories) — local, private",
            "generated": datetime.datetime.now().isoformat(timespec="seconds"),
            "notice": "Local review package. Private artwork: do not publish. Unavailable combinations are reported, never synthesized. "
                      "Statuses are candidates pending owner review unless marked.",
            "dimensions": [{"key": k, "label": l} for k, l in DIMS], "views": [{"key": k, "label": l} for k, l in VIEWS],
            "statuses": STATUSES, "candidates": c, "modes": modes}


def sheets(cat):
    S = ROOT / "sheets"; S.mkdir(parents=True, exist_ok=True)
    try:
        F = ImageFont.truetype("arial.ttf", 22); FB = ImageFont.truetype("arialbd.ttf", 30)
    except Exception:
        F = FB = ImageFont.load_default()
    byid = {c["id"]: c for c in cat["candidates"]}

    def tile(path, size, box=None):
        im = Image.open(ROOT / path).convert("RGB")
        if box: im = im.crop(box)
        im.thumbnail(size, Image.LANCZOS)
        t = Image.new("RGB", size, (226, 221, 214)); t.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2)); return t

    # rendering continuity: Rassira face crops beside the avatars at comparable head scale
    items = [("R1 control (painterly)", byid["RAS-R11-H1-C1"]["views"]["front"]["file"], (40, 130, 500, 690)),
             ("RC1 graphic comic ink", byid["RAS-RC1-H1-C1"]["views"]["front"]["file"], (40, 130, 500, 690)),
             ("RC2 painterly ink", byid["RAS-RC2-H1-C1"]["views"]["front"]["file"], (40, 130, 500, 690)),
             ("Aero (approved)", byid["AERO-REF"]["views"]["portrait"]["file"], (120, 0, 900, 960)),
             ("Varon (approved)", byid["VARON-REF"]["views"]["portrait"]["file"], (60, 0, 900, 1020))]
    W_, H_ = 520, 640
    sh = Image.new("RGB", (len(items) * (W_ + 12) + 12, H_ + 120), (232, 228, 222)); d = ImageDraw.Draw(sh)
    d.text((14, 12), "VF-04A Rassira — rendering continuity (H1/C1 control) vs approved Aero/Varon", fill=(20, 20, 20), font=FB)
    for i, (lab, p, box) in enumerate(items):
        x = 12 + i * (W_ + 12); sh.paste(tile(p, (W_, H_), box), (x, 90)); d.text((x, 60), lab, fill=(20, 20, 20), font=F)
    sh.save(S / "RASSIRA_R1g_rendering_continuity_sheet.png")
    # revised catalog sheet: hairstyles (left profile) + complexions (front) + accessories
    rows = [("Hairstyles (left profile, C1)", [(cid, "leftProfile") for cid in
             ("RAS-R11-H1-C1", "RAS-R11-H2-C1", "RAS-R11-H3b-C1", "RAS-R11-H4-C1", "RAS-R11-H5-C1", "RAS-R1-H3orig-C1")]),
            ("Hairstyles (front, C1)", [(cid, "front") for cid in
             ("RAS-R11-H1-C1", "RAS-R11-H2-C1", "RAS-R11-H3b-C1", "RAS-R11-H4-C1", "RAS-R11-H5-C1", "RAS-R1-H3orig-C1")]),
            ("Complexions v7b (front, H1) + earrings off", [(cid, "front") for cid in
             ("RAS-R11-H1-C1", "RAS-R11-H1-C2", "RAS-R11-H1-C3", "RAS-R11-H1-C4", "RAS-R11-H1-C1-noear")])]
    tw, th = 400, 800
    sh = Image.new("RGB", (6 * (tw + 10) + 10, 80 + len(rows) * (th + 50)), (232, 228, 222)); d = ImageDraw.Draw(sh)
    d.text((14, 12), "VF-04A Rassira — R1.1 appearance catalog (same face; revised)", fill=(20, 20, 20), font=FB)
    for r, (lab, its) in enumerate(rows):
        y = 70 + r * (th + 50); d.text((14, y), lab, fill=(20, 20, 20), font=F)
        for i, (cid, v) in enumerate(its):
            x = 10 + i * (tw + 10)
            sh.paste(tile(byid[cid]["views"][v]["file"], (tw, th), (0, 80, 528, 1000)), (x, y + 32))
            d.text((x + 4, y + 36), f"{cid} [{byid[cid]['status']}]", fill=(20, 20, 20), font=F)
    sh.save(S / "RASSIRA_R11_appearance_catalog_sheet.png")
    # Genesis Style Lock sheet: same square portrait framing for every subject
    sl = [("Aero (approved)", "AERO-REF"), ("Varon (approved)", "VARON-REF")]
    sl += [(f"Exp A Klein {x}", f"VFS01-A-klein-st100-{x}") for x in ("s50001", "s50003")]
    sl += [(f"Exp B2 Klein {x}", f"VFS01-B2-klein-st100-{x}") for x in ("s50001", "s50003")]
    sl += [("Rassira R1 (identity ref)", "RAS-R11-H1-C1"), ("Rassira RC1 (not approved)", "RAS-RC1-H1-C1"), ("Rassira RC2 (not approved)", "RAS-RC2-H1-C1")]
    T = 440; cols = 5; rows_ = (len(sl) + cols - 1) // cols
    sh = Image.new("RGB", (cols * (T + 10) + 10, 70 + rows_ * (T + 40)), (232, 228, 222)); d = ImageDraw.Draw(sh)
    d.text((14, 12), "VF-STYLE-01 Genesis Style Lock: approved refs vs Klein reproduction (masculine / feminine) vs Rassira", fill=(20, 20, 20), font=FB)
    for i, (lab, cid) in enumerate(sl):
        x, y = 10 + (i % cols) * (T + 10), 60 + (i // cols) * (T + 40)
        sh.paste(Image.open(ROOT / byid[cid]["views"]["portrait"]["file"]).convert("RGB").resize((T, T), Image.LANCZOS), (x, y + 30))
        d.text((x, y + 4), lab, fill=(20, 20, 20), font=F)
    sh.save(S / "VFS01_GENESIS_STYLE_LOCK_sheet.png")
    # original Gate A sheet (copy, unchanged)
    shutil.copy2(VF / "comparisons/rassira/RASSIRA_R1_GATE_A_candidates.png", S / "RASSIRA_R1_GATE_A_candidates_ORIGINAL.png")
    for f in S.glob("*.png"):
        shutil.copy2(f, VF / "comparisons/rassira" / f.name) if not (VF / "comparisons/rassira" / f.name).exists() else None


def main():
    if ROOT.exists():
        raise SystemExit(f"{ROOT} exists; never overwritten. Bump PKG.")
    ROOT.mkdir(parents=True)
    for f in ("index.html", "review.css", "review.js"):
        shutil.copy2(APP / f, ROOT / f)
    cat = build_catalog()
    (ROOT / "catalog.json").write_text(json.dumps(cat, indent=2), encoding="utf-8")
    (ROOT / "catalog.js").write_text("window.REVIEW_CATALOG = " + json.dumps(cat, indent=1) + ";\n", encoding="utf-8")
    sheets(cat)
    shutil.copy2(VF / "vf04a/R1G_R1_1_LOG.md", ROOT / "PROVENANCE_AND_LIMITATIONS.md")
    shutil.copy2(VF / "style-lock/VFS01_LOG.md", ROOT / "VFS01_STYLE_LOCK_LOG.md")
    files = sorted(p for p in ROOT.rglob("*") if p.is_file())
    manifest = {"package": PKG, "generated": cat["generated"], "open": "index.html",
                "files": [{"path": p.relative_to(ROOT).as_posix(), "sha256": sha(p), "bytes": p.stat().st_size} for p in files]}
    (ROOT / "MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    z = VF / "review" / f"{PKG}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(ROOT.rglob("*")):
            if p.is_file():
                zf.write(p, f"{PKG}/{p.relative_to(ROOT).as_posix()}")
    print(len(files) + 1, "files;", z, z.stat().st_size // 1024, "KiB; zip sha256", sha(z))


if __name__ == "__main__":
    main()
