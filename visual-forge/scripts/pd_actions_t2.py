import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G, pd_poses as P, pd_actions as A  # noqa
ch = "rassira"; bt = "BT-F"
base = A.BASES / f"pd_bases_{ch}_s{A.PICK[ch]}_00.png"
for pid in ("P03_run", "P05_rifle", "P07_saber_overhead", "P10_kneel_cover", "P12_channel"):
    man = f"E:/StarWars/visual-forge/paperdoll/poses/{bt}/q34/{pid}_{bt}_q34_mannequin.png"
    op = f"E:/StarWars/visual-forge/paperdoll/poses/{bt}/q34/{pid}_{bt}_q34_openpose.png"
    lab = P.POSES[pid]["label"]
    pm = (G.STYLE + f" Edit image 1: replace the grey wooden mannequin with {A.DESC[ch]} from image 2, keeping exactly "
          f"the mannequin's pose ({lab}), every limb angle, body position, size and camera angle. Same face, skin, "
          f"markings, body proportions and illustration style as image 2. Bald, wearing only the plain {A.UNDER[ch]}, "
          "barefoot, empty hands, no props. Plain flat light-grey background; remove the floor line, joint dots and "
          "construction lines. No text.")
    G.run("actions_t2", f"{ch}_{pid}_manfirst", pm, [man, base], 78001, extra={"pose": pid})
    po = (G.STYLE + f" Draw {A.DESC[ch]} from image 2 in exactly the body pose shown by the OpenPose skeleton in "
          f"image 1 ({lab}), same position and size as the skeleton, three-quarter view turned toward the left. Same "
          f"face, skin, markings, proportions and illustration style as image 2. Bald, only the plain {A.UNDER[ch]}, "
          "barefoot, empty hands, no props. Plain flat light-grey background, no skeleton lines, no text.")
    G.run("actions_t2", f"{ch}_{pid}_openpose", po, [op, base], 78001, extra={"pose": pid})
