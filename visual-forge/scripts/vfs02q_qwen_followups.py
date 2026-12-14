"""VF-STYLE-02 follow-ups on the owner's preferred model, Qwen-Image 2.1 Turbo BF16 (owner, 2026-12-13).

Stages, run in the owner's order:
  variety  - seed-only baseline (4 seeds) vs. reworded individual features (face / build / hair), 2 seeds each
  style    - 3 stronger style wordings vs. the R2 style (A-D, 2 seeds)
  sheet    - character reference sheets (full body + head close-ups) in one image
  togruta  - optional finalist challenge (Addendum sec. 11) on Qwen; the NoobAI comparison is in --stage togruta_noob

Text-to-image only: the same official 8-step Turbo graph as the benchmark, with no reference images or LoRAs. Outputs go
to style-lock/vfs02q/<stage>/; existing files are never overwritten.
"""
import argparse, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import vfs02_benchmark as r1     # noqa: E402
import vfs02r2_benchmark as r2   # noqa: E402
import genesis_vf as gv          # noqa: E402

OUTROOT = r1.ROOT.parent / "vfs02q"


def paras(s):
    return r2.subject_without_rendering(s).split("\n\n")


# ---- Stage 1: individual-feature wordings (replace the subject's appearance paragraph only) ----
VARIANTS = {
"A": [
 "Handsome young adult Echani man with a narrow angular face, hooded watchful grey eyes, high sharp cheekbones, a fine straight nose and a thin knowing smile, pale warm complexion, short swept-back tousled silver-white hair, lean wiry duelist's build.",
 "Handsome young adult Echani man with a broad square jaw, deep-set pale eyes under thick straight brows, a slightly crooked nose from an old break, pale warm complexion, shaggy chin-length silver-white hair falling in heavy locks, broad-shouldered powerful athletic build.",
 "Handsome young adult Echani man with a heart-shaped face, large bright silver-blue eyes, softer youthful features and a mischievous grin, pale warm complexion, silver-white undercut with a long swept top falling over one eye, slender agile build.",
 "Handsome young adult Echani man with a long oval face, calm heavy-lidded eyes, an aquiline nose and composed mouth, pale warm complexion, long silver-white hair tied in a low knot with loose strands framing the face, tall rangy build.",
],
"B": [
 "Striking young adult Chiss woman with a sharp angular face, narrow glowing red eyes, high cheekbones and a cool, appraising expression, natural deep-blue skin, sleek blue-black hair cut in a precise jaw-length bob, slim elegant build.",
 "Striking young adult Chiss woman with a soft round face, large warm red eyes, full lips and a faint amused smile, natural deep-blue skin, voluminous blue-black curls pinned up with loose ringlets, graceful curvy build.",
 "Striking young adult Chiss woman with a strong square jaw, intense deep-set red eyes, a straight nose and a determined expression, natural deep-blue skin, blue-black hair braided tightly back along the scalp, broad-shouldered athletic build.",
 "Striking young adult Chiss woman with a delicate heart-shaped face, wide-set red eyes, a small pointed chin and a reserved, observant expression, natural deep-blue skin, very long straight blue-black hair worn loose past the shoulders, tall willowy build.",
],
"C": [
 "Clearly adult Mirialan woman with a compact, curvaceous athletic physique, a round face with full cheeks and bright amber eyes, green skin with a row of small dark diamond markings across the nose and cheeks, short tousled black hair, cheerful confident presence.",
 "Clearly adult Mirialan woman with a tall, long-legged athletic physique, a long angular face with narrow dark eyes, olive-green skin with bold dark chevron markings on the chin and brow, black hair in a high tight ponytail, cool focused presence.",
 "Clearly adult Mirialan woman with a powerful muscular physique, a square jaw and heavy brows, deep emerald-green skin with fine dark dotted lines under the eyes, dark brown hair in thick twin braids, tough unflinching presence.",
 "Clearly adult Mirialan woman with a petite, compact curvaceous physique, a heart-shaped face with large dark eyes, pale sage-green skin with delicate dark geometric bars along the cheekbones, long wavy dark hair swept over one shoulder, sly charming presence.",
],
}

