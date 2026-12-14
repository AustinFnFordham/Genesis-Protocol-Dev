"""Genesis asset library (round 3, owner direction 2026-12-14): stand-alone weapons / kit items + icons + tag manifest.

Original designs only, in the approved worn Star Wars idiom (refs used as vocabulary only, never as conditioning).
Each item is rendered alone on a flat pale background (Qwen-Image 2.1 Turbo text-to-image on :8189), cut to transparency
by border flood fill, then exported as: full cutout PNG + WebP, 256 px square icon WebP, plus manifest tags
(sex / species / category). No gameplay statistics are assigned -- tags are cosmetic routing only.

Env: ASSET_STEP=gen,cut,sheet  ASSET_ONLY=id,id  ASSET_CAT=weapons
"""
import hashlib, json, os, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).parent))

ROOT = Path("E:/StarWars/visual-forge/paperdoll/assets")
STAGE = "assets"
SEED0 = 89700

STYLE = ("Semi-realistic anime-influenced Star Wars prop concept art, painterly game item render with clean tapered "
         "lineart and soft cel shading. Worn, lived-in, used-universe hardware: scuffed gunmetal, chipped paint, "
         "greebled machined parts, wrapped grips, leather and cloth details, muted earthy palette with one small "
         "saturated accent.")
LAYOUT = ("A single object shown alone, {view}, centered with generous margin, the entire object fully visible and not "
          "cropped. Isolated on a plain flat uniform pale grey background, no floor, no cast shadow, no hands, no "
          "person, no text, no labels, no watermark, no frame.")
STYLE_GEAR = ("Semi-realistic anime-influenced Star Wars prop concept art, painterly game item render with clean "
              "tapered lineart and soft cel shading. Worn, lived-in, used-universe equipment: scuffed metal, canvas, "
              "leather and cloth, muted earthy palette with one small saturated accent. Only the described object: "
              "no weapons, no guns, no blasters, no hands.")
SIDE = "in exact side view, pointing to the right"
UPRIGHT = "standing upright in exact front view"
FLAT = "in a clean three-quarter product view"

ANY = {"sex": ["any"], "species": ["any"]}

# id: (name, category, subcategory, description, view, canvas(w,h), approx_length_cm, hands, tags)
W = {}
def _w(i, name, sub, desc, length, hands="one", view=SIDE, wh=(1536, 768), tags=None, cat="weapon", seed_bump=0):
    W[i] = dict(name=name, category=cat, sub=sub, desc=desc, view=view, wh=wh, length_cm=length, hands=hands,
                tags=tags or ANY, seed_bump=seed_bump)

# ---- blaster pistols ----
_w("bp01_holdout_blaster", "Holdout blaster", "blaster_pistol",
   "a tiny concealable holdout blaster pistol, stubby barrel, palm-sized rounded body, worn chrome and black grip", 14)
_w("bp02_frontier_heavy_pistol", "Frontier heavy blaster pistol", "blaster_pistol",
   "a heavy frontier blaster pistol with a thick finned barrel shroud, a small top-mounted scope, a flash suppressor "
   "and a worn wooden-brown grip, scuffed black gunmetal", 30)
_w("bp03_sporting_pistol", "Sporting blaster", "blaster_pistol",
   "a slim elegant sporting blaster pistol with a long thin barrel, polished brass trim and a pale bone grip", 24)
_w("bp04_duelist_long_pistol", "Duelist long-barrel pistol", "blaster_pistol",
   "an antique duelling blaster pistol with a very long octagonal barrel, ornate engraved receiver, curved wooden grip "
   "and a small power cell below the barrel", 38)
_w("bp05_scrap_ion_pistol", "Scrap-built ion pistol", "blaster_pistol",
   "a scavenged ion pistol cobbled together from salvage, exposed blue-glowing coil rings around the barrel, mismatched "
   "plates, wire wraps and a cloth-taped grip", 26)
_w("bp06_officer_sidearm", "Officer's sidearm", "blaster_pistol",
   "a compact military officer sidearm blaster, angular sci-fi body with an asymmetric side-mounted glowing red "
   "power cell, short stepped emitter barrel with cooling vents, grey polymer grip, matte black and steel; clearly a "
   "fictional energy weapon, not a real firearm", 22, seed_bump=500)
# ---- blaster rifles ----
_w("br01_patrol_carbine", "Patrol carbine", "blaster_rifle",
   "a compact patrol blaster carbine with a folding wire stock, short ribbed barrel, side magazine power pack and a "
   "small optic, worn black and olive", 70, "two")
