"""Candidate identity-defect corrections on the selected bases (new files; originals untouched)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa: E402
B = Path("E:/StarWars/visual-forge/paperdoll/bases")
jobs = [
    ("rhowarr_s77001_rearclean", B / "pd_bases_rhowarr_s77001_00.png",
     "Edit this image only in the RIGHT-hand figure (the rear view): remove all black and glowing tattoo markings from "
     "his back, shoulders, arms and legs as seen from behind, leaving plain crimson scaled skin with natural scale "
     "shading. Keep the spines along his head, neck and back. Do not change the left (front) and middle (profile) "
     "figures at all. Keep pose, body, underwear, background and framing identical. No text."),
    ("rassira_s77002_eyeregion", B / "pd_bases_rassira_s77002_00.png",
     "Edit this image only around her eyes, in the front and profile views. Miraluka anatomy: she was born without eyes. "
     "Below each eyebrow and brow ridge the skin continues smoothly over shallow, softly shadowed hollows down to the "
     "cheekbones, with NO eyelid crease, no lid line, no lashes and no slit, so it does not read as closed human "
     "eyelids. Keep eyebrows, nose, cheekbones, lips, black markings, bald head, body, pose, underwear, background and "
     "framing exactly as they are. No text."),
]
for name, src, pr in jobs:
    for seed in (80001, 80002):
        G.run("identity_fix", name, pr, [src], seed, extra={"source": str(src), "purpose": "candidate identity correction"})