# ---- Stage 2: stronger style wordings ----
STYLES = {
"S0": r2.R2_STYLE,
"S1": ("Anime-influenced Star Wars character concept art with crisp, confident ink linework: bold tapered outer contours, "
       "thin interior lines, clean hard-edged cel shadow shapes with a single soft painted gradient, smooth matte skin. "
       "Stylized adult face with large almond eyes, dark defined upper lash line, bright iris highlight, small simplified nose, "
       "full lips. Hair drawn as large sharp-tipped clumped locks with crisp glossy highlight bands. Idealized heroic "
       "proportions. Layered Star Wars costume with clear cloth, leather and metal separation. Muted earthy palette with "
       "one saturated accent."),
"S2": ("Stylized anime-influenced Star Wars character illustration in a modern character-design-sheet style: strongly "
       "stylized adult face with large expressive almond eyes, thick dark upper lash line, vivid coloured iris with "
       "sparkle highlight, minimal nose, defined lips, sharp expressive brows; dramatic hair in big sweeping sharp-tipped "
       "locks with flyaway strands and glossy highlight bands. Clean tapered lineart, two-tone cel shading with soft "
       "painted blending, idealized long-limbed heroic proportions. Layered Star Wars costume with clear cloth, leather "
       "and metal separation. Muted earthy palette with one saturated accent."),
"S3": ("Polished anime-style Star Wars character art with semi-realistic anatomy: clean uniform-weight lineart, flat cel "
       "base colours with crisp shadow shapes and subtle airbrushed gradients, rim light. Adult anime face with large "
       "sharp almond eyes, bold lash line, bright reflective iris, tiny nose, glossy lips, sharp brows; hair rendered as "
       "bold graphic clumps with sharp points and strong specular bands. Idealized heroic proportions. Layered Star Wars "
       "costume with clear cloth, leather and metal separation. Muted earthy palette with one saturated accent."),
}
STYLES_EQUIP = {
"S0": r2.R2_STYLE_EQUIP,
"S1": ("Anime-influenced Star Wars equipment concept art with crisp, confident ink linework: bold tapered outer contours, "
       "thin interior seam lines, clean hard-edged cel shadow shapes with a single soft painted gradient, clear cloth, "
       "leather and metal separation, muted earthy palette with one saturated accent, clean design-sheet presentation."),
"S2": ("Stylized anime-influenced Star Wars equipment illustration in a modern design-sheet style: clean tapered lineart, "
       "two-tone cel shading with soft painted blending, clear cloth, leather and metal separation, muted earthy palette "
       "with one saturated accent, clean design-sheet presentation."),
"S3": ("Polished anime-style Star Wars equipment art: clean uniform-weight lineart, flat cel base colours with crisp "
       "shadow shapes and subtle airbrushed gradients, clear cloth, leather and metal separation, muted earthy palette "
       "with one saturated accent, clean design-sheet presentation."),
}

# ---- Stage 3: character-sheet presentation (replaces the subject's composition paragraph) ----
SHEET_PRESENTATION = (
    "Presented as a character reference sheet on a plain light background: on the left, one large full-length front view "
    "of the character standing in a relaxed confident pose, entire figure visible from head to boots, feet on the ground; "
    "on the right, two head-and-shoulders close-ups of the same character stacked vertically, one three-quarter view and "
    "one profile view, with consistent face, hair, colours and costume across all views. No text, no labels."
)


def comp_index(p):
    """Index of the composition/framing paragraph in the subject paragraphs."""
    keys = ("Head-and-shoulders portrait", "Full-length front-facing")
    for i, t in enumerate(p):
        if t.startswith(keys):
            return i
    raise ValueError("no composition paragraph")


def drop_crop_paras(p):
    return [t for t in p if not t.startswith(("Entire character visible", "Original character design", "Original Chiss"))]