_w("br02_marksman_longrifle", "Marksman long rifle", "blaster_rifle",
   "a long-barrelled marksman blaster rifle with a long tube scope, slim wooden stock, bipod folded under the barrel "
   "and a wrapped cloth sling, sun-faded tan metal", 125, "two")
_w("br03_scatter_blaster", "Scatter blaster", "blaster_rifle",
   "a short heavy scatter-blaster shotgun with a wide flared muzzle, pump grip, chunky receiver and a battered "
   "wooden stock", 85, "two")
_w("br04_bullpup_rifle", "Bullpup assault blaster", "blaster_rifle",
   "a bullpup assault blaster rifle, compact boxy body with the power cell behind the grip, carrying handle with "
   "sight, grey and rust-orange paint chipped to bare metal", 78, "two")
_w("br05_hunter_slugthrower", "Hunter's slugthrower rifle", "blaster_rifle",
   "an old hunting slugthrower rifle, long wooden stock and forend, bolt action, brass fittings, leather sling, "
   "small scope", 115, "two")
_w("br06_ion_carbine", "Ion carbine", "blaster_rifle",
   "an ion carbine with a bulky ringed barrel emitter that glows faint blue, short stock, worn white-and-grey plates",
   75, "two")
# ---- heavy ----
_w("hb01_repeating_blaster", "Repeating heavy blaster", "heavy_blaster",
   "a heavy repeating blaster with a long perforated cooling barrel, large drum power cell, carry handle, front "
   "bipod, scuffed dark grey", 140, "two", wh=(1664, 704))
_w("hb02_rotary_cannon", "Rotary blaster cannon", "heavy_blaster",
   "a man-portable rotary blaster cannon with a cluster of short rotating barrels, back-pack power cable, side grips, "
   "battered olive green armour plating", 120, "two", wh=(1664, 704))
_w("hb03_missile_tube", "Shoulder missile tube", "heavy_launcher",
   "a shoulder-fired missile launcher tube with a front sight hood, pistol grip, forward grip, a targeting box and "
   "hazard-striped end caps, worn tan", 110, "two", wh=(1664, 704))
_w("hb04_flame_projector", "Flame projector", "heavy_launcher",
   "a flame projector weapon with a nozzle barrel, igniter, hose loop to a side fuel canister, heat-blued metal", 95,
   "two", wh=(1664, 704))
# ---- lightsaber hilts (blade is a separate procedural layer, any colour) ----
_w("ls01_hilt_classic", "Lightsaber hilt -- ribbed classic", "lightsaber_hilt",
   "an unlit lightsaber hilt (handle only, no blade), cylindrical silver hilt with black ribbed rubber grip, a "
   "flared emitter shroud at the right end and an activation button", 28)
_w("ls02_hilt_curved", "Lightsaber hilt -- curved duelist", "lightsaber_hilt",
   "an unlit lightsaber hilt (handle only, no blade, not a gun, no trigger), a straight metal cylinder whose "
   "left third bends gently downward like a fencing grip, dark bronze with black leather wrap, a slim emitter at the "
   "right end", 30, tags=None, seed_bump=500)
_w("ls03_hilt_wanderer", "Lightsaber hilt -- wanderer", "lightsaber_hilt",
   "an unlit lightsaber hilt (handle only, no blade), weathered brass and dark wood segments wrapped in faded cloth "
   "cord, simple emitter at the right end", 27)
_w("ls04_hilt_shoto", "Lightsaber hilt -- shoto", "lightsaber_hilt",
   "a short unlit shoto lightsaber hilt (handle only, no blade), compact black and gunmetal body with a gold "
   "ring, emitter at the right end", 18)
_w("ls05_hilt_staff", "Lightsaber hilt -- double staff", "lightsaber_hilt",
   "a long unlit double-ended saberstaff hilt (handle only, no blades), long dark metal shaft with central leather grip "
   "and an emitter at each end", 60, "two")
_w("ls06_hilt_vented", "Lightsaber hilt -- vented crossguard", "lightsaber_hilt",
   "an unlit lightsaber hilt (handle only, no blade), rough-forged dark iron hilt with two short side vent ports "
   "near the right-end emitter forming a small crossguard, wrapped grip", 30)
