"""Proof: each character in each action pose (P01-P12), 3/4 sprite view facing screen-left.
refs = [provisional P00 base turnaround (identity, bald, underwear), body-type pose mannequin (pd_poses)].
Provisional bases are Claude's picks for the test only; the owner picks the real ones."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa: E402
import pd_poses as P  # noqa: E402

BASES = Path("E:/StarWars/visual-forge/paperdoll/bases")
PICK = {"rassira": 77002, "aero": 77002, "varon": 77001, "togruta": 77001, "rhowarr": 77001}
DESC = {
    "rassira": ("the bald Miraluka woman with warm bronze skin and black claw-stripe markings; she has no eyes: smooth "
                "sealed skin below her eyebrows"),
    "aero": "the bald pale Echani young man with grey-blue eyes and silver-white eyebrows",
    "varon": "the bald steel-blue Chiss young man with red eyes and the scar strokes on his left cheek",
    "togruta": ("the Togruta woman with terracotta skin, ivory facial markings, two tall montrals and three striped "
                "lekku (part of her body)"),
    "rhowarr": "the huge crimson-scaled reptilian warrior with the spiked crest, glowing markings and clawed hands and feet",
}
UNDER = {"rassira": "charcoal sports bra and boy-short briefs", "togruta": "charcoal sports bra and boy-short briefs",
         "aero": "charcoal boxer briefs", "varon": "charcoal boxer briefs", "rhowarr": "charcoal boxer briefs"}


def prompt(ch, pose_label):
    """Edit mode: image 1 = pose mannequin (its structure is kept), image 2 = identity base."""
    return (G.STYLE + f" Edit image 1: replace the grey wooden mannequin with {DESC[ch]} from image 2, keeping exactly "
            f"the mannequin's pose ({pose_label}), every limb angle, body position, size and camera angle. Same face, "
            f"skin, markings, body proportions and illustration style as image 2. Bald, wearing only the plain "
            f"{UNDER[ch]}, barefoot, empty hands, no props. Plain flat light-grey background; remove the floor line, "
            "joint dots and construction lines. No text.")


def main(chars, poses):
    for ch in chars:
        bt = P.CHARACTERS[ch][0]
        base = BASES / f"pd_bases_{ch}_s{PICK[ch]}_00.png"
        for pid in poses:
            man = f"E:/StarWars/visual-forge/paperdoll/poses/{bt}/q34/{pid}_{bt}_q34_mannequin.png"
            lab = P.POSES[pid]["label"] + ("; hands closed in a grip as if holding a weapon, but no weapon is drawn" if "weapon" in P.POSES[pid] else "")
            G.run("actions_v3", f"{ch}_{pid}", prompt(ch, lab), [man, base], 78001,
                  extra={"character": ch, "pose": pid, "provisional_base": str(base), "mode": "edit, mannequin first", "pose_library": "v0.2"})


if __name__ == "__main__":
    chars = [a for a in sys.argv[1:] if a in PICK] or list(PICK)
    poses = [a for a in sys.argv[1:] if a.startswith("P")] or [p for p in P.POSES if p != "P00_base"]
    main(chars, poses)
