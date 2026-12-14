"""Starter outfit concepts (owner GO 2026-12-13): one complete dressed concept per character on the selected P00 base.

Qwen-Image 2.1 Turbo edit of the selected turnaround (native 1536x960, resolution=0) with the character's own approved
outfit reference as image 2 (Togruta: text brief only). Concepts only: no equipment extraction until owner approval.
Outputs: paperdoll/outfits/pd_outfits_{ch}_s{seed}_00.png (+ json sidecar). Bases and references are never modified.
"""
import sys, glob
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa

VF = Path("E:/StarWars/visual-forge"); R = VF / "paperdoll"; REFD = R / "outfits" / "refs"; REFD.mkdir(parents=True, exist_ok=True)
SEL = {"aero": 77003, "varon": 77002, "rassira": 77002, "togruta": 77001, "rhowarr": 77001}


def varon_ref():
    """composite Varon's approved VIS-08 layers (anatomy + combat weave + torso plates + hair) into one front|profile ref"""
    out = REFD / "varon_vis08_composite.png"
    if out.exists(): return out
    c = Image.new("RGBA", (960, 900), (0, 0, 0, 255))
    for i, v in enumerate(("front", "profile")):
        acc = Image.new("RGBA", (480, 900), (0, 0, 0, 0))
        for layer in ("anatomy", "combat-weave", "torso-plates", "hair"):
            p = VF / "refs" / "varon" / "vis08" / f"{v}-{layer}.webp"
            if p.exists():
                im = Image.open(p).convert("RGBA")
                if im.getextrema()[3][1] == 255 and im.getextrema()[3][0] == 255:   # opaque black-bg layer -> key black
                    import numpy as np
                    a = np.asarray(im).copy(); m = a[..., :3].max(-1) < 12; a[..., 3][m] = 0; im = Image.fromarray(a)
                acc = Image.alpha_composite(acc, im)
        c.paste(acc, (i * 480, 0), acc)
    c.convert("RGB").save(out); return out


KEEP = (" Keep exactly: this person's face and identity, body proportions and height, skin colour, permanent markings, the "
        "standing pose, the three-view layout (front, left profile, back) and the plain light background. Consistent "
        "outfit design across all three views. Semi-real anime-influenced Star Wars High Republic concept art, refined "
        "rendering, anatomically responsive cloth shading and real material volume. No weapons in hand, no text.")
OUTFITS = {
    "aero": dict(ref=lambda: VF / "refs/aero/starter/starter-turnaround.webp", prompt=(
        "Edit image 1: dress the young man in his own established charcoal and dark-grey Jedi field outfit from image 2: "
        "a layered fitted charcoal wrap tunic with a crossed collar over a dark undertunic, separate tailored dark-grey "
        "trousers, tall dark leather boots, a dark utility belt with small pouches and a lightsaber hilt clipped at his "
        "left hip, and his approved silver-white swept hairstyle from image 2. Refined masculine tailoring, lean athletic "
        "volume, sophisticated science-fantasy duelist look. Not beige.")),
    "varon": dict(ref=varon_ref, prompt=(
        "Edit image 1: dress the blue-skinned Chiss man in his approved Republic gear from image 2: the fitted dark navy "
        "Republic combat weave bodysuit with thin blue piping as underarmour, modular gunmetal chest and shoulder plates as "
        "overarmour with clear separation from the weave, a utility belt with independent pouches, dark armoured boots, and "
        "his approved short blue-black swept hairstyle from image 2. Broad athletic military physique, functional "
        "sophisticated Republic military construction, rich Chiss blue complexion.")),
    "rassira": dict(ref=lambda: VF / "vf04a/r2-qwen/design/vfr2_design_D1_huntress_b2_s74003_00.png", prompt=(
        "Edit image 1: dress the woman as the Occult Huntress from image 2: a fitted hunter-green and obsidian bodysuit "
        "with refined feminine tailoring, a deep burgundy-lined hunter-green asymmetric half-cape from one shoulder, fine "
        "dark leather harness, belt and bracers with selective small ritual metal ornaments, fitted dark trousers and tall "
        "heeled leather boots, professional bounty-hunter functionality. Give her long straight dark hair and the solid "
        "black opaque sensory band over her eye region with one small acid-green light at her left temple. Petite adult "
        "curvaceous athletic physique, dangerous sophistication. Not barbarian, not tribal, not beige.")),
    "togruta": dict(ref=None, prompt=(
        "Edit image 1: dress the Togruta woman in a sophisticated science-fantasy performer's outfit: an elegant fitted "
        "bodice of deep teal silk with fine gold filigree, a flowing layered asymmetric skirt of sheer teal and ivory panels "
        "split for movement over fitted dark leggings, long sheer sleeves gathered at the wrists with gold cuffs, a jewelled "
        "hip chain, and soft dancer's ankle boots. Expressive graceful construction, elegant materials. Her montrals and "
        "striped lekku are her own anatomy: keep them unchanged, uncovered, and in front of the clothing; no hair, no "
        "headwear. Keep her facial markings.")),
    "rhowarr": dict(ref=lambda: Path(glob.glob(str(Path("E:/StarWars/Main_POC_REFS/Rhowarr") / "*Dragonforge Armor.png"))[0]), prompt=(
        "Edit image 1: armour the huge crimson reptilian warrior in his own Dragonforge armour from image 2: crimson and "
        "black segmented armour plates with glowing molten-orange technological seams, a sculpted chest plate, layered "
        "massive pauldrons, large modular power gauntlets on both forearms and hands, armoured belt, segmented thigh and "
        "shin plates, and claw-compatible armoured feet that leave his toe claws exposed. Powerful species-specific "
        "silhouette, large-body construction. Keep his head, crest and face unchanged and uncovered.")),
}


def run(ch, seeds=(84001, 84002)):
    o = OUTFITS[ch]
    base = R / "bases" / f"pd_bases_{ch}_s{SEL[ch]}_00.png"
    refs = [base] + ([o["ref"]()] if o["ref"] else [])
    out = []
    for s in seeds:
        out.append(G.run("outfits", ch, o["prompt"] + KEEP, refs, s, resolution=0,
                         extra={"character": ch, "base": str(base), "refs": [str(r) for r in refs], "kind": "starter outfit concept"}))
    return out


if __name__ == "__main__":
    for ch in (sys.argv[1:] or OUTFITS):
        print(ch, run(ch), flush=True)