_w("ls07_hilt_ornate", "Lightsaber hilt -- ornate", "lightsaber_hilt",
   "an unlit ornate lightsaber hilt (handle only, no blade), polished pale silver with engraved filigree, a pearl "
   "inlay and slender emitter at the right end", 29)
_w("ls08_hilt_grey", "Lightsaber hilt -- utilitarian", "lightsaber_hilt",
   "an unlit lightsaber hilt (handle only, no blade), plain grey utilitarian machined hilt with black grip ridges and a "
   "belt clip, emitter at the right end", 26)
# ---- vibro-blades ----
_w("vb01_vibroknife", "Vibroknife", "vibro_blade",
   "a vibroknife combat knife, straight single-edged steel blade with a faint humming emitter seam, black ridged grip "
   "with a small power cell pommel, blade pointing right", 30)
_w("vb02_vibrosword", "Vibrosword", "vibro_blade",
   "a straight vibrosword, long narrow double-edged blade with a dark emitter channel down the centre, compact "
   "crossguard, cord-wrapped grip and a power cell pommel, blade pointing right", 95, "one")
_w("vb03_vibroaxe", "Vibro-axe", "vibro_blade",
   "a two-handed vibro-axe, broad crescent axe head with a glowing amber emitter edge, long metal haft wrapped in "
   "leather, axe head at the right end", 110, "two")
_w("vb04_vibromachete", "Vibro-machete", "vibro_blade",
   "a frontier vibro-machete, wide heavy chopping blade with a notched spine, worn steel, rubber grip with a lanyard, "
   "blade pointing right", 60)
_w("vb05_curved_vibrodagger", "Curved vibrodagger", "vibro_blade",
   "a curved vibrodagger with a sweeping crescent blade, dark steel with a thin violet emitter line, bone-and-wire "
   "handle, blade pointing right", 35)
# ---- bow (Rassira) ----
_w("bw01_rassira_recurve", "Rassira's recurve energy bow", "bow",
   "a tall elegant recurve hunting bow standing upright, dark lacquered wood and blackened metal limbs with fine "
   "gold-wire inlay, a slim cable string and small energy-cell limb tips glowing faint crimson, leather-wrapped grip",
   140, "two", view=UPRIGHT, wh=(768, 1536), tags={"sex": ["female"], "species": ["any"], "character": ["rassira"]})
_w("bw02_rassira_quiver", "Rassira's quiver and arrows", "bow",
   "a slim tall back quiver of dark tooled leather with gold buckles and a shoulder strap, holding a dozen arrows with "
   "dark fletching and slender metal tips", 80, "none", view=UPRIGHT, wh=(768, 1536),
   tags={"sex": ["female"], "species": ["any"], "character": ["rassira"]})
# ---- melee and staffs ----
_w("ms01_electrostaff", "Electrostaff", "staff",
   "an electrostaff, long dark metal staff with crackling blue-white energy caps at both ends and a ribbed central "
   "grip", 170, "two", wh=(1792, 640))
_w("ms02_wanderer_staff", "Wanderer's staff", "staff",
   "a gnarled wooden walking staff with a cloth-wrapped grip, a small metal ferrule at the foot and leather cords and "
   "beads tied near the top (top at the right end)", 175, "two", wh=(1792, 640))
_w("ms03_force_pike", "Force pike", "polearm",
   "a ceremonial force pike, long slender black pole with a narrow glowing stun tip at the right end and a red-wrapped "
   "grip section", 190, "two", wh=(1792, 640))
_w("ms04_stun_baton", "Stun baton", "melee",
   "a security stun baton, short black ribbed cylinder with a blue-glowing contact tip at the right end and a "
   "wrist loop", 50)
_w("ms05_hooked_warclub", "Hooked desert war club", "melee",
   "an original desert-nomad war club, heavy wooden shaft with a hooked scrap-metal head and spikes at the right end, "
   "bound with hide strips and charms", 110, "two")
_w("ms06_warhammer", "Forged war hammer", "melee",
   "a heavy one-handed war hammer with a blocky dented steel head and a short spike, leather-wrapped haft, head at the "
   "right end", 70)
_w("ms07_hunting_spear", "Hunting spear", "polearm",
   "a frontier hunting spear, long wooden shaft, leaf-shaped steel head at the right end with a small crossbar and "
   "wrapped leather grip", 180, "two", wh=(1792, 640))

