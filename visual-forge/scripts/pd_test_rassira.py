import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G
ID = "E:/StarWars/visual-forge/vf04a/r2-qwen/design/vfr2_design_D1_huntress_s74003_00.png"
LAY = "E:/StarWars/visual-forge/paperdoll/layouts/P00_layout_rassira_mannequin.png"
OLD = "E:/StarWars/visual-forge/vf04a/r2-qwen/paperdoll/vfr2_paperdoll_eyeless2_s75001_00.png"
BASE = ("Create a character turnaround base reference for a paper-doll clothing system on a plain flat light-grey "
        "background, in the illustration style of {idimg}. It shows the same woman as {idimg} three times side by "
        "side, standing in exactly the poses, positions, proportions and scale of the three grey mannequins in "
        "{layimg}: left front view, middle left profile facing left, right rear view, all on the same floor line, "
        "head to bare feet visible. Keep her identity from {idimg}: adult Miraluka woman, warm bronze skin, angular "
        "face, full dark lips, bold black claw-stripe witch markings on her cheekbones, jaw, neck, shoulders, arms and "
        "thighs, petite curvaceous athletic build. She is completely bald with a smooth shaved scalp: no hair at all. "
        "She has no eyes: the eye area is smooth unbroken bronze skin with no eyes, eyelids, eyelashes or sockets "
        "showing, and no band, mask or blindfold. She wears only plain fitted charcoal-grey athletic underwear, a "
        "simple sports bra and boy-short briefs, and is barefoot. No cape, no boots, no jewellery, no props. Do not "
        "draw the mannequins, construction lines or any text.")
if "a" in sys.argv[1:]:
    for s in (76001, 76002):
        G.run("test", "A_idfirst", BASE.format(idimg="image 1", layimg="image 2"), [ID, LAY], s, 1536, 960)
if "b" in sys.argv[1:]:
    for s in (76001, 76002):
        G.run("test", "B_layfirst", BASE.format(idimg="image 2", layimg="image 1"), [LAY, ID], s)
if "c" in sys.argv[1:]:
    EDIT = ("Edit this image. In all three views remove her eyes completely: where the eyes are, paint smooth unbroken "
            "bronze skin with no eyes, eyelids, eyelashes or eye sockets, blended with her existing skin and black "
            "markings. Change nothing else: keep the same pose, body, bald head, face shape, lips, markings, "
            "underwear, background and framing.")
    for s in (76001, 76002):
        G.run("test", "C_eyefix_edit", EDIT, [OLD], s)
FACE = "E:/StarWars/visual-forge/paperdoll/layouts/ref_rassira_s74003_face.png"
EYES = ("Miraluka face: she has a full, natural face with eyebrows, a defined brow ridge, a normal nose, high "
        "cheekbones and full dark lips, but no eyes: below each eyebrow the eye area is smooth, softly shadowed, "
        "closed bronze skin, like sealed lids without lashes, with no eyeballs, irises or eyelashes. Not a blank "
        "mannequin face.")
BASE2 = (G.STYLE + " " + BASE.split(' She has no eyes')[0] + " " + EYES +
         " She wears only plain fitted charcoal-grey athletic underwear, a simple sports bra and boy-short briefs, and "
         "is barefoot. No band, mask, cape, boots, jewellery or props. Do not draw the mannequins, construction lines "
         "or any text.")
if "a2" in sys.argv[1:]:
    p = BASE2.format(idimg="image 1", layimg="image 3").replace("as image 1 three", "as images 1 and 2 three")
    p = p.replace("Keep her identity from image 1", "Keep her face from image 2 and her identity from image 1")
    for s in (76011, 76012, 76013):
        G.run("test", "A2_style_face", p, [ID, FACE, LAY], s, 1536, 960)
if "c2" in sys.argv[1:]:
    EDIT2 = ("Edit this image only around the eyes. In every view, replace her eyes with the Miraluka trait: " + EYES +
             " Keep her eyebrows, nose, cheekbones, lips, black markings, bald head, body, pose, underwear, background "
             "and framing exactly as they are.")
    for s in (76011, 76012):
        G.run("test", "C2_eyefix_edit", EDIT2, [OLD], s)
