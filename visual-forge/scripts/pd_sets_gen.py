"""Round 2 gear (v2: magenta key mannequin, see KEY below): 10 original full gear sets made the mannequin way (owner, 2026-12-13: "10 full gear sets made the
mannequin way ... Add species variants where shape needs it: montral helmet, crest-slot helmet, claw/open-finger
gloves for Rhowarr").

  * Each piece is drawn ALONE on the neutral grey mannequin (paperdoll/indep/pd_indep_mannequin_s87000_00.png, Aero's
    pose and outline, no identity), front / left profile / back, then cut by code (pd_sets_fit.py).
  * Species variants: two more neutral grey mannequins, made the same way from the approved Togruta and Rhowarr bases
    (shape only: montrals / lekku, crest, claws stay as grey forms; no colour, markings or face). Each set's head piece
    gets a montral-cut version (Togruta mannequin) and a crest-slot version (Rhowarr mannequin); each set's gloves get
    an open-finger claw version (Rhowarr mannequin).
Outputs: paperdoll/sets/ (pd_sets_*.png + json sidecars). Bases are never modified. Original designs only."""
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa

R = Path("E:/StarWars/visual-forge/paperdoll")
MAN = {"human": R / "indep" / "pd_indep_mannequin_s87000_00.png"}
SPECIES_BASE = {"togruta": R / "bases" / "pd_bases_togruta_s77001_00.png", "rhowarr": R / "bases" / "pd_bases_rhowarr_s77001_00.png"}
MSEED = 88000
SEED0 = 88100          # set n uses seed SEED0 + n

# piece kinds -> (class, bone)   (class names as in pd_fit)
KIND = {"head": ("rigid", "head"), "torso": ("torso_cloth", None), "armor": ("rigid", "spine"),
        "gloves": ("handwear", None), "trousers": ("legwear", None), "boots": ("legwear", None)}

SETS = {
    "s01_dune_scout": {
        "title": "Dune scout",
        "head": "a loose sand-coloured cloth hood-cowl that covers the top, back and sides of the head and drapes onto the shoulders, face left open",
        "torso": "a long-sleeved, hip-length wrap tunic of layered tan and off-white desert cloth, tied with a thin sash",
        "gloves": "a pair of brown cloth hand wraps bound over the hands and wrists",
        "trousers": "loose khaki desert trousers gathered at the ankles",
        "boots": "a pair of soft sand-brown suede desert boots reaching mid-calf"},
    "s02_skyhopper_pilot": {
        "title": "Skyhopper pilot",
        "head": "a rounded slate-grey pilot helmet with a raised dark tinted visor and side ear pods; the face stays uncovered",
        "torso": "a teal-grey padded pilot jacket, waist length, long sleeves, with a dark chest harness strap and shoulder tabs",
        "gloves": "a pair of short dark-grey flight gloves",
        "trousers": "slim charcoal cargo trousers with thigh pockets",
        "boots": "a pair of black ankle-high flight boots with buckles"},
    "s03_ironclad_merc": {
        "title": "Ironclad mercenary",
        "head": "an open-face rust-red half helmet with cheek guards; the face stays uncovered",
        "torso": "a fitted dark-brown long-sleeved padded undershirt",
        "armor": "a scuffed rust-red armoured breastplate with a matching back plate, no shoulder pieces, strapped at the sides",
        "gloves": "a pair of dark armoured gauntlets with metal knuckle plates, reaching the mid-forearm",
        "trousers": "dark brown heavy trousers with rust-red knee pads",
        "boots": "a pair of heavy black armoured boots reaching just below the knee"},
    "s04_spacer_smuggler": {
        "title": "Spacer smuggler",
        "head": "a soft brown spacer cap with a short brim and a pair of brass goggles resting on the cap",
        "torso": "a cream long-sleeved shirt with a dark brown leather vest over it, hip length",
        "gloves": "a pair of black fingerless leather gloves",
        "trousers": "dark navy trousers with a thin red stripe down the outer seam",
        "boots": "a pair of tall black leather boots reaching just below the knee"},
    "s05_dock_mechanic": {
        "title": "Dock mechanic",
        "head": "a pair of heavy welding goggles on a thick dark strap worn around the head over a grey cloth skullcap",
        "torso": "an oil-stained grey work jacket with rolled-up sleeves to the elbow and many small pockets, hip length",
        "gloves": "a pair of thick orange work gloves with long cuffs",
        "trousers": "olive-grey utility trousers with tool pockets and patched knees",
        "boots": "a pair of brown steel-toe work boots, ankle high, laced"},
    "s06_ice_ranger": {
        "title": "Ice ranger",
        "head": "a white fur-lined parka hood that covers the head, ears and neck, face left open",
        "torso": "a thick padded white-and-pale-grey parka, hip length, long sleeves with fur cuffs",
        "gloves": "a pair of thick padded grey insulated gloves",
        "trousers": "padded pale-grey insulated trousers",
        "boots": "a pair of bulky fur-trimmed white snow boots reaching mid-calf"},
    "s07_court_envoy": {
        "title": "Court envoy",
        "head": "a small round burgundy brimless cap with gold embroidery, sitting on top of the head",
        "torso": "a high-collared burgundy long coat with gold trim and long sleeves, the coat hem reaching just above the knees",
        "gloves": "a pair of fine white short gloves",
        "trousers": "slim charcoal-black trousers",
        "boots": "a pair of polished black knee-high riding boots"},
    "s08_garrison_trooper": {
        "title": "Garrison trooper",
        "head": "a fully closed rounded slate-blue armoured helmet with one narrow dark horizontal visor slit across the eyes",
        "torso": "a fitted black long-sleeved padded bodyglove top",
        "armor": "a slate-blue armoured chest and back plate with a segmented abdomen guard and small shoulder caps",
        "gloves": "a pair of black gauntlets with slate-blue armour plates on the backs of the hands and forearms",
        "trousers": "black padded trousers with slate-blue thigh and shin armour plates",
        "boots": "a pair of black armoured boots reaching mid-calf"},
    "s09_jungle_tracker": {
        "title": "Jungle tracker",
        "head": "a wide-brimmed olive bush hat with a chin cord",
        "torso": "a mottled green camouflage long-sleeved field shirt with chest pockets, hip length, sleeves rolled to the forearm",
        "gloves": "a pair of tan leather work gloves",
        "trousers": "mottled green camouflage field trousers with side pockets",
        "boots": "a pair of dark brown laced jungle boots reaching mid-calf"},
    "s10_heavy_gunner": {
        "title": "Heavy gunner",
        "head": "an olive padded combat helmet with large ear protectors and a chin strap; the face stays uncovered",
        "torso": "a fitted grey-green long-sleeved padded combat shirt",
        "armor": "a bulky olive-drab armoured chest rig with a back plate, large rounded shoulder pauldrons and webbing pouches on the front",
        "gloves": "a pair of black heavy padded combat gloves",
        "trousers": "grey-green combat trousers with olive knee armour",
        "boots": "a pair of heavy black combat boots reaching mid-calf"},
}