# ---------------- batch 2: worn carry gear + equipment kits (stand-alone renders; any sex) ----------------
K = {}
REROLL_GEAR = {"sl01_leather_rifle_sling", "pk02_hip_satchel", "pk03_cylinder_duffel", "md03_healing_patches",
               "tl04_multitool", "dp01_datapad", "sv04_ration_pack", "sv07_bedroll", "ms_credit_chits",
               "ms_power_cells", "ms_card_deck"}
BUMP2 = {"ms_card_deck": 900, "ms_credit_chits": 900}  # re-rolled after review: stray blasters leaked in from the weapon style
HUMANOID_HANDS = {"sex": ["any"], "species": ["any"], "species_exclude": ["rhowarr"],
                  "note": "hand/forearm piece; Rhowarr needs a claw variant"}
def _k(i, name, sub, desc, length, slot, view=FLAT, wh=(1024, 1024), tags=None, cat="gear", seed_bump=None):
    seed_bump = BUMP2.get(i) or (500 if seed_bump is None and i in REROLL_GEAR else (seed_bump or 0))
    K[i] = dict(name=name, category=cat, sub=sub, desc=desc, view=view, wh=wh, length_cm=length, hands="none",
                slot=slot, tags=tags or ANY, seed_bump=seed_bump,
                gear_style=i in REROLL_GEAR)

# slings / bandoliers / holsters / scabbards
_k("sl01_leather_rifle_sling", "Leather rifle sling", "sling", "a long worn brown leather rifle sling strap with "
   "brass swivel clips at both ends and a padded shoulder section, laid out in a loose S-curve", 120, "back_strap")
_k("sl02_padded_weapon_sling", "Padded two-point sling", "sling", "a padded olive-drab two-point weapon sling with "
   "quick-release buckles and metal hooks, laid out in a loose loop", 120, "back_strap")
_k("bd01_powercell_bandolier", "Power-cell bandolier", "bandolier", "a diagonal chest bandolier of dark leather with a "
   "row of small cylindrical blaster power cells in loops and a buckle, laid flat in a diagonal", 110, "torso_cross")
_k("bd02_grenade_bandolier", "Grenade bandolier", "bandolier", "a heavy canvas chest bandolier with clipped round "
   "metal grenade canisters and two flap pouches, laid flat in a diagonal", 110, "torso_cross")
_k("bd03_hunter_bandolier", "Hunter's bandolier", "bandolier", "a hunter's bandolier of tooled leather with small "
   "pouches, a trophy charm and a sheathed knife, laid flat in a diagonal", 110, "torso_cross")
_k("bd04_waist_kit_belt", "Kit belt with capsules", "belt", "a wide utility belt with a row of small rounded "
   "capsule pouches and a metal buckle plate, laid flat", 95, "waist")
_k("ho01_droplegs_holster", "Drop-leg holster", "holster", "an empty drop-leg blaster holster of worn brown leather "
   "with a thigh strap, belt loop and a cut-down open top", 35, "hip_right", view=UPRIGHT)
_k("ho02_hip_holster", "Hip holster", "holster", "an empty compact black hip holster for a blaster pistol with a "
   "retention strap and belt clip", 25, "hip_right", view=UPRIGHT)
_k("ho03_shoulder_rig", "Shoulder holster rig", "holster", "an empty shoulder holster rig, crossed leather straps "
   "with a pistol holster on one side and two magazine pouches on the other", 60, "torso_under_arm")
_k("ho04_hilt_clip", "Saber hilt belt clip", "holster", "a small metal belt clip and leather hanger for carrying a "
   "lightsaber hilt at the hip, empty", 12, "hip_left", view=UPRIGHT)
_k("ho05_back_scabbard", "Back scabbard", "scabbard", "an empty long back scabbard for a sword, dark leather with "
   "metal fittings and a diagonal carry strap", 100, "back", view=UPRIGHT, wh=(768, 1536))
# gauntlets / bracers
_k("ga01_wristcomp_gauntlet", "Wrist-computer gauntlet", "gauntlet", "a single armoured forearm gauntlet with a "
   "small glowing wrist computer screen and buttons, scuffed grey plates over leather, empty with no hand inside", 30,
   "forearm_left", tags=HUMANOID_HANDS)
_k("ga02_launcher_bracer", "Launcher bracer", "gauntlet", "a single leather and metal forearm bracer with a short "
   "wrist-mounted dart launcher tube, empty with no hand inside", 28, "forearm_right", tags=HUMANOID_HANDS)