TOGRUTA = """Original adult female Togruta entertainer living within the Star Wars High Republic galaxy.

Captivating and expressive young adult woman with graceful athletic proportions, distinctive warm copper-orange skin, individually designed ivory facial markings, anatomically integrated montrals and lekku with elegant deep-indigo and ivory patterns.

Her expression and body language communicate charisma, intelligence, warmth, confidence and artistic sophistication.

Wearing carefully constructed science-fantasy performer fashion with refined technical textiles, elegant layered fabric, intentional asymmetry, restrained metallic ornamentation and accessories designed specifically to accommodate Togruta anatomy.

The character should feel like a professional entertainer with her own sophisticated personal style rather than a generic alien dancer or fantasy princess.

Preserve coherent species anatomy. Montrals and lekku are biological structures rather than hair."""
TOG_FRAMES = {
    "portrait": ("Three-quarter character portrait, head and upper torso, composed confident pose, subdued neutral "
                 "background, warm directional key light and controlled cool fill.", (1024, 1024)),
    "fullbody": ("Full-length front-facing pose, entire figure visible from head (including the tips of the montrals) to "
                 "feet, feet resting on a consistent ground plane, simple neutral background.", (832, 1216)),
    "sheet": (SHEET_PRESENTATION, (1536, 1024)),
}
NOOB_TOG = {
    "portrait": "upper body, three-quarter view, simple background",
    "fullbody": "full body, standing, front view, head to toe, simple background",
}
NOOB_TOG_SUBJ = ("original adult female Togruta entertainer, copper-orange skin, ivory facial markings, montrals, lekku "
                 "with deep-indigo and ivory stripes, no hair, charismatic confident expression, refined layered performer "
                 "fashion, technical textiles, asymmetric drape, restrained metal ornaments")


def run(stage, name, pos, seed, w, h, extra, neg=None, model="qwen21turbo"):
    out = OUTROOT / stage; out.mkdir(parents=True, exist_ok=True)
    job = f"vfs02q_{stage}_{name}_s{seed}"
    if (out / f"{job}_00.png").exists():
        print(f"[{job}] exists -- skip"); return
    g = r1.qwen_graph(pos, seed, w, h) if model == "qwen21turbo" else r1.sdxl_graph(model, pos, neg, seed, w, h)
    meta = {"milestone": "VF-STYLE-02 follow-up (owner-approved, 2026-12-13)", "stage": stage, "variant": name,
            "model_key": model, "model_label": r1.MODELS[model]["label"], "model_files": r1.MODELS[model]["files"],
            "seed": seed, "width": w, "height": h, "executed_positive": pos, "executed_negative": neg,
            "method": "native text-to-image (no reference conditioning, no LoRA)", **extra}
    with r1.GpuSampler() as gs:
        side = gv.run_job(g, job, out, meta, timeout=1800)
    side["gpu_peak_mib"] = max(gs.samples) if gs.samples else None
    (out / f"{job}.json").write_text(json.dumps(side, indent=2), encoding="utf-8")


def stage_variety():
    for s in "ABC":
        w, h = r1.RES[s]
        base = r2.R2_STYLE + "\n\n" + r2.subject_without_rendering(s)
        for seed in (72001, 72002, 72003, 72004):
            run("variety", f"{s}_base", base, seed, w, h, {"subject": s, "kind": "seed-only baseline (R2 prompt)"})
        for i, v in enumerate(VARIANTS[s], 1):
            p = paras(s); p[1] = v
            if s == "C":   # keep the anatomy paragraph but drop its build words that would fight the variant build
                p[2] = ("Strong but controlled muscular definition, natural feminine curves, believable anatomical volume, "
                        "natural waist-to-hip transition, anatomically coherent hands and feet.")
            pos = r2.R2_STYLE + "\n\n" + "\n\n".join(p)
            for seed in (72001, 72002):
                run("variety", f"{s}_v{i}", pos, seed, w, h, {"subject": s, "kind": "reworded individual features",
                                                               "variant_text": v})


