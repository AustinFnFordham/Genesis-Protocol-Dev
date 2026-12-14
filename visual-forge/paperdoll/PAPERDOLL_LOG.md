# Paper-doll system: work log, 2026-12-13

The owner's direction was relayed from another session. It is quoted in `PAPERDOLL_SPEC.md`, the living spec that holds
the slots, layer order, body types, occlusion rules and pose library.

During the work the owner also sent pose reference sheets (lightsaber forms I–VII, blaster, rifle, archer, staff, dynamic
poses, a layered Jedi concept) and a 4×4 underwear grid, asking for "closer to 3A and 2R".

**Rules followed**
- Local only, except the review sheets, which go to the owner's private Drive.
- No LoRA, downloads or paid services.
- Rhowarr's Main_POC_REFS originals were read only; nothing was written there.
- Rassira's hidden_ledger and prompts.md were not opened.
- No game data, schemas or equipment definitions were touched.
- The production ComfyUI on :8188 was untouched. All work ran on the side-by-side :8189.

## Method
- **Model:** Qwen-Image 2.1 Turbo BF16, 8-step ManualSigmas, cfg 1, euler.
- **Reference images:** `TextEncodeQwenImage21` takes reference images. With the VAE connected they are also spliced in
  as latents, so one model gives:
  1. Identity carry-over from an owner-picked or approved image:
     - Rassira: VFR2 s74003 D1 sheet plus its face crop.
     - Aero and Varon: approved avatars.
     - Togruta: the provisional fitting base.
     - Rhowarr: "Rhowarr the Crimson Reptilian Warrior.png".
  2. Pose and layout control from the deterministic mannequins in `scripts/pd_poses.py`.
  3. Localized edits: the eye fix and the underwear variants.

## Results

### 1. Rassira eye fix (binding rule: no visible eyes)
- **Base turnarounds:** all 4 new seeds are eyeless in front and profile. Each has a full face (brows, nose,
  cheekbones, lips) with smooth, sealed eye areas. The band is its own `accessories/band` layer.
- **v1 failure:** a wording that only removed the eyes gave blank, mannequin-like faces with no nose or brows. Rejected;
  the test files are in `test/`.
- **Action poses:** generating in a pose brings the eyes back in every frame. A localized edit pass (`eyefix/`) removed
  them from all 23 frames, with markings and expression kept. Every Rassira frame needs this pass in production.
- **Earlier R2 base:** the localized edit of the earlier R2 eyeless2 s75001 base also worked
  (`test/pd_test_C2_eyefix_edit_*`).

### 2. P00 base turnarounds, all 5 characters (`bases/`, sheet PD1)
- 4 seeds each, front | left profile | rear, bald, underwear only, barefoot.
- **Togruta:** montrals and lekku are now correct with a reference image.
- **Rhowarr:** keeps his crest, glowing markings and tattoos (including "BATLE" on the forehead and the knee smileys)
  from the original.
- **Varon:** keeps the cheek mark on his own left cheek.
- **Scale:** Qwen ignores the mannequin scale and fills the frame. `pd_normalize.py` fixes this deterministically:
  - true height at 3.6 px/cm on 1024×1024 RGBA frames, floor at y=984;
  - background flood-filled to alpha, enclosed pockets included (sheet PD2, `normalized/`);
  - review-grade matte.

### 3. Women's underwear (`underwear/`, sheet PD3)
- **Reading of the owner's grid:**
  - "3A" = row 3, column а: an asymmetric high-neck bodysuit with a lace-up front.
  - "2R" = row 2, column г: a strappy two-piece with a thigh strap.
  - Confirm the reading.
- **Results:** each is a localized edit of the base, so face, markings, body and lekku are unchanged. Clean results on
  Rassira (both seeds) and the Togruta.