_k("ga03_fighter_gauntlets", "Fighter's gauntlets (pair)", "gauntlet", "a pair of fingerless armoured fighting "
   "gauntlets with knuckle plates and leather cuffs, side by side, empty", 25, "hands", tags=HUMANOID_HANDS)
_k("ga04_grapple_vambrace", "Grapple vambrace", "gauntlet", "a single heavy vambrace with a coiled grapple line "
   "spool and a hook launcher on top, olive and tan, empty with no hand inside", 30, "forearm_left",
   tags=HUMANOID_HANDS)
_k("ga05_dark_bracer", "Ornate dark bracer", "gauntlet", "a single elegant dark lacquered forearm bracer with fine "
   "gold filigree and crimson cord lacing, empty with no hand inside", 26, "forearm_left", tags=HUMANOID_HANDS)
# packs / pouches
_k("pk01_field_backpack", "Field backpack", "pack", "a rugged field backpack of weathered canvas and leather with a "
   "rolled bedroll strapped on top, side pouches and metal buckles", 55, "back", view=UPRIGHT)
_k("pk02_hip_satchel", "Hip satchel", "pack", "a small worn leather hip satchel with a flap, a buckle and a long "
   "strap", 30, "hip_left")
_k("pk03_cylinder_duffel", "Spacer's duffel", "pack", "a cylindrical spacer duffel bag of faded orange canvas with "
   "end caps and a shoulder strap", 70, "back", view=SIDE, wh=(1536, 768))
_k("po01_belt_pouches", "Belt pouches (set)", "pouch", "a set of three small leather belt pouches of different "
   "sizes with snap flaps and belt loops, arranged in a row", 15, "waist", wh=(1536, 768))
# medical
_k("md01_medkit_case", "Medkit case", "medical", "a hard-shell field medkit case, white with worn red cross-shaped "
   "stripe and grey latches, slightly open showing vials and bandages", 35, "item")
_k("md02_stim_injector", "Stim injector", "medical", "a medical stim injector pen with a glowing green ampoule "
   "window and a capped needle tip", 15, "item", view=SIDE, wh=(1536, 768))
_k("md03_healing_patches", "Healing gel patches", "medical", "a small tin of translucent blue healing gel patches "
   "and a rolled bandage", 10, "item")
_k("md04_med_scanner", "Medical scanner", "medical", "a handheld medical diagnostic scanner with a small screen and "
   "a scanning head", 18, "item")
# tools
_k("tl01_hydro_spanner", "Hydraulic spanner", "tool", "a heavy hydraulic spanner wrench tool with an adjustable "
   "jaw and a power grip", 40, "item", view=SIDE, wh=(1536, 768))
_k("tl02_tool_roll", "Mechanic's tool roll", "tool", "an unrolled canvas mechanic's tool roll holding small "
   "drivers, probes and wrenches", 50, "item", wh=(1536, 768))
_k("tl03_fusion_cutter", "Fusion cutter", "tool", "a handheld fusion cutter torch tool with a glowing orange tip, "
   "a heat-shield ring and a power pack grip", 35, "item", view=SIDE, wh=(1536, 768))
_k("tl04_multitool", "Multitool", "tool", "a pocket multitool like a compact folding knife body with small fold-out driver, probe and pliers arms, lying flat", 12,
   "item")
_k("tl05_slicer_kit", "Slicer's kit", "tool", "an open slicer's kit case with a small code-breaking computer, "
   "cables, data probes and a tiny keypad", 30, "item")
# comms / data / sensors
_k("cm01_comlink", "Handheld comlink", "comms", "a handheld comlink, a small cylindrical communicator with an "
   "antenna and a single button", 12, "item", view=UPRIGHT)
_k("cm02_wrist_comlink", "Wrist comlink", "comms", "a wrist-strap comlink with a small round speaker and indicator "
   "lights", 10, "item")
_k("dp01_datapad", "Datapad", "data", "a worn datapad tablet with a glowing screen of glyph-like text and side "
   "buttons", 22, "item")
_k("dp02_datachip_case", "Data-chip case", "data", "a small open case of colourful data chips and a data card", 12,
   "item")
_k("dp03_holo_disk", "Holoprojector disk", "data", "a small round holoprojector disk projecting a faint blue "
   "hologram cone", 10, "item")
_k("sc01_macrobinoculars", "Macrobinoculars", "sensor", "a pair of rugged electronic macrobinoculars with a "
   "rangefinder housing and a neck strap", 20, "item")
_k("sc02_scanner", "Field scanner", "sensor", "a handheld field scanner with a dish sensor head and a glowing "
   "readout", 20, "item")
