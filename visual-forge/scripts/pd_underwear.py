"""Women's base underwear variants (owner 2026-12-13: 'closer to 3A and 2R' on the supplied 4x4 lingerie grid,
read as row 3 col a and row 2 col g). Localized edit of the P00 base turnarounds: only the underwear changes."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa: E402
B = Path("E:/StarWars/visual-forge/paperdoll/bases")
UW = {
    "uw3a": ("a plain matte charcoal-black asymmetric one-piece bodysuit: high neck, a single wide strap over her right "
             "shoulder with the left shoulder and arm bare, a criss-cross lace-up strap panel running diagonally down "
             "the front of the torso, high-cut at the hips, full opaque coverage at the back"),
    "uw2g": ("a matching plain matte charcoal-black strappy two-piece: a bralette top with thin shoulder straps and a "
             "thin cross-strap band under the bust, high-cut briefs with thin double straps at each hip, and one thin "
             "strap band around her left thigh; opaque"),
}
TARGETS = [("rassira", 77001), ("rassira", 77002), ("togruta", 77001)]
for ch, s in TARGETS:
    src = B / f"pd_bases_{ch}_s{s}_00.png"
    for k, desc in UW.items():
        pr = ("Edit this image: in all three views (front, left profile, rear) replace only her underwear with " + desc +
              ". Keep everything else exactly the same: face, head, skin colour, markings, body shape, pose, scale, "
              "framing and background. Barefoot, no other clothing, jewellery or accessories. No text.")
        G.run("underwear", f"{ch}_s{s}_{k}", pr, [src], 79001, extra={"character": ch, "source_base": str(src),
              "variant": k, "owner_ref": "lingerie grid 3A / 2R(г)"})