ON = ("Edit image 1, which shows a featureless magenta mannequin in three panels (front, left profile, back). Put ONLY {d} "
      "on the mannequin in all three panels, the same design seen from each side, complete and well fitted. Nothing "
      "else: no other clothing, no belt, no hair, no accessories, no weapons, no text. The garment keeps its own true "
      "colours (no magenta tint or reflections on it). Keep the magenta mannequin, its pose, "
      "panel layout, framing and the plain light background exactly as in image 1.")

SPECIES_MANNEQUIN = {
    "togruta": ("Edit image 1, which shows one figure in three panels (front, left profile, back). Turn the figure into a "
                "featureless artist's mannequin made of smooth matte light-grey material: keep exactly the same pose, body "
                "outline, proportions, size and position in every panel, including the two tall head horns (montrals) and the "
                "head-tails hanging over the shoulders, now in the same plain grey. Remove all identity: no face features "
                "(smooth face with only a faint nose and brow shape), no stripes, no skin colour, no markings, no nipples, no "
                "underwear (the whole figure is one uniform grey). Keep the panel layout, framing and plain light background exactly."),
    "rhowarr": ("Edit image 1, which shows one figure in three panels (front, left profile, back). Turn the figure into a "
                "featureless artist's mannequin made of smooth matte light-grey material: keep exactly the same pose, body "
                "outline, proportions, size and position in every panel, including the spiky head crest, the clawed hands and "
                "clawed feet, now in the same plain grey. Remove all identity: no eyes, no face colour, no scales colour, no "
                "markings, no lettering, no underwear (the whole figure is one uniform grey). Keep the panel layout, framing "
                "and plain light background exactly."),
}

VARIANT = {
    "montral": ("head", "togruta", "a version of {d}, re-cut for a species with two tall head horns (montrals) and head-tails: the "
                "horns and head-tails pass freely through shaped openings and are not covered or squashed"),
    "crest": ("head", "rhowarr", "a version of {d}, re-made with a slot along the top and back so the spiky head crest passes "
              "through freely and is not covered or squashed; sized for this large head"),
    "claw": ("gloves", "rhowarr", "a version of {d}, re-made as open-finger gloves for clawed hands: the fingertips are open so "
             "every claw comes out freely; sized for these large hands"),
}