### 4. Pose library v0.2 (`poses/`, sheets PD4, PD5)
- 23 action poses, rebuilt after the owner's reference sheets:
  - movement ×7;
  - blaster ×4;
  - lightsaber forms I–VII;
  - Force ×2;
  - punch, staff guard and bow draw.
- **Two-hand grips** use 2-bone IK. Weapon guides appear on the review wireframes only.
- **Outputs:**
  - every pose for all 3 body types;
  - an OpenPose map for every pose;
  - `poses.json` with all joints in 3D (cm) and 2D (px).
- v0.1 is kept in `poses_v01/`.

### 5. Consistency proof: every character in every pose (`actions_v3/`, sheets PD6_*)
- **Method:** edit mode with the mannequin as image 1 and the base as image 2. 115 frames.
  - With the base as image 1, the figure mostly stood still (`actions/`).
  - OpenPose maps produced artefacts (`actions_t2/`).
- **Results:**
  - Identity is consistent across all poses.
  - Pose fidelity is good for BT-F and BT-M and weaker for BT-L. Rhowarr often drifts toward a flexing stance.
  - In B01 Rhowarr drew a pistol despite "no props". Generated weapons must be rejected or edited out.
  - Figures turn a little more toward the camera than the wireframe, and the stances come out narrower.
  - These are base-body frames; gear layers come next.

## Open items for the owner
1. **Pick one base seed per character** (PD1). The action proof used Claude's provisional picks: Rassira 77002,
   Aero 77002, Varon 77001, Togruta 77001, Rhowarr 77001.
2. **Women's underwear standard:** default, 3A or 2R. The choice is baked under every outfit.
3. **Rhowarr's tattoos:** the lettering ("BATLE", "I luv Mom") and the knee smileys came through from the original. Keep
   them on the base, or move them to a separate markings layer?
4. **Pose list review:** which poses to add, cut or adjust; any of the dynamic-sheet poses (falls, climbing, more jumps).
5. **Next build step:** draw the first gear set on the body-type mannequins and test it across characters.
   - Proposed first set: one Jedi-style robe, boots, a belt with clips and holster, and one over-armor piece.
   - A hair set shared by Aero, Varon and Rassira.
6. **Togruta:** handled with a reference image, no LoRA needed so far. The community LoRA question can stay closed
   unless headgear fitting needs it.

## 2026-12-13 (evening) — owner review + equipment set 1 (P0)
- Read owner file "VF Paper-Doll Review + Equipment Addendum 2026-12-13.md" (Drive) and followed it. P0 only.
- Bases registered (GW1 + LF0 mapping): `pd_registration.py` → `selected/`, `registration/registration_profile_GW1.json`.
- Appearance channels v0: `pd_channels.py` → `channels/`, sheet PE1.
- Identity-fix candidates (not adopted): Rhowarr rear-clean, Rassira eye region → `identity_fix/`.
- Equipment masters (`pd_equip_masters.py`): reference only; several drew people despite wording (documented).
- Fits (`pd_equip_fit.py`, Qwen-Image 2.1 Turbo edit at native 1536×960, seeds 82001/82002 (+82003-5 pauldron)) →
  `equipment_fitted/` (raw) and `equipment/layers/` (RGBA panel + GW1 per view).
- Occluders (`pd_armmask.py`, `pd_lekkumask.py`) → `occluders/`.
- Programmatic belt (`pd_belt_parts.py`, `pd_belt.py`) → `equipment/belt/{art,fit,geometry}`, `belt_item.json`.
- Rigid pauldron (`pd_pauldron.py`, source fit s82005) → `equipment/pauldron/`.
- Sheets EQ0-EQ7 (`pd_eq_sheets.py`). Spec → revision 2 (r1 preserved as `PAPERDOLL_SPEC_r1_2026-12-13.md`).
- No gameplay data, schemas, equipment definitions or GitHub touched. No LoRA, no downloads. Production ComfyUI :8188 untouched.

