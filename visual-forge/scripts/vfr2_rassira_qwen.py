"""Rassira on Qwen-Image 2.1 Turbo (owner request relayed 2026-12-13): resume Rassira, focus first.

1. design   - Miraluka x Dathomiri witch combination: three costume/culture directions as character sheets.
2. paperdoll - paper-doll base references: bald, plain charcoal underwear, barefoot, front / left profile / rear
               turnaround in ONE image (for cross-view consistency), cut into 480x900 frames matching the
               existing fitting bases (refs/rassira/originals/fitting-bases__*, refs/aero/*-base).

Method: the owner-approved Qwen recipe (VF-STYLE-02 follow-ups): strong S2 style text + short subject + separate species
anchor. Text-to-image only: no reference images, no LoRA. Identity comes from her written record/brief (R0 recovery
table) and the approved R1 face description; the R1 images themselves are not generation inputs.
Never reads api_bridge/gm/characters/rassira/hidden_ledger.yml or prompts.md.
"""
import argparse, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import vfs02_benchmark as r1                 # noqa: E402
import vfs02q_qwen_followups as q            # noqa: E402
import genesis_vf as gv                      # noqa: E402

OUT = Path("E:/StarWars/visual-forge/vf04a/r2-qwen")
STYLE = q.STYLES["S2"]

IDENTITY = ("Original adult Miraluka woman, a Dathomiri-trained witch and bounty hunter of the Star Wars High Republic "
            "era: an occult femme fatale. Petite, curvaceous, conditioned athletic build, about 160 cm tall. Angular, "
            "unconventionally beautiful mature face with high cheekbones, full dark lips and a composed, faintly amused, "
            "judging expression. Warm bronze skin.")
HAIR = "Extremely straight glossy black hair falling past the chest."
BAND = ("Miraluka traits, in every view: she has no visible eyes. Her whole eye area is covered by a contour-fitted matte "
        "obsidian band that wraps from temple to temple, engraved with fine metal ritual geometry, with one small "
        "acid-green status light at her left temple. It is a sculpted cybernetic band, not a cloth blindfold, goggles or a "
        "visor.")
MARKS = ("Dathomiri witch heritage, in every view: bold black claw-stripe markings sweep across her cheekbones and jaw, "
         "down her neck, over her shoulders and along her arms and thighs.")
EARS = "Human-shaped ears."

COSTUMES = {
    "D1_huntress": ("She wears fitted 'occult huntress' attire in hunter green and obsidian: a high-collared sleeveless "
                    "bodice of technical fabric and dark leather, a short hooded half-cape lined in deep burgundy, wrapped "
                    "forearm guards, a belt hung with small ritual charms and pouches, fitted trousers and tall soft boots."),
    "D2_nightsister": ("She wears layered Dathomiri witch robes in deep burgundy and obsidian over fitted dark leather: a deep "
                       "hood, an asymmetric draped sash, small carved bone-and-metal talismans, wrapped forearms and tall "
                       "boots."),
    "D3_veiled": ("She wears a deep obsidian hood with a sheer burgundy veil hanging below the band over her lower face, a "
                  "fitted hunter-green bodysuit with dark leather panels, a slim utility belt with ritual charms, and tall "
                  "boots."),
}

PAPERDOLL = ("Character turnaround base reference for a paper-doll clothing system, on a plain flat medium-grey background: "
             "the same woman shown three times side by side at exactly the same scale, standing on the same floor line. "
             "Left: front view. Middle: left profile, facing left. Right: rear view. Identical neutral standing pose in all "
             "three views: standing straight, feet slightly apart and flat on the floor, arms relaxed and held slightly away "
             "from the body, hands open beside the thighs. Entire body visible from the top of the head to the bare feet in "
             "every view. She is completely bald, with a smooth shaved scalp. She wears only plain fitted charcoal-grey "
             "athletic underwear: a simple sports bra and boy-short briefs. Barefoot. No other clothing, no jewellery, no "
             "props. No text, no labels.")
BODY = ("Petite curvaceous conditioned athletic build, about 160 cm tall: defined waist, full hips and thighs, toned arms "
        "and legs, natural feminine proportions.")
