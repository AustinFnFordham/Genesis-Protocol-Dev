"""P00 base turnarounds for the 5 paper-doll characters (owner direction 2026-12-13).

Each: Qwen-Image 2.1 Turbo, refs = [identity image, P00 layout mannequins (pd_poses, true heights, shared scale)],
1536x960 = three 512x960 panels (front | left profile facing left | rear), floor at y=940 in each panel.
Nothing baked on except underwear (+ species anatomy and skin markings). Rhowarr's originals are read only.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa: E402

LAY = "E:/StarWars/visual-forge/paperdoll/layouts/P00_layout_{}_mannequin.png"
CHARS = {
    "rassira": dict(
        ref="E:/StarWars/visual-forge/vf04a/r2-qwen/design/vfr2_design_D1_huntress_s74003_00.png",
        face="E:/StarWars/visual-forge/paperdoll/layouts/ref_rassira_s74003_face.png",
        who="woman", pr="her",
        identity=("adult Miraluka woman, warm bronze skin, angular face, full dark lips, bold black claw-stripe witch "
                  "markings on her cheekbones, jaw, neck, shoulders, arms and thighs, petite curvaceous athletic build, "
                  "about 160 cm"),
        head=("She is completely bald with a smooth shaved scalp: no hair at all. Miraluka face: she has a full, natural "
              "face with eyebrows, a defined brow ridge, a normal nose, high cheekbones and full dark lips, but no eyes: "
              "below each eyebrow the eye area is smooth, softly shadowed, closed bronze skin, like sealed lids without "
              "lashes, with no eyeballs, irises or eyelashes. Not a blank mannequin face. No band, mask or blindfold."),
        under="She wears only plain fitted charcoal-grey athletic underwear, a simple sports bra and boy-short briefs.",
        seeds=(77001, 77002, 77003, 77004)),
    "aero": dict(
        ref="E:/StarWars/visual-forge/refs/aero/aero-avatar.webp", who="young man", pr="his",
        identity=("adult 20-year-old male Echani, pale skin, grey-blue eyes, silver-white eyebrows, the youthful refined "
                  "face, jaw and nose of image 1, human-shaped ears, lean athletic trained build, about 178 cm"),
        head="He is completely bald with a smooth clean scalp: no hair at all (his hair is a separate item).",
        under="He wears only plain fitted charcoal-grey boxer briefs.",
        seeds=(77001, 77002, 77003, 77004)),
    "varon": dict(
        ref="E:/StarWars/visual-forge/refs/varon/varon-avatar.webp", who="young man", pr="his",
        identity=("adult 19-year-old male Chiss, steel-blue skin over his whole body, glowing dark red eyes, the balanced "
                  "firm youthful jaw and face of image 1, two connected dark scar strokes on his own left cheek, "
                  "human-shaped ears, lean conditioned strong build, about 183 cm"),
        head="He is completely bald with a smooth clean steel-blue scalp: no hair at all (his hair is a separate item).",
        under="He wears only plain fitted charcoal-grey boxer briefs.",
        seeds=(77001, 77002, 77003, 77004)),
    "togruta": dict(
        ref="E:/StarWars/ui/01a256a8-d39c-78a0-ba1b-a86cebe22e6e/genesis-art-review/fitting-bases/togruta-front-base.webp",
        who="woman", pr="her",
        identity=("original adult female Togruta, warm terracotta skin, restrained ivory facial markings, slim healthy "
                  "athletic dancer build, about 170 cm. Togruta anatomy in every view: two tall hollow curved montrals "
                  "rising from the top of her head and three long tapering striped head-tails (lekku), two hanging "
                  "forward over her shoulders to her chest and one down her back, striped ivory and dark petrol blue. "
                  "The montrals and lekku are part of her body, not hair"),
        head="She has no hair.",
        under="She wears only plain fitted charcoal-grey athletic underwear, a simple sports bra and boy-short briefs.",
        seeds=(77001, 77002, 77003, 77004)),
    "rhowarr": dict(
        ref="E:/StarWars/Main_POC_REFS/Rhowarr/Rhowarr the Crimson Reptilian Warrior.png", who="reptilian warrior",
        pr="his",
        identity=("original adult male reptilian warrior, very tall (about 205 cm) and massively muscular, crimson red "
                  "scaled skin, a short spiked crest on his head and down the back of his neck, reptilian snout with sharp "
                  "teeth and a cocky grin, glowing red eyes, glowing orange and black flame-like tribal markings across "
                  "his scales, three-clawed hands with dark talons and large clawed reptilian feet"),
        head="He has no hair; his crest spikes are part of his body.",
        under=("He wears only plain fitted charcoal-grey boxer briefs, no belt and no shorts. No lettering or emblems "
               "on his skin."),
        seeds=(77001, 77002, 77003, 77004)),
}


def prompt(c, face_ref):
    idimg = "images 1 and 2" if face_ref else "image 1"
    layimg = "image 3" if face_ref else "image 2"
    keep = (f"Keep {c['pr']} face from image 2 and {c['pr']} identity from image 1: " if face_ref
            else f"Keep {c['pr']} identity from image 1: ")
    return (G.STYLE + " Create a character turnaround base reference for a paper-doll clothing system on a plain flat "
            f"light-grey background, in the illustration style of image 1. It shows the same {c['who']} as {idimg} "
            f"three times side by side, standing in exactly the poses, positions, proportions and scale of the three "
            f"grey mannequins in {layimg}: left front view, middle left profile facing left, right rear view, all on "
            "the same floor line, head to bare feet visible. " + keep + c["identity"] + ". " + c["head"] + " " +
            c["under"] + " Barefoot. No other clothing, no jewellery, no weapons, no props. Do not draw the "
            "mannequins, construction lines or any text.")


def main(names):
    for ch in names:
        c = CHARS[ch]
        face = c.get("face")
        refs = [c["ref"]] + ([face] if face else []) + [LAY.format(ch)]
        p = prompt(c, bool(face))
        for s in c["seeds"]:
            G.run("bases", ch, p, refs, s, 1536, 960, extra={"character": ch, "pose": "P00_base"})


if __name__ == "__main__":
    main(sys.argv[1:] or list(CHARS))