def stage_style():
    for sk in ("S1", "S2", "S3"):
        for s in "ABCD":
            w, h = r1.RES[s]
            st = STYLES_EQUIP[sk] if s == "D" else STYLES[sk]
            pos = st + "\n\n" + r2.subject_without_rendering(s)
            for seed in (72001, 72002):
                run("style", f"{sk}_{s}", pos, seed, w, h, {"subject": s, "style_key": sk, "style_text": st})


def stage_sheet(style_key):
    st = STYLES[style_key]
    for s in "ABC":
        for vi in (0, 1, 3):   # base appearance + two reworded variants: sheets for different individuals
            p = paras(s)
            if vi: p[1] = VARIANTS[s][vi - 1]
            p[comp_index(p)] = SHEET_PRESENTATION
            p = drop_crop_paras(p)
            pos = st + "\n\n" + "\n\n".join(p)
            for seed in (72001, 72002):
                run("sheet", f"{style_key}_{s}_v{vi}", pos, seed, 1536, 1024,
                    {"subject": s, "style_key": style_key, "appearance_variant": vi})


def stage_togruta(style_key):
    st = STYLES[style_key]
    for fk, (frame, (w, h)) in TOG_FRAMES.items():
        pos = st + "\n\n" + TOGRUTA + "\n\n" + frame
        for seed in (73001, 73002, 73003):
            run("togruta", f"qwen_{style_key}_{fk}", pos, seed, w, h, {"subject": "Togruta entertainer (Addendum sec. 11)",
                                                                       "style_key": style_key, "frame": fk})


def stage_togruta_noob():
    m = r1.MODELS["noobai11eps"]
    for fk, (w, h) in (("portrait", (1024, 1024)), ("fullbody", (832, 1216))):
        pos = m["prefix"] + NOOB_TOG_SUBJ + ", " + NOOB_TOG[fk] + ", " + r2.TAG_STYLE
        neg = m["neg_prefix"] + r2.R2_NEG + (", human ears, hair, cropped feet, multiple views" if fk == "fullbody"
                                             else ", human ears, hair, multiple views")
        for seed in (73001, 73002, 73003):
            run("togruta", f"noobai_{fk}", pos, seed, w, h, {"subject": "Togruta entertainer (Addendum sec. 11)",
                                                              "frame": fk, "style": "R2 tags"}, neg=neg, model="noobai11eps")




def stage_style_short():
    """Diagnostic: are the long Addendum subject paragraphs anchoring Qwen's rendering? Same S2/S3 style text,
    but the condensed subject description (the SDXL text) instead of the full paragraphs."""
    for sk in ("S2", "S3"):
        for s in "ABCD":
            w, h = r1.RES[s]
            st = STYLES_EQUIP[sk] if s == "D" else STYLES[sk]
            pos = st + "\n\n" + r1.SDXL_SUBJECT[s][0].upper() + r1.SDXL_SUBJECT[s][1:] + "."
            for seed in (72001, 72002):
                run("style", f"{sk}short_{s}", pos, seed, w, h, {"subject": s, "style_key": sk + "short",
                    "style_text": st, "note": "condensed subject text (diagnostic)"})


