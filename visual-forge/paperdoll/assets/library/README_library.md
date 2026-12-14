# Genesis asset library (round 3, 2026-12-14): read me first

This is for whoever builds the character creator and customizer. Everything here is cosmetic art. There are no gameplay statistics, classes or proficiencies.

## Files
- `library_manifest.json` is the single index. It has these groups:
  - `apparel_sw_sets`: the round-2 Star Wars gear sets, one entry per piece, plus species variants.
  - `apparel_gowns`: the round-3 high-fantasy gowns, female-only.
  - `hair`: 40 hairstyles.
  - `weapons` and `gear`: stand-alone items from pd_assets.py.
- `icons/<group>/<id>_icon256.webp` (and `.png`): a 256 px square transparent icon for every piece. Weapon and gear icons sit beside their cutouts in `../weapons/<id>/` and `../gear/<id>/`.
- Paper-doll layers live in the paperdoll tree (`sets/fit/...`, `hair/fit/...`), in GW1 space: 1024 x 1024 px, 3.6 px/cm, three views (`front`, `profileL`, `rear`).
  - Stack them by the z order in `pd_sets_fit.Z`: trousers 20, boots 30, torso 40, armor 50, outer 55, belt 65, gloves 70, hair 85, head 90.
  - `*_armband_*` layers are the parts drawn over the arm. `*_hide_*` masks hide body pixels under boots and shoes.

## Routing rules (who may wear what)
- `tags.sex`: the sex the piece was designed for.
- `tags.sex_strict`:
  - `true`: only characters of that sex may use the piece. This covers dresses, gowns, skirts, veils, corsets, heeled shoes and every round-3 gown piece. Dresses never reach a male character.
  - `false`: styled for that sex, but anyone may wear it.
- `tags.species` / `tags.species_exclude`:
  - Head pieces: the base version is for H-HUMAN heads. Togruta use `*_head_montral`, Rhowarr use `*_head_crest`.
  - Gloves and gauntlets: Rhowarr use `*_gloves_claw`. Stand-alone gauntlets exclude Rhowarr.
  - Hair: H-HUMAN heads only. Togruta montrals and lekku are anatomy, and Rhowarr has no hair layer.
- `eligible_characters`: precomputed from `roster` + tags.
- `fitted_layers_for`: characters that already have fitted layers on disk. The creator should offer only those for paper-doll pieces.

## Weapons
- Weapons point to the right, in side view.
  - `approx_length_cm` and `gw1_scale` (multiply the cutout by it to reach GW1 scale) are art-scale hints only.
- Lightsaber hilts have the emitter at the right end.
  - Blades are separate procedural layers in `../weapons/lightsaber_blades/blade_<colour>`, so any hilt takes any colour.
  - `ls05_hilt_staff` is double-ended.
