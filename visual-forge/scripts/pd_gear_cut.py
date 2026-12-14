"""Starter-outfit gear cut, step 1: per-item isolation fits (owner GO 2026-12-13 night: "go ahead and cut the gear").

For every item of each approved starter outfit concept, Qwen-Image 2.1 Turbo edits the character's BARE selected base
turnaround (image 1) so it wears ONLY that item, copied from the approved concept (image 2). The isolation fit gives the
item's complete shape including parts hidden under other items in the concept; the approved concept pixels are kept for
everything that is visible in the concept (step 2, pd_gear_extract.py). Bases and concepts are never modified.
Outputs: paperdoll/gear_iso/pd_gear_iso_{ch}_{item}_s86001_00.png (+ json sidecar)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa

R = Path("E:/StarWars/visual-forge/paperdoll")
SEL = {"aero": 77003, "varon": 77002, "rassira": 77002, "togruta": 77001, "rhowarr": 77001}
CONCEPT = {"aero": 84001, "varon": 84001, "rassira": 84001, "togruta": 84001, "rhowarr": 84002}
SEED = 86001

# item: (description used in the prompt, z order, binding kind)
ITEMS = {
    "aero": {
        "trousers": ("the separate tailored dark-grey trousers", 20, "cloth"),
        "boots": ("the tall dark leather boots", 30, "cloth"),
        "tunic": ("the layered fitted charcoal wrap tunic with the crossed collar and long sleeves, over its dark undertunic", 40, "cloth"),
        "belt": ("the dark utility belt with its small pouches (without the lightsaber)", 50, "rigid"),
        "hair": ("the silver-white swept hairstyle", 90, "rigid"),
    },
    "varon": {
        "bodysuit": ("the fitted dark navy Republic combat weave bodysuit with thin blue piping and its knee pads, covering torso, arms and legs", 20, "cloth"),
        "boots": ("the dark armoured boots", 30, "cloth"),
        "chestplate": ("the modular gunmetal chest and shoulder armour plates", 60, "rigid"),
        "belt": ("the utility belt with independent pouches", 50, "rigid"),
        "hair": ("the short blue-black swept hairstyle", 90, "rigid"),
    },
    "rassira": {
        "bodysuit": ("the fitted hunter-green top and dark fitted trousers bodysuit", 20, "cloth"),
        "boots": ("the tall heeled dark leather boots", 30, "cloth"),
        "bracers": ("the dark leather forearm bracers on both arms", 40, "rigid"),
        "harness": ("the fine dark leather harness and belt with small ritual metal ornaments", 50, "rigid"),
        "cape": ("the hunter-green asymmetric half-cape with deep burgundy lining hanging from one shoulder", 70, "cloth"),
        "hair": ("the long straight dark hair", 90, "cloth"),
    },
    "togruta": {
        "leggings": ("the fitted dark leggings", 15, "cloth"),
        "boots": ("the soft dancer's ankle boots", 25, "cloth"),
        "bodice": ("the fitted deep teal silk bodice with fine gold filigree", 30, "cloth"),
        "sleeves": ("the long sheer ivory sleeves gathered at the wrists with gold cuffs", 35, "cloth"),
        "skirt": ("the flowing layered asymmetric skirt of sheer teal and ivory panels", 40, "cloth"),
        "hipchain": ("the jewelled hip chain", 50, "rigid"),
    },
    "rhowarr": {
        "undersuit": ("the black armoured undersuit worn beneath the plates", 15, "cloth"),
        "legarmour": ("the segmented crimson and black thigh and shin armour plates", 30, "rigid"),
        "feet": ("the claw-compatible armoured feet that leave his toe claws exposed", 32, "rigid"),
        "chest": ("the sculpted crimson and black chest and back armour with glowing molten-orange seams", 40, "rigid"),
        "belt": ("the armoured belt", 50, "rigid"),
        "gauntlets": ("the large modular power gauntlets on both forearms and hands", 60, "rigid"),
        "pauldrons": ("the layered massive shoulder pauldrons", 70, "rigid"),
    },
}

ISO = ("Edit image 1, which shows the same character in three panels (front, left profile, back): put ONLY {d} on the "
       "character in all three panels, copied exactly from image 2 (same design, colours, materials, fit, length and "
       "proportions as in image 2). Do not add anything else from image 2: no other clothing, armour, belts, hair or "
       "accessories. Wherever this item does not cover the body, keep the body and the plain grey underwear of image 1 "
       "exactly as they are. Keep exactly: face and identity, skin colour, markings, body proportions, standing pose, "
       "panel layout, framing and the plain light background. No weapons, no text.")


def run(ch, items=None):
    base = R / "bases" / f"pd_bases_{ch}_s{SEL[ch]}_00.png"
    concept = R / "outfits" / f"pd_outfits_{ch}_s{CONCEPT[ch]}_00.png"
    for it, (d, z, kind) in ITEMS[ch].items():
        if items and it not in items: continue
        p = G.run("gear_iso", f"{ch}_{it}", ISO.format(d=d), [base, concept], SEED, resolution=0,
                  extra={"character": ch, "item": it, "z": z, "binding": kind, "base": str(base), "concept": str(concept)})
        print(ch, it, p, flush=True)


if __name__ == "__main__":
    for ch in (sys.argv[1:] or ITEMS): run(ch)