# ---- Stage 3 (revised after the style diagnostic): strong style + SHORT subject + species anchor + sheet layout ----
SHEET_COSTUME = {
    "A": "He wears charcoal Jedi field garments: an overlapping tailored tunic with a high neckline, layered technical fabric, a dark leather belt with small pouches, fitted trousers and tall dark boots.",
    "B": "She wears a tailored dark charcoal and deep-indigo Republic intelligence uniform: structured refined shoulders, subtle metallic fastenings, an elegant high neckline, fitted trousers and polished dark boots.",
    "C": "She wears fitted science-fantasy bounty-hunter clothing: a tailored technical-fabric top, fine dark leather panels, an independent utility belt with pouches, asymmetric hip panels, fitted trousers and practical combat boots.",
}
SHEET_BASE_LOOK = {
    "A": "Handsome young adult Echani man with a refined lean athletic build, pale warm complexion, defined cheekbones, a refined strong jaw, observant eyes and tousled silver-white hair.",
    "B": "Striking young adult Chiss woman with natural deep-blue skin, red Chiss eyes, sophisticated feminine features and blue-black hair in elegant flowing waves, graceful athletic build.",
    "C": "Clearly adult Mirialan woman with a compact, curvaceous athletic physique, green skin with selective dark geometric facial markings and dark flowing hair.",
}
SPECIES_ANCHOR = {
    "A": "Echani traits: pale skin and naturally silver-white hair.",
    "B": "Chiss traits, in every view: deep-blue skin over the whole face, neck and hands, and glowing red eyes. Not human skin.",
    "C": "Mirialan traits, in every view: green skin over the whole face and body, with dark geometric facial markings. Not human skin.",
}
SHEET_TITLE = {"A": "Original Echani Jedi duelist, Star Wars High Republic era.",
               "B": "Original Chiss Republic intelligence officer, Star Wars High Republic era.",
               "C": "Original Mirialan frontier bounty hunter, Star Wars High Republic era."}


def stage_sheet2(style_key="S2"):
    st = STYLES[style_key]
    for s in "ABC":
        for vi in (0, 1, 2):
            look = SHEET_BASE_LOOK[s] if vi == 0 else VARIANTS[s][vi - 1]
            pos = "\n\n".join([st, SHEET_TITLE[s] + " " + look + " " + SHEET_COSTUME[s], SPECIES_ANCHOR[s], SHEET_PRESENTATION])
            for seed in (72001, 72002):
                run("sheet", f"{style_key}_{s}_v{vi}", pos, seed, 1536, 1024,
                    {"subject": s, "style_key": style_key, "appearance_variant": vi,
                     "note": "strong style + short subject + species anchor + reference-sheet layout"})


# ---- Stage 4 (revised): Togruta finalist challenge, short subject + species anchor ----
TOG_SHORT = ("Original adult female Togruta entertainer of the Star Wars High Republic galaxy. Captivating, expressive "
             "young adult woman with graceful athletic proportions, warm copper-orange skin and individually designed "
             "ivory facial markings; charismatic, warm, confident expression. She wears sophisticated science-fantasy "
             "performer fashion: refined technical textiles, elegant layered fabric with intentional asymmetry, restrained "
             "metallic ornaments shaped to fit around her montrals and lekku. A professional entertainer with her own "
             "personal style, not a generic alien dancer or fantasy princess.")
TOG_ANCHOR = ("Togruta anatomy, in every view: two curved, hollow, horn-like montrals rising from the top of the head and "
              "three thick tapering lekku (head-tails) - two hanging down over the front of the shoulders and one down the "
              "back - all with deep-indigo and ivory stripe patterns. Montrals and lekku are living skin, not hair; she has "
              "no hair.")


def stage_togruta2(style_key="S2"):
    st = STYLES[style_key]
    for fk, (frame, (w, h)) in TOG_FRAMES.items():
        pos = "\n\n".join([st, TOG_SHORT, TOG_ANCHOR, frame])
        for seed in (73001, 73002, 73003):
            run("togruta", f"qwen_{style_key}_{fk}", pos, seed, w, h,
                {"subject": "Togruta entertainer (Addendum sec. 11, condensed)", "style_key": style_key, "frame": fk})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--stage", required=True); ap.add_argument("--style", default="S1")
    a = ap.parse_args()
    {"variety": stage_variety, "style": stage_style, "sheet": lambda: stage_sheet(a.style),
     "togruta": lambda: stage_togruta(a.style), "togruta_noob": stage_togruta_noob, "style_short": stage_style_short, "sheet2": lambda: stage_sheet2(a.style), "togruta2": lambda: stage_togruta2(a.style)}[a.stage]()