## 2026-12-13 (late) — Equipment Set 1 review → starter outfit concepts + Paper-Doll Studio
- Read owner file "Equipment Set 1 Review + Starter Outfits Authorization 2026-12-13.md" (Drive) incl. his two notes.
- Recorded decisions: tunic s82001 primary / s82002 alternative; Rhowarr rear-clean s80002 provisional (Rowan); Rassira
  eye-region s80002 provisional; BATLE/BATTLE untouched. Owner: deliverables in WebP/PNG/SVG, no JPEG.
- Starter outfit concepts (`pd_outfits.py`, Qwen edit of selected bases + each character's own approved outfit ref,
  seeds 84001/84002) → `outfits/`. Primary picks: Aero 84001, Varon 84001, Rassira 84001, Togruta 84001, Rhowarr 84002
  (84001 put a helmet over his head). Nothing extracted yet: waiting for owner approval per review §12.
- Sheets (WebP): OF0 lineup at registered height, OF_{character} (concept vs selected anatomy vs identity refs);
  EQ0-EQ7 regenerated as WebP.
- Paper-Doll Studio (`review/paperdoll-studio/`, `pd_studio_build.py`): drag-and-drop equip viewer; rigid gear attached
  at runtime from socket/anchor data; belt sockets for all positions exported (`pd_belt.py`), belt re-fit over both tunic
  variants (`_overtunic`, `_overtunic2`).
- Not started (per review §15/§16): motion/pose rework, rig/retargeting investigation, spec r3, Rassira marking map.

## 2026-12-13 night — motion thin slice (owner-approved order: rig -> Aero 8-frame walk -> gear-in-motion test), STOP for review
- Rig: `scripts/pd_rig.py` -> `rig/rig_{ch}.json|svg`, `rig/RG1_rigs.webp`. One fixed bind skeleton per character x front/profileL/rear in GW1.
  15 bones, joint heights = anthropometric fractions of cranial H, x from each silhouette + arm occluder mask. Bone-bound sockets (head, neck, shoulders, waist, hands, feet).
  Flags: Varon + Rhowarr shoulders estimated (their arm masks miss the upper arm); Rhowarr rig provisional.
- Fill plates (stage "rig", seed 85001, Qwen 2.1 Turbo edit on :8189): Aero turnaround armless (bare) and armless wearing tunic s82001.
  Used ONLY inside the arm region to fill torso uncovered by a swinging arm. Originals untouched.
- Walk: `scripts/pd_walk.py` (inverse linear-blend skinning, layered far arm / far leg / torso / near leg / near arm; auto ground contact).
  Frame 0 = bind = standing pose (mean abs diff vs approved base 1.8/255). Frames 1-8 = in-place walk, profileL, facing screen-left.
- Gear in motion: tunic s82001 skinned (bodice pelvis, skirt pelvis+thighs, sleeves arm chain, cuff ends at wrist); belt strap rigid to pelvis;
  clip/holster pasted at scale 1.0 at transformed sockets (holster rigid rotation only). Per-frame joints/sockets/hardware: `rig/walk_aero/aero_walk_anchors.json`.
- Review: `pd_walk_sheets.py` -> MO1 review, MO2 hip zoom, preview loop + dressed loop (animated WebP), 8-frame sprite PNGs (bare/dressed/gear-only).
- Drive (private, owner-only verified): Genesis Art Review/motion-thin-slice (folder 1skqsN1Be3kdKDHEJR7bQJi3ny8aVFOBA).
- Known limits: profile only; far limbs = darkened near limbs; small stretch at sleeve cap/skirt hem; inherited hem skin fringe on tunic layer; buckle edge-on in profile.