EYELESS = ("Miraluka traits, in every view: she has no eyes. Where her eyes would be there is only smooth, unbroken skin "
           "over shallow sockets, with no eyelids, no eyelashes and no eyeballs.")


def run(stage, name, pos, seed, w, h, extra):
    out = OUT / stage; out.mkdir(parents=True, exist_ok=True)
    job = f"vfr2_{stage}_{name}_s{seed}"
    if (out / f"{job}_00.png").exists():
        print(f"[{job}] exists -- skip"); return
    g = r1.qwen_graph(pos, seed, w, h)
    meta = {"milestone": "VF-04A Rassira R2 on Qwen (owner request 2026-12-13)", "stage": stage, "variant": name,
            "model_label": r1.MODELS["qwen21turbo"]["label"], "model_files": r1.MODELS["qwen21turbo"]["files"],
            "seed": seed, "width": w, "height": h, "executed_positive": pos,
            "method": "native text-to-image (no reference images, no LoRA)", **extra}
    with r1.GpuSampler() as gs:
        side = gv.run_job(g, job, out, meta, timeout=1800)
    side["gpu_peak_mib"] = max(gs.samples) if gs.samples else None
    (out / f"{job}.json").write_text(json.dumps(side, indent=2), encoding="utf-8")


def stage_design():
    for ck, cos in COSTUMES.items():
        pos = "\n\n".join([STYLE, IDENTITY + " " + HAIR + " " + cos, BAND + " " + MARKS + " " + EARS,
                           q.SHEET_PRESENTATION])
        for seed in (74001, 74002, 74003):
            run("design", ck, pos, seed, 1536, 1024, {"costume": ck})


def stage_paperdoll():
    for vk, anchor in (("band", BAND), ("eyeless", EYELESS)):
        pos = "\n\n".join([STYLE, IDENTITY + " " + BODY, anchor + " " + MARKS + " " + EARS, PAPERDOLL])
        seeds = (75001, 75002, 75003, 75004) if vk == "band" else (75001, 75002)
        for seed in seeds:
            run("paperdoll", vk, pos, seed, 1536, 960, {"face": vk, "layout": "front | left profile | rear"})


# v2 anchors: Qwen drew the v1 band as a domino mask with eyes visible through it, and drew eyes on the "eyeless" face.
BAND2 = ("Miraluka traits, in every view: she has no visible eyes. A solid, opaque, seamless matte obsidian band covers her "
         "face from the brow line down to the top of the cheekbones and wraps around both temples. The band has no eye "
         "holes, no lenses, no slits and no openings of any kind: nothing of her eyes can be seen. Fine engraved metal "
         "ritual lines run along its surface, with one tiny acid-green light at her left temple. A sculpted cybernetic band, "
         "not a mask with eye holes, not a cloth blindfold, not goggles.")
EYELESS2 = ("Miraluka traits, in every view: she is an eyeless species. Her face has no eyes at all: the area between brow "
            "and cheekbone is smooth, closed, blank skin, like a featureless sculpted mask of skin, with no eyelids, no "
            "eyelashes, no eye lines and no pupils. Her brows sit above smooth skin.")


def stage_design2():
    for ck, cos in COSTUMES.items():
        pos = "\n\n".join([STYLE, IDENTITY + " " + HAIR + " " + cos, BAND2 + " " + MARKS + " " + EARS,
                             q.SHEET_PRESENTATION])
        for seed in (74001, 74002, 74003):
            run("design", ck + "_b2", pos, seed, 1536, 1024, {"costume": ck, "band_anchor": "v2"})


def stage_paperdoll2():
    for vk, anchor, seeds in (("band2", BAND2, (75001, 75002, 75003, 75004)), ("eyeless2", EYELESS2, (75001, 75002, 75003))):
        pos = "\n\n".join([STYLE, IDENTITY + " " + BODY, anchor + " " + MARKS + " " + EARS, PAPERDOLL])
        for seed in seeds:
            run("paperdoll", vk, pos, seed, 1536, 960, {"face": vk, "layout": "front | left profile | rear"})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--stage", required=True)
    {"design": stage_design, "paperdoll": stage_paperdoll, "design2": stage_design2, "paperdoll2": stage_paperdoll2}[ap.parse_args().stage]()
