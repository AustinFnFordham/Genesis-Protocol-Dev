"""Round 2 gear, extension (owner 2026-12-13: "Yeah 25 female and 25 male"): sets s11-s25 (male, on the grey->magenta
male mannequin from Aero's base) and f01-f25 (female, on a female mannequin made the same way from Rassira's approved
base, rig 'rassira'). Same pieces, same cut and fit. Imported by pd_sets_gen (SETS is extended in place)."""
M = {
 "s11_salvage_diver": ("Salvage diver", "a dented grey salvage helmet with a small lamp on one side; the face stays uncovered", "a rubberised dark-teal work jacket, hip length, long sleeves", None, "a pair of thick black rubber gloves", "rubberised dark-teal trousers", "a pair of heavy grey magnetic boots reaching mid-calf"),
 "s12_desert_rider": ("Desert rider", "a dark-indigo head wrap turban with its veil lowered around the neck; face uncovered", "an indigo riding robe-coat with long sleeves, the hem reaching the knees", None, "a pair of brown leather riding gloves", "loose grey trousers", "a pair of tall soft brown leather riding boots"),
 "s13_starport_officer": ("Starport officer", "a navy peaked officer cap with a silver band", "a navy uniform tunic with silver buttons and a small rank plaque, hip length, long sleeves", None, "a pair of black dress gloves", "straight navy uniform trousers", "a pair of polished black knee boots"),
 "s14_marsh_hunter": ("Marsh hunter", "a patched brown leather hood that covers the head and neck, face left open", "a moss-green waxed hunting coat, mid-thigh length, long sleeves", None, "a pair of green fingerless cloth wraps", "dark olive heavy trousers", "a pair of tall dark rubber swamp boots reaching the knee"),
 "s15_cargo_hauler": ("Cargo hauler", "a yellow hard hat", "a bright orange high-visibility vest over a grey long-sleeved work shirt", None, "a pair of grey padded work gloves", "dark canvas work trousers with knee pads", "a pair of tan work boots, ankle high"),
 "s16_cloister_initiate": ("Cloister initiate", "a simple grey cloth cowl over the head, face left open", "an undyed rough-spun long-sleeved tunic reaching mid-thigh, tied with a rope belt", None, "a pair of thin grey cloth hand wraps", "loose undyed cloth trousers", "a pair of simple cloth-wrapped soft boots"),
 "s17_arena_brawler": ("Arena brawler", "a red padded sparring headguard that leaves the face open", "a sleeveless red-and-black padded fighting vest", None, "a pair of red padded fighting gloves", "black loose fight trousers", "a pair of red-laced high-top fighting boots"),
 "s18_ridge_sniper": ("Ridge sniper", "a mottled grey-brown camouflage hood, face left open", "a mottled grey-brown camouflage field jacket, hip length", None, "a pair of grey thin shooting gloves", "mottled grey-brown camouflage trousers", "a pair of grey-brown suede boots reaching mid-calf"),
 "s19_frontier_marshal": ("Frontier marshal", "a wide-brimmed dark-brown hat", "a long brown duster coat with long sleeves, the hem reaching the knees", None, "a pair of brown leather gloves", "dark grey trousers", "a pair of brown riding boots"),
 "s20_hangar_tech": ("Hangar tech", "a grey cap with a small headset and microphone", "a blue-grey zip coverall top with shoulder patches, long sleeves", None, "a pair of thin blue work gloves", "blue-grey coverall trousers", "a pair of black ankle safety boots"),
 "s21_shock_trooper": ("Shock trooper", "a fully closed dark-green armoured helmet with two round dark eye lenses", "a fitted dark-grey long-sleeved bodyglove top", "an angular dark-green armoured chest and back plate with small shoulder plates", "a pair of dark-green armoured gauntlets", "dark grey trousers with dark-green thigh plates", "a pair of dark-green armoured boots reaching mid-calf"),
 "s22_explorer": ("Explorer", "a khaki pith-style expedition helmet", "a khaki expedition shirt-jacket with many pockets, hip length, long sleeves", None, "a pair of brown driving gloves", "khaki trousers", "a pair of brown lace-up hiking boots"),
 "s23_crimson_guard": ("Crimson guard", "a crimson-and-gold open-face ceremonial helmet with a short metal crest; the face stays uncovered", "a crimson long-sleeved padded tunic", "a polished gold-bronze breastplate with a back plate", "a pair of crimson gauntlets with gold trim", "dark crimson trousers", "a pair of black boots with gold trim reaching the knee"),
 "s24_street_racer": ("Street racer", "a white-and-red open-face racing helmet with the visor raised", "a red-and-white padded racing jacket, waist length", None, "a pair of red racing gloves", "black padded racing trousers", "a pair of white-and-red racing boots"),
 "s25_fire_crew": ("Fire crew", "a grey fire-resistant hood with goggles on the forehead, face left open", "a charcoal heavy fire-resistant coat with yellow reflective bands, mid-thigh length", None, "a pair of thick yellow-grey gauntlets", "charcoal trousers with yellow reflective bands", "a pair of heavy black fire boots reaching mid-calf"),
}
F_ = {
 "f01_waste_scavenger": ("Waste scavenger", "a tattered grey scarf hood with goggles on the forehead, face left open", "a patched brown leather jacket cropped at the waist, long sleeves", None, "a pair of brown fingerless leather gloves", "grey cargo trousers", "a pair of scuffed brown boots reaching mid-calf"),
 "f02_ace_pilot": ("Ace pilot", "a white open-face pilot helmet with a blue stripe and a raised visor", "a navy flight jacket with white piping, waist length", None, "a pair of white flight gloves", "navy flight trousers", "a pair of black flight boots"),
 "f03_duelist": ("Duelist", "a dark-red cloth headband tied at the back", "a fitted dark-red high-collared long coat with long sleeves, the hem at mid-thigh", None, "a pair of black leather gloves", "slim black trousers", "a pair of tall black boots with red trim"),
 "f04_field_medic": ("Field medic", "a white soft cap with a pale blue band", "a white-and-pale-blue field medic jacket with small pouches, hip length", None, "a pair of thin pale blue gloves", "white trousers with side pockets", "a pair of grey boots"),
 "f05_huntress": ("Huntress", "a dark leather half-helmet; the face stays uncovered", "a dark-green long-sleeved leather top", "a light brown leather-and-plate chest armour with a back plate", "a pair of brown archer gloves", "dark green trousers", "a pair of brown knee boots"),
 "f06_envoy": ("Envoy", "an elegant silver circlet headpiece", "a high-collared ivory long coat with silver trim, long sleeves, the hem at the knees", None, "a pair of long ivory gloves", "slim ivory trousers", "a pair of silver-grey heeled boots"),
 "f07_engine_mechanic": ("Engine mechanic", "a red bandana tied over the head with goggles on top", "an orange work jacket with sleeves rolled to the elbow", None, "a pair of thick grey work gloves", "grey utility trousers", "a pair of black work boots"),
 "f08_tracker": ("Tracker", "an open-face dark-grey helmet with a small lens eyepiece over one eye; the face stays uncovered", "a fitted black long-sleeved bodyglove top", "a battered steel-grey chest plate with a back plate and shoulder guards", "a pair of grey gauntlets", "black trousers with grey knee plates", "a pair of steel-grey boots"),
 "f09_snow_scout": ("Snow scout", "a pale-blue fur-lined hood, face left open", "a pale-blue padded parka, hip length", None, "a pair of white padded gloves", "grey insulated trousers", "a pair of white snow boots"),
 "f10_canopy_ranger": ("Canopy ranger", "a green cloth head wrap", "an olive long-sleeved field shirt with chest pockets", None, "a pair of tan leather gloves", "green camouflage trousers", "a pair of dark brown jungle boots"),
 "f11_cantina_musician": ("Cantina musician", "a violet beret", "a short violet velvet jacket with gold embroidery, long sleeves", None, "a pair of black fingerless gloves", "black flared trousers", "a pair of violet ankle boots"),
 "f12_desert_courier": ("Desert courier", "a sand-coloured wrap headscarf", "a light tan long tunic coat with long sleeves, the hem at mid-thigh", None, "a pair of brown hand wraps", "loose sand-coloured trousers", "a pair of soft desert boots"),
 "f13_security_officer": ("Security officer", "a dark-blue peaked cap", "a dark-blue uniform jacket, hip length", "a black rigid protective chest vest with a back panel", "a pair of black gloves", "dark-blue trousers", "a pair of black boots"),
 "f14_ship_engineer": ("Ship engineer", "a grey headset with a small lens over one eye", "a grey-green zip coverall top with long sleeves", None, "a pair of grey gloves", "grey-green coverall trousers", "a pair of black boots"),
 "f15_temple_guardian": ("Temple guardian", "a bronze open-face helmet with cheek guards; the face stays uncovered", "a deep-blue long-sleeved tunic", "a bronze chest armour with a back plate and shoulder guards", "a pair of blue gauntlets with bronze trim", "deep-blue trousers", "a pair of boots with bronze trim"),
 "f16_marsh_forager": ("Marsh forager", "a moss-green hood, face left open", "a brown waxed jacket, mid-thigh length", None, "a pair of green hand wraps", "brown trousers", "a pair of tall rubber boots"),
 "f17_speed_racer": ("Speed racer", "a black-and-yellow racing helmet with the visor raised; the face stays uncovered", "a black-and-yellow racing jacket, waist length", None, "a pair of yellow racing gloves", "black racing trousers", "a pair of black boots with yellow trim"),
 "f18_noble_traveler": ("Noble traveller", "a wide-brimmed plum travel hat", "a plum travel coat with long sleeves, the hem at the knees", None, "a pair of grey gloves", "grey trousers", "a pair of black riding boots"),
 "f19_commando": ("Commando", "a fully closed olive helmet with a dark visor", "a fitted olive long-sleeved bodyglove top", "an olive armoured chest rig with pouches and a back plate", "a pair of black combat gloves", "olive trousers with knee armour", "a pair of black combat boots"),
 "f20_archivist": ("Archivist", "a teal hood, face left open", "a teal scholar's coat with long sleeves, the hem at mid-thigh", None, "a pair of thin grey gloves", "dark slim trousers", "a pair of soft grey boots"),
 "f21_salvager": ("Salvager", "orange welding goggles on a dark strap around the head", "a rust-orange work vest over a grey long-sleeved shirt", None, "a pair of brown work gloves", "rust-brown trousers", "a pair of brown boots"),
 "f22_sand_sailor": ("Sand sailor", "a white head wrap with a blue tassel", "a loose white-and-blue shirt-jacket with long sleeves", None, "a pair of blue sailing gloves", "white trousers", "a pair of blue-grey boots"),
 "f23_arena_champion": ("Arena champion", "a silver open-face helmet with a low fin; the face stays uncovered", "a crimson long-sleeved tunic", "a silver chest plate with a back plate", "a pair of silver bracer gauntlets", "crimson trousers", "a pair of silver greave boots"),
 "f24_night_runner": ("Night runner", "a black hood with dark goggles on the forehead, face left open", "a black-and-charcoal fitted jacket, hip length", None, "a pair of black gloves", "black slim trousers", "a pair of soft black boots"),
 "f25_field_grower": ("Field grower", "a straw-coloured wide-brimmed sun hat", "a faded green long-sleeved work shirt", None, "a pair of canvas work gloves", "brown work trousers", "a pair of muddy brown boots"),
}


def as_sets(d, sex):
    out = {}
    for sid, (t, h, to, ar, g, tr, b) in d.items():
        e = {"title": t, "sex": sex, "head": h, "torso": to, "gloves": g, "trousers": tr, "boots": b}
        if ar: e["armor"] = ar
        out[sid] = e
    return out


MORE = {**as_sets(M, "m"), **as_sets(F_, "f")}