## 2026-12-13 late: starter-outfit gear cut and Aero walk v2
- Owner feedback on the motion slice: "looking pretty good", but a slight limp. Fix: terminal-stance knee 5 -> 14 deg (pd_walk.py KNEE); the bob is now even across both halves of the stride.
- Cut all five starter outfits (concepts s84001/s84002) into z-ordered equip layers. Visible pixels come from the approved concept; hidden pixels come from one-item Qwen isolation fits (gear_iso/, seed 86001, 30 fits).
- The rig decides which pixels are hands or head. Each item also has an arm-band mask (layers drawn over the arm), a hide mask (base slivers, bare foot under boots) and an under-fill behind the arms. In the latest pass, only hand-worn items may cover the hands.
- Binding classes per item: legwear, torso_cloth, cloth_full, rigid, and rigid_seg (with bone maps). See gear/{ch}/bind_{ch}.json.
- Aero's v2 walk renders in the full starter outfit from the same per-frame bone matrices (rig/walk_aero_v2/aero_walk_v2_frames.json).
- Review: gear/review/GC_*.webp and rig/walk_aero_v2/WK2_*.webp, plus loops and sprites. Data zip: gear/starter-gear-cut.zip.
- Known limits:
  - Hand halo and edge fragments at the cuff.
  - Blurred under-fill on the tunic back when the arm swings back.
  - Neck seam patch.
  - Orange strip on Rassira's leg.
  - Concept faces are not used; the base faces are kept.
- Nothing was committed. Uploaded only to the private Drive.
- Drive (private, owner only): Genesis Art Review/starter-gear-cut, folder 1rHI8GYwUMbCC5svlnqoQULmr3QZwMMHE. It holds 5 GC sheets, WK2, 2 loops, the starter sprites and the zip (zip id 1sFpSdp9N6DD48kkEzFfeDcAkQ7peeqMV).

## 2026-12-13 late: cross-character fitment test (programmatic, no generation)
- New `pd_fit.py` moves cut items between characters using both rigs and both silhouettes, in GW1 (cm-true). Outputs go to `fit/{src}_on_{tgt}/`.
  - Cloth items are fitted: bone-length ratio along each bone, local half-width ratio across it, and loose cloth keeps its overhang in cm.
  - Rigid items are placed as made, at scale 1.0 on their bone.
  - Sleeves follow the target's own arm.
- Swaps tested: Varon's set on Aero, Aero's on Varon, Rassira's on the Togruta, the Togruta's on Rassira. Hair is not swapped.
  - Togruta montrals and lekku are always drawn over clothing.
  - Rassira's sensory band (s82001) stays on her head.
- Diagnostics flag poke, float, hole and unseen pixels, plus stretch maps. Verdicts are visual judgement, recorded in `scripts/pd_fit_verdicts.json`.
- Results:
  - Fits: boots (all four), Rassira's bracers, the Togruta's skirt.
  - Breaks: Varon's chest plate on Aero, Aero's belt on Varon, and the Togruta's hip chain on Rassira. All three are rigid at real size and need sized variants.
  - Everything else fits with caveats, mostly from gaps in the source cuts: trouser and legging tops hidden under the tunic or skirt; the cape back hidden by Rassira's hair; patches hidden by the lekku.
- Detached stray cut fragments under 3% of a cloth item are dropped before fitting (pixel counts are in the reports).
- Aero's walk v2 was tested wearing Varon's fitted set (`rig/walk_aero_fit/`). `pd_gear_walk.py` gained the `WALK_BIND` and `WALK_TAG` env options; its default output is unchanged.
- Review files: `fit/review/FT0` (parts index) and `FT_*`, plus `rig/walk_aero_fit/WK3`. Data zip: `fit/cross-fit-test.zip`.
- Drive (private, owner only): Genesis Art Review/cross-fit-test, folder 1kPJagNdfZXqB78HJbRegVMWOJOpZgm8r (FT0 + four FT sheets, WK3, compare loop, sprites, zip 1V6BUgta-8h6PCEW0dcXi2CgyaiAS1FGp).