def species_mannequins():
    for sp, base in SPECIES_BASE.items():
        MAN[sp] = Path(G.run("sets", f"mannequin_{sp}", SPECIES_MANNEQUIN[sp], [base], MSEED, resolution=0,
                             extra={"role": f"neutral {sp} mannequin", "from_base": str(base)}))
    return MAN


for _s in SETS.values(): _s.setdefault("sex", "m")
from pd_sets_more import MORE
SETS.update(MORE)
FEMALE_BASE = R / "bases" / "pd_bases_rassira_s77002_00.png"
KEY = R / "sets" / "key"     # v2 (2026-12-14): grey mannequins recoloured by code to a magenta key colour (pd_sets_key
                             # step) so garments the colour of the grey mannequin (cream, white, pale grey) still cut cleanly
STAGE = "setsk"
# style pass 2 (owner, 2026-12-13: the generic batch "reads as generic sci-fi"): the Star Wars-idiom sets replace it
import pd_sets_sw as SW
if os.environ.get("SETS_V", "sw") == "gowns":   # round 3: Rassira's high-fantasy gowns (female-only)
    SETS = dict(SW.GOWNS); STAGE = SW.GOWN_STAGE; SEED0 = SW.GOWN_SEED0; KIND.update(SW.KIND_EXTRA)
    ON = ON.replace("no other clothing, no belt, no hair, no accessories,",
                    "no other clothing, no hair, no belts, straps or accessories unless they are part of that description,")
    ON = ON.replace("The garment keeps", "Make it a luxurious high-fantasy gown in a dark, elegant femme-fatale style "
                    "(rich silk, velvet, satin, lace and fine metal filigree; deep jewel tones and black), tasteful, "
                    "beautifully tailored. The garment keeps")
elif os.environ.get("SETS_V", "sw") == "sw":
    SETS = dict(SW.SETS); STAGE = SW.STAGE; SEED0 = SW.SEED0; KIND.update(SW.KIND_EXTRA)
    ON = ON.replace("no other clothing, no belt, no hair, no accessories,",
                    "no other clothing, no hair, no belts, straps or accessories unless they are part of that description,")
    ON = ON.replace("The garment keeps", "Make it worn, lived-in, practical frontier costume (heavy cloth, leather, "
                    "weathered metal; dark and earthy colours), not glossy sci-fi. The garment keeps")


def make_key(kind, src):
    """grey mannequin -> magenta key colour, keeping its shading (code only; same pixels, same geometry)"""
    import numpy as np, cv2
    from PIL import Image
    import pd_gear_extract as X
    im0 = Image.open(src).convert("RGB"); W, H = im0.size
    a = X.load(src).astype(np.float32); mm = X.mattes(a.astype(np.int16))
    mm = cv2.erode(mm.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    col = np.clip((a.mean(2) / 230.0)[..., None] * np.array([225, 20, 205], np.float32), 0, 255)
    KEY.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.where(mm[..., None], col, a).astype(np.uint8)).resize((W, H), Image.LANCZOS).save(KEY / f"mannequin_key_{kind}.png")

if __name__ == "__main__":
    only = os.environ.get("SETS_ONLY")
    species_mannequins()
    import pd_indep_gen as IG
    MAN["human_f"] = Path(G.run("sets", "mannequin_female", IG.MANNEQUIN, [FEMALE_BASE], MSEED, resolution=0,
                                extra={"role": "neutral female mannequin", "from_base": str(FEMALE_BASE)}))
    if not (KEY / "mannequin_key_human_f.png").exists(): make_key("human_f", MAN["human_f"])
    for k in ("human", "togruta", "rhowarr", "human_f"): MAN[k] = KEY / f"mannequin_key_{k}.png"
    print(MAN, flush=True)
    for n, (sid, S) in enumerate(SETS.items(), 1):
        if only and sid not in only.split(","): continue
        seed = SEED0 + n
        for k in KIND:
            if k not in S: continue
            mk = "human_f" if S["sex"] == "f" else "human"
            p = G.run(STAGE, f"{sid}_{k}", ON.format(d=S[k]), [MAN[mk]], seed, resolution=0,
                      extra={"set": sid, "piece": k, "description": S[k], "mannequin": mk})
            print(sid, k, p, flush=True)
        for vk, (piece, sp, tmpl) in VARIANT.items():
            if piece not in S or sp in os.environ.get("GEN_SKIP_SP", "").split(","): continue
            d = tmpl.format(d=S[piece])
            p = G.run(STAGE, f"{sid}_{piece}_{vk}", ON.format(d=d), [MAN[sp]], seed, resolution=0,
                      extra={"set": sid, "piece": piece, "variant": vk, "description": d, "mannequin": sp})
            print(sid, piece, vk, p, flush=True)