# survival / misc scene props
_k("sv01_glow_rod", "Glow rod", "survival", "a glow rod flashlight, a slim metal tube with a bright glowing end",
   25, "item", view=SIDE, wh=(1536, 768))
_k("sv02_breath_mask", "Breath mask", "survival", "a compact breath mask that covers the mouth with small twin "
   "filter canisters and a head strap", 15, "face")
_k("sv03_grapple_launcher", "Grappling hook launcher", "survival", "a handheld grappling hook launcher with a "
   "folding three-prong hook and a line spool", 30, "item", view=SIDE, wh=(1536, 768))
_k("sv04_ration_pack", "Ration packs", "survival", "a stack of sealed foil ration packs and a ration bar", 15, "item")
_k("sv05_canteen", "Canteen", "survival", "a dented metal canteen with a cloth cover and a shoulder strap", 25,
   "hip_right")
_k("sv06_camp_lantern", "Camp lantern", "survival", "a rugged portable camp lantern with a warm glowing core and a "
   "carry handle", 25, "item", view=UPRIGHT)
_k("sv07_bedroll", "Bedroll", "survival", "a rolled bedroll blanket tied with two leather straps", 60, "back",
   view=SIDE, wh=(1536, 768))
_k("ms_binders", "Binders", "misc", "a pair of metal restraining binders (cuffs) with a lock light", 15, "item")
_k("ms_credit_chits", "Credit chits", "misc", "a small pile of rectangular metal-and-plastic credit chits with tiny glowing readouts and "
   "angular sci-fi coin tokens beside a leather purse, no paper money", 10, "item")
_k("ms_power_cells", "Power cells", "misc", "a few spare blaster power cells and energy packs lying together", 12,
   "item")
_k("ms_frag_grenade", "Frag grenade", "misc", "a round metal frag grenade with a ridged band and a blinking arming "
   "light", 8, "item")
_k("ms_smoke_grenade", "Smoke grenade", "misc", "a cylindrical smoke grenade canister with a pull ring", 12, "item",
   view=UPRIGHT)
_k("ms_card_deck", "Gambling cards", "misc", "a loose fan of thin translucent alien gambling cards lying on their own (no hand), each with a glowing "
   "abstract geometric glyph (circle, triangle, square) instead of earth suits, no clubs, hearts, spades or diamonds", 10, "item")
_k("ms_rope_coil", "Synth-rope coil", "misc", "a coiled length of grey synth-rope with a metal clip", 30, "item")

CATALOG = {"weapons": W, "gear": K}


def prompt_for(it):
    if it.get("gear_style"):
        return f"{STYLE_GEAR} Subject: {it['desc']}. " + LAYOUT.format(view=it["view"])
    return f"{STYLE} Subject: {it['desc']}. " + LAYOUT.format(view=it["view"])


def gen(items):
    import pd_gen as G
    for k, (iid, it) in enumerate(items.items()):
        seed = SEED0 + list(ALL).index(iid) + it.get("seed_bump", 0)
        w, h = it["wh"]
        G.run(STAGE, iid, prompt_for(it), [], seed, w=w, h=h,
              extra={"asset_id": iid, "asset_round": "round3-asset-library", "refs_as_conditioning": False})


def src_path(iid):
    seed = SEED0 + list(ALL).index(iid) + ALL[iid].get("seed_bump", 0)
    return Path("E:/StarWars/visual-forge/paperdoll") / STAGE / f"pd_{STAGE}_{iid}_s{seed}_00.png"


def cut(img, tol=26.0, hole_tol=18.0, hole_min=900):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    H, Wd, _ = a.shape
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    bg = np.median(border, axis=0)
    d = np.sqrt(((a - bg) ** 2).sum(-1))
    near = d < tol
    lab, _ = ndi.label(near)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bgm = np.isin(lab, edge[edge > 0])
    # enclosed flat background pockets (trigger guards, bow string gap)
    lab2, n2 = ndi.label((d < hole_tol) & ~bgm)
    if n2:
        sizes = ndi.sum(np.ones_like(d), lab2, index=np.arange(1, n2 + 1))
        big = np.where(sizes >= hole_min)[0] + 1
        bgm |= np.isin(lab2, big)
    fg = ~bgm
    fg = ndi.binary_opening(fg, iterations=1)
    lab3, n3 = ndi.label(fg)
    if n3:
        sizes = ndi.sum(fg, lab3, index=np.arange(1, n3 + 1))
        keep = np.where(sizes >= max(200, sizes.max() * 0.004))[0] + 1
        fg = np.isin(lab3, keep)
    alpha = ndi.gaussian_filter(fg.astype(np.float32), 0.8)
    alpha = np.clip((alpha - 0.15) / 0.7, 0, 1)
    # despill pale-grey halo on the soft edge
    rgba = np.dstack([a, alpha * 255]).astype(np.uint8)
    out = Image.fromarray(rgba, "RGBA")
    bb = out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    return out.crop(bb) if bb else out


