"""Rassira binding rule (no visible eyes): localized eye-region edit of each generated action frame."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa: E402
EYES = ("Miraluka face: she keeps her eyebrows, brow ridge, nose, cheekbones and full dark lips, but she has no eyes: "
        "below each eyebrow the eye area is smooth, softly shadowed, closed bronze skin, like sealed lids without lashes, "
        "with no eyeballs, irises, pupils, eyeliner or eyelashes.")
PR = ("Edit this image only around her eyes: " + EYES + " Keep everything else exactly as it is: her black face "
      "markings, bald head, expression, body, pose, hands, underwear, background, framing and art style. No text.")
src_dir = Path("E:/StarWars/visual-forge/paperdoll/" + (sys.argv[1] if len(sys.argv) > 1 else "actions_v3"))
for f in sorted(src_dir.glob("pd_*_rassira_*_00.png")):
    name = f.stem.replace("pd_", "").replace("_s78001_00", "")
    G.run("eyefix", name, PR, [f], 79101, extra={"source_frame": str(f), "rule": "Rassira no visible eyes"})