## 2026-12-13 late: independent-gear test (owner: "random armor sets independent of the characters... Run that test")
- Method: `pd_indep_gen.py` made a featureless grey mannequin from the approved Aero base turnaround (Qwen edit, seed 87000; silhouette overlap with Aero 0.98 in every view, so Aero's rig and registration carry over). Four pieces were then each drawn alone on the mannequin (seed 87001): jacket, chest plate, gloves, helmet. A text-only "no person" jacket control also worked (a ghost-mannequin product shot), but it has no body or registration, so it was recorded, not fitted.
- `pd_indep_fit.py` cuts each piece (piece minus bare mannequin) and fits it by code onto Aero, Varon, Rassira, the Togruta and Rhowarr. Jacket and gloves are fitted cloth (pd_fit). Chest plate and helmet are rigid at real size with manufactured sizes S 0.82 / M 1.00 / L 1.15 / XL 1.45, picked from measured silhouette width. Lekku and montrals are drawn on top, and Rassira's band stays on top. Overlaps are measured, not forced.
- Verdicts (`scripts/pd_indep_verdicts.json`), 20 fits: 9 fit, 8 fit with caveats, 0 break, 3 incompatible:
  - Togruta helmet: incompatible (montrals).
  - Rhowarr helmet: incompatible (crest).
  - Rhowarr gloves: incompatible (claws through the fingertips).
- Caveats:
  - Rigid shoulder guards float on sloped shoulders (Varon, Rhowarr).
  - XL is at Rhowarr's limit.
  - The jacket is stretched up to 2.4x on Rhowarr.
  - Skin shows at Varon's shoulder tops.
  - The brim sits where Rassira's band is.
- Compared with the cross-fit test (6 fit / 10 caveats / 3 break), none of the cut-outfit failures appear: no hidden-area holes, no baked skin or tattoos, no stray fragments.
- The Aero walk with the independent set (`rig/walk_aero_indep/`, WK4): all four pieces ride the skeleton in all frames.
- Review files: `indep/review/IG0`, `IG1`, `IG_{jacket,chestplate,gloves,helmet}`; WK4, compare loop and sprites. Data zip: `indep/independent-gear-test.zip` (sha256 7a7cc098...0206; it has no review sheets). Hashes are appended to HASHES_PAPERDOLL.txt.
- Drive (private, owner only; checked: owner-only permission, no link-shared files): Genesis Art Review/independent-gear-test, folder 11tyRCFW66M6c1I6_tlu8Ygu9W1wvQMs8. It holds IG0, IG1, the four IG piece sheets, WK4, the compare loop, sprites and the core zip (1HJX-DPos7BNdg1D-LLq4NxusmRfHGQO0, sha256 67a826dc...2772; cut layers, reports, binds, scripts). The full 45 MB zip is over the connector's upload limit, so it stays local only.

## Round 3 -- asset library, batch 1: weapons (2026-12-14 UTC)
- Owner order: asset library for the ChatGPT-built creator (weapons -> slings/holsters/gauntlets/kits -> Rassira high-fantasy gowns -> icons for everything -> sex/species tags). Animations on hold.
- scripts/pd_assets.py: text-to-image (Qwen-Image 2.1 Turbo, :8189, no reference conditioning) of single original props on flat pale grey; border flood-fill cut -> transparent PNG + lossless WebP; 256 px square icon (WebP + PNG); manifest_weapons.json with sex/species tags, hands, approx length cm and gw1_scale (art scale only, no gameplay stats).
- 38 generated items: 6 blaster pistols, 6 rifles, 4 heavy, 8 lightsaber hilts, 5 vibro-blades, Rassira bow + quiver (tagged female / character rassira), 7 melee/staffs. Lightsaber blades are 6 procedural colour layers (any hilt, emitter = right end), plus ignited review previews.
- Re-rolls after visual review: bp06 (read as a real-world pistol), ls02 (read as a flintlock). "Beskar-style" renamed "Forged war hammer" (no canon names). Earlier seeds kept on disk.
- style-refs-gear holds ref01-ref15 only; no dress refs present as of 04:31 UTC.
- Weapons uploaded: Drive round3-1-asset-library-weapons (1EQGeMbGVjQ76ghU_kZIWab264-p3WJTj), owner-only verified.

## Round 3 -- batch 2: carry gear + equipment kits (2026-12-14 UTC)
- 50 stand-alone items (pd_assets.py, catalog K):
  - slings, bandoliers, kit belt, holsters, a saber clip and a back scabbard;
  - 5 gauntlets/bracers (species_exclude rhowarr, who needs a claw variant);
  - packs and pouches, medical, tools, comms/data/sensors;
  - survival and scene props (binders, credits, power cells, grenades, cards, rope).
- 11 items re-rolled with a weapon-free gear style after stray blasters leaked into kit renders. The cards and credits were reworded to avoid Earth suits and banknotes.
- Drive: round3-2-asset-library-gear-kits (1lAvvtAZAaMwqxPQvqDOwFgMBbNIgZzXE), owner-only verified. The first two cutout zips were over the connector's size limit; they were deleted before upload and re-split into 4 parts.

## Round 3 -- batch 3: Rassira high-fantasy gowns (2026-12-14 UTC)
- No dress refs were found in style-refs-gear or anywhere in Genesis Art Review. The 12 original gowns follow the written brief only and can be re-matched if refs are added.
- Pipeline:
  - pd_sets_sw.GOWNS, pd_sets_gen SETS_V=gowns, stage setsg, seeds 89801-89812.
  - Prompt: luxurious dark femme-fatale high fantasy, replacing "worn frontier".
  - Fitted ONLY to female characters (FIT_CHARS=rassira,togruta). Togruta use the montral head variant; Rhowarr variants are skipped (GEN_SKIP_SP).
- Fit fixes (env-gated, so earlier sets are unchanged):
  - GROUND_CLEAN drops the generator's pale floor line under hems and shoes.
  - SLIPPER_HIDE limits the footwear hide mask to the shoe silhouette, so the bare shin above low slippers is no longer cut out.
- The black band over Rassira's eyes in composites is her own equipment band layer (band_rassira_s82001), not a gown defect.
- Caveats:
  - g10 profile view has small detached hem fragments.
  - g08's jet comb became a black montral sheath on the Togruta.
  - Togruta problem maps show the usual lekku/arm overlap.
  - The sheet header text still says "all five" (template wording); only 2 characters were fitted.
- Drive: round3-3-rassira-high-fantasy-gowns (1Nt38QJzAYRarNsbjl6niRi4L8ojK-oH-), owner-only verified.

## Round 3 -- batch 4: icons for everything + sex/species tag manifest (2026-12-14 UTC)
- pd_icons_lib.py makes a 256 px transparent icon (WebP + PNG) for every set piece and species variant (496), every gown piece (72) and every hairstyle (40). Weapon and gear icons come from pd_assets.
- The icon pass strips the thin floor line; fitted layers are untouched. hf17's icon comes from its rear view because its front and profile cuts are empty.
- assets/library/library_manifest.json + README_library.md hold the roster, rules, and tags (sex, sex_strict, species, species_exclude), plus eligible_characters and fitted_layers_for per piece.
- sex_strict is true for every gown piece and for round-2 female-set pieces that are dresses, gowns, skirts, sheer veils, corsets, girdles or heels (17). A male set is never forced female.
- Verified: zero sex-strict pieces are eligible for Aero, Varon or Rhowarr.
- Drive: round3-4-library-icons-and-tag-manifest (1pydLnHbcT4nHJE1Mo-4-3Duvpje4bMCs), owner-only verified.
- The whole-tree visibility check on Genesis Art Review came back empty (pass).
- Animations stay on hold. ComfyUI :8189 was restarted at about 04:31 UTC (background, 2 h limit). Production :8188 was not touched.

## Round 3 -- phone studio + owner-requested GitHub push (2026-12-14 UTC)
- Relayed owner requests (Austin's own words, via his other session):
  - a combined phone studio;
  - "just commit it to the public Genesis Dev ... I'll set it private tomorrow".
- Phone studio: scripts/pd_mobile_studio.py -> assets/mobile/OPEN_ME_genesis-studio-phone.html (4.6 MB, single self-contained file, offline).
  - Contents: 62 outfits x 3 views on eligible characters (sets containing dresses are hidden for male characters), 40 hairstyles, 8 expressions x 5 characters, 94 weapon/gear icons with tags.
  - Drive: round3-5-PHONE-STUDIO-open-OPEN_ME (1YSB62u7Gc21YygsKb7Xd2rQDxXhgs7Zq), with a README. Owner-only verified.
- GitHub push target:
  - repo: AustinFnFordham/Genesis-Protocol-Dev (remote "dev");
  - new orphan branch: art/visual-forge-asset-library-r3, 4 commits, head 058c387;
  - pushed from a separate worktree E:/StarWars_artpush. No merge, no deploy, main working tree untouched.
- What was pushed: 26,157 files / about 1.1 GB, selected by scripts/pd_push_select.py --no-raw.
- Excluded: Rowan's Rhowarr originals and every image depicting Rhowarr (only bare garment layers fitted to his rig remain), ref01-ref15 and all JPEGs, refs/, anatomy-reference/, raw setsw/setsg sheets, diagnostics.

## 2026-12-14 06:10Z — Round 3 action animations (owner request relayed 05:35Z: "attack animations per character")
Script: scripts/pd_attack.py (self-contained; reuses the approved walk conventions from pd_walk.py, but arms and legs are
**rigid pieces** cut perpendicular to the bones (no blended seams; the blended version sheared at elbow/knee angles >60°).
Space GW1 profileL (facing screen-left), floorY 984, 3.6 px/cm, 12 fps, rigs rig/rig_<ch>.json untouched.
Arm zone = base arm occluder ∪ outfit armbands, clipped to a 30 px capsule around shoulder–elbow–wrist–hand and to the
front of the upper-arm back line (no cape/back panels). Torso behind the arm = Qwen-Image edit "remove the near arm"
(animplates/, seed 91000), trusted only inside the arm zone. Far arm/leg = near pixels on the far skeleton, darkened.
Props are rigid sprites at true scale from the round-3 library; blade, bow string, arrow, flash, bolt, mic stand procedural.
| character | outfit | action | frames |
|---|---|---|---|
| aero | sw_m23_noble_duelist | Makashi (Form II) two-cut: guard, gather, descending diagonal with lunge, wrist turn, rising riposte, recover (ls02 hilt, blue blade). Off hand hidden on far side. | 25 |
| varon | sw_m07_rebel_commando | low ready, drop to kneel, shoulder br01 carbine, three shots (flash + bolt, recoil), hold | 27 |
| rassira | g12_dusk_huntress | raise bow (bw01), nock, draw to jaw anchor, hold, loose, string snap, settle (baked string erased, string procedural) | 26 |
| togruta | sw_f16_cantina_singer | singing at a procedural stage mic; sway; reach-out gesture; mouth from approved expression layers ex01/ex06/ex03/ex08 | 25 |
| rhowarr | sw_m20_cantina_brawler | shadow boxing: guard, jab, jab, cross, hook, duck, guard | 25 |
Outputs: anim/<ch>_<action>/ (frames RGBA, .webp loop, _sheet.png/.webp, _anchors.json with joints + prop sockets per frame).
Drive: Genesis Art Review/round3-6-action-animations-OPEN_ME (owner-only verified). GitHub art branch: all except Rhowarr.
Known caveats: far arm is a darkened copy of the near arm (same as walk); Rhowarr punches are limited by rig arm length;
small floor-stroke specks remain under Rhowarr's boots in some frames; Rassira's draw hand sits behind her head (far side).