def icon(cutout, size=256, pad=14):
    c = cutout
    s = (size - 2 * pad) / max(c.width, c.height)
    c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.LANCZOS)
    ic = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ic.alpha_composite(c, ((size - c.width) // 2, (size - c.height) // 2))
    return ic


BLADES = {"blue": (70, 150, 255), "green": (80, 230, 90), "red": (255, 50, 40), "purple": (190, 80, 255),
          "yellow": (255, 220, 60), "white": (235, 240, 255)}


def blade_layer(rgb, length_px=900, core=10, glow=34):
    """Procedural lightsaber blade (horizontal, emitter at x=0). Separate layer so any hilt takes any colour."""
    Wd, Hh = length_px + glow * 2, core + glow * 4
    cy = Hh // 2
    m = Image.new("L", (Wd, Hh), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, cy - core // 2, length_px, cy + core // 2], radius=core // 2, fill=255)
    halo = np.asarray(m.filter(ImageFilter.GaussianBlur(glow / 2.2))).astype(np.float32) / 255
    halo2 = np.asarray(m.filter(ImageFilter.GaussianBlur(glow / 6))).astype(np.float32) / 255
    coreA = np.asarray(m).astype(np.float32) / 255
    col = np.array(rgb, np.float32)
    rgbA = np.clip(col * np.clip(halo * 2.2 + halo2, 0, 1)[..., None] * (1 - coreA[..., None])
                   + 255 * coreA[..., None] + col * 0.25 * coreA[..., None], 0, 255)
    alpha = np.clip(np.maximum(halo * 1.6, np.maximum(halo2 * 1.2, coreA)), 0, 1)
    return Image.fromarray(np.dstack([rgbA, alpha * 255]).astype(np.uint8), "RGBA")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def do_cut(items, cat):
    man = []
    for iid, it in items.items():
        sp = src_path(iid)
        if not sp.exists():
            print("missing", iid); continue
        od = ROOT / cat / iid
        od.mkdir(parents=True, exist_ok=True)
        c = cut(Image.open(sp))
        c.save(od / f"{iid}.png")
        c.save(od / f"{iid}.webp", lossless=True)
        ic = icon(c)
        ic.save(od / f"{iid}_icon256.webp", lossless=True)
        ic.save(od / f"{iid}_icon256.png")
        long_px = max(c.width, c.height)
        rec = dict(id=iid, name=it["name"], category=it["category"], subcategory=it["sub"], hands=it["hands"],
                   approx_length_cm=it["length_cm"], art_px_per_cm=round(long_px / it["length_cm"], 2),
                   gw1_scale=round(3.6 * it["length_cm"] / long_px, 4), orientation=it["view"],
                   tags=it["tags"], source=str(sp).replace("\\", "/"), source_sha256=sha(sp),
                   files={f.name: sha(f) for f in sorted(od.iterdir()) if f.suffix in (".png", ".webp")
                          and not f.name.startswith("blade")})
        if "slot" in it:
            rec["slot"] = it["slot"]
        if it["sub"] == "lightsaber_hilt":
            rec["blade_layers"] = "procedural, see lightsaber_blades/ (emitter = right end of hilt)"
            rec["double_ended"] = iid == "ls05_hilt_staff"
        man.append(rec)
    if cat == "weapons":
        bd = ROOT / cat / "lightsaber_blades"
        bd.mkdir(parents=True, exist_ok=True)
        for nm, rgb in BLADES.items():
            b = blade_layer(rgb)
            b.save(bd / f"blade_{nm}.png"); b.save(bd / f"blade_{nm}.webp", lossless=True)
            icon(b).save(bd / f"blade_{nm}_icon256.webp", lossless=True)
            man.append(dict(id=f"blade_{nm}", name=f"Lightsaber blade -- {nm}", category="weapon",
                            subcategory="lightsaber_blade", tags=ANY, procedural=True,
                            files={f.name: sha(f) for f in sorted(bd.iterdir()) if f.name.startswith(f"blade_{nm}")}))
        # ignited previews (hilt + blade) for review only
        for iid in [i for i in items if items[i]["sub"] == "lightsaber_hilt"]:
            hp = ROOT / cat / iid / f"{iid}.png"
            if hp.exists():
                ignited_preview(Image.open(hp), iid).save(ROOT / cat / iid / f"{iid}_ignited_preview.webp", lossless=True)
    return man


def ignited_preview(h, iid):
    cols = list(BLADES)
    col = cols[list(W).index(iid) % len(cols)]
    hh = h.resize((360, max(1, round(h.height * 360 / h.width))), Image.LANCZOS)
    b = blade_layer(BLADES[col], length_px=900)
    dbl = iid == "ls05_hilt_staff"
    Wt = hh.width + b.width * (2 if dbl else 1) + 20
    Ht = max(hh.height, b.height) + 40
    cv = Image.new("RGBA", (Wt, Ht), (24, 24, 30, 255))
    cy = Ht // 2
    x0 = b.width if dbl else 0
    if dbl:
        cv.alpha_composite(b.transpose(Image.FLIP_LEFT_RIGHT), (x0 - b.width + 34 + 6, cy - b.height // 2))
    cv.alpha_composite(b, (x0 + hh.width - 34 - 6, cy - b.height // 2))
    cv.alpha_composite(hh, (x0, cy - hh.height // 2))
    return cv


def sheet(man, title, out, cols=6, cell=300):
    items = [m for m in man]
    rows = (len(items) + cols - 1) // cols
    S = Image.new("RGB", (cols * cell, 60 + rows * (cell + 40)), (236, 233, 226))
    dr = ImageDraw.Draw(S)
    try:
        f = ImageFont.truetype("arial.ttf", 15); ft = ImageFont.truetype("arialbd.ttf", 26)
    except OSError:
        f = ft = ImageFont.load_default()
    dr.text((16, 14), title, fill=(30, 30, 30), font=ft)
    for k, m in enumerate(items):
        x, y = (k % cols) * cell, 60 + (k // cols) * (cell + 40)
        icp = next((ROOT / d / m["id"] / f"{m['id']}_icon256.webp" for d in CATALOG
                    if (ROOT / d / m["id"] / f"{m['id']}_icon256.webp").exists()), None)
        if icp is None:
            icp = ROOT / "weapons" / "lightsaber_blades" / f"{m['id']}_icon256.webp"
        ic = Image.open(icp).convert("RGBA")
        bgc = (40, 40, 48) if m["subcategory"] == "lightsaber_blade" else (250, 249, 245)
        tile = Image.new("RGBA", (256, 256), bgc + (255,)); tile.alpha_composite(ic)
        S.paste(tile.convert("RGB"), (x + 22, y + 10))
        t = m["tags"]
        dr.text((x + 22, y + 270), m["id"][:34], fill=(20, 20, 20), font=f)
        dr.text((x + 22, y + 288), f"sex:{','.join(t['sex'])} sp:{','.join(t['species'])}", fill=(90, 70, 40), font=f)
    S.save(out, lossless=False, quality=92)


ALL = {}
for _c in CATALOG.values():
    ALL.update(_c)

if __name__ == "__main__":
    steps = os.environ.get("ASSET_STEP", "gen,cut,sheet").split(",")
    cat = os.environ.get("ASSET_CAT", "weapons")
    items = dict(CATALOG[cat])
    only = os.environ.get("ASSET_ONLY")
    if only:
        items = {k: v for k, v in items.items() if k in only.split(",")}
    if "gen" in steps:
        gen(items)
    if "cut" in steps or "sheet" in steps:
        man = do_cut(items, cat)
        mp = ROOT / cat / f"manifest_{cat}.json"
        mp.write_text(json.dumps({"round": "round3-asset-library", "category": cat,
                                  "note": "Cosmetic art assets only; no gameplay statistics. Tags route items to "
                                          "eligible characters (sex/species).", "items": man}, indent=2),
                      encoding="utf-8")
        if "sheet" in steps:
            (ROOT / "review").mkdir(parents=True, exist_ok=True)
            sheet(man, f"Genesis asset library -- {cat} ({len(man)} items, icons 256 px)",
                  ROOT / "review" / f"AL_{cat}_icons.webp")
        print("manifest", mp, len(man))
