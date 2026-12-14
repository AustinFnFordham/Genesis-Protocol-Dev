# Genesis paper-doll system: slot, layer and pose spec (revision 2, 2026-12-13)

> Revision 2 adds sections 6-14 (owner review of 2026-12-13 + equipment set 1). Revision 1 is preserved unchanged as
> `PAPERDOLL_SPEC_r1_2026-12-13.md`. Earlier sections are kept as written; where revision 2 supersedes them it says so.

This is the owner direction, recorded on 2026-12-13. It was relayed from another session and is quoted in part:
> "apply the eye fix and wireframe a standard base pose for all 5 characters and set up the paper doll asset layers …
> all 5 base characters, interchangeable hair between all 5 (species dependent), interchangeable clothes (gender/species
> dependent) … a minimum of 10 action pose wireframes that we can make consistent with every character going forward and
> then I am going to make sprite sheets. The most important part is armor that can fit any character and look cohesive,
> hair that can fit any character and look cohesive, and a consistent character generation. But remember no baked on
> clothes/hair except underwear. I like s74003 for Rassira."
> The reference points are POE2, Baldur's Gate and similar games with many equipment slots.

**Status:** DRAFT for owner review. No game data, schemas or equipment definitions are touched. This is an art-pipeline
spec only.

## 1. Characters and body types

**Why body types:** gear has to "fit any character". As in BG3 and POE2, each item is drawn once per body type and pose,
not once per character. Each character then maps onto their body type with a small per-character fit (scale, offsets),
using the landmark file (`fitting-points.json`, extended to every pose).

| Character | Species | Sex | Body type | Head class | Height note | Base notes |
|---|---|---|---|---|---|---|
| Aero | Echani | M | **BT-M** standard male | H-HUMAN | ~178 cm | pale skin; hair is a layer |
| Varon Narik | Chiss | M | **BT-M** standard male | H-HUMAN | 183 cm (record) | steel-blue skin, red eyes, cheek mark on base |
| Rassira | Miraluka (Dathomiri-trained) | F | **BT-F** standard female | H-HUMAN (eyeless) | 160 cm | bronze skin, claw-stripe markings on base; **no visible eyes** (base is eyeless; band is a layer) |
| Togruta entertainer (provisional) | Togruta | F | **BT-F** standard female | H-TOGRUTA | ~168 cm | montrals and lekku are ANATOMY on the base, never hair |
| Rhowarr | Large reptilian | M | **BT-L** large/heavy | H-REPTILE | ~205 cm, heavy | crimson scales, glowing markings on base, clawed hands and feet; Main_POC_REFS originals decide his identity and are untouched |

**Fitting gear across heights in a body type:** height differs within a body type (Rassira 160 vs Togruta 168).
Characters are drawn to a shared body-type frame, then scaled uniformly at runtime by `heightScale`. This keeps every item
in a body type registered to the same joints. Exaggerated body differences inside a body type, such as Rassira's
curvier build, are handled by fit variants: `BT-F/curvy` and `BT-F/slim`. Clothes that fit both get one drawing.

**Gender and species limits:**
- Clothes declare `bodyTypes: [BT-F, BT-M, BT-L]`.
- Headgear declares `headClasses: [...]`.
- Footwear declares `feet: [plantigrade, clawed]`.
- An item with no variant for a body type is simply not equippable on it.

## 2. Layers

**Rules**
- **Nothing is baked into the base except underwear.** Each base is: bald body, plain charcoal underwear, barefoot, and
  species anatomy. That covers markings, Togruta montrals and lekku, Rhowarr's scales, crest spikes and claws, and
  Rassira's smooth eyeless eye region.
- Every layer is a separate transparent RGBA image at the pose frame size, registered to the same frame and floor line.
- Items that wrap the body have a **back** part (drawn behind the body) and a **front** part. Wrapping items are
  long hair, capes, robes, slings, hoods and lekku-safe headgear.

### 2.1 Render order (back to front)

| z | Layer | Notes |
|---|---|---|
| 00 | `fx_back` | aura or back glow (optional) |
| 05 | `robe_back` / `cape_back` | back half of robe, cape or hood |
| 08 | `sling_back` | weapon on back, strap behind |
| 10 | `hair_back` | long hair behind the shoulders |
| 15 | `helmet_back` / `hat_back` | brim or back of hood |
| 20 | **`base_body`** | bald body + underwear + anatomy (locked) |
| 22 | `face_expression` | per-character expression overlay (eyes/brows/mouth region only) |
| 25 | `under_armor` | bodysuit or undersuit (skin-tight) |
| 30 | `bottoms` | trousers, skirts, shorts |
| 32 | `shoes` | boots, sandals, foot wraps |
| 35 | `tops` | shirts, tunics, bodices |
| 36 | `dresses` | one-piece; occupies tops and bottoms |
| 40 | `gloves` | |
| 45 | `over_armor` | plates, breastplate, pauldrons, greaves (may be split chest/arms/legs later) |
| 50 | `robes` (front) | robe or cloak front half |
| 55 | `belts` | |
| 56 | `holsters` | on belt or thigh |
| 57 | `clips` | belt clips, saber hooks, pouches |
| 58 | `sling_front` | strap across chest |
| 60 | `accessories` | jewelry, talismans, Rassira's sensory band, scarves, veils |
| 65 | `hair_front` | fringe and side locks |
| 70 | `hats` | |
| 72 | `helmets` | |
| 90 | `fx_front` | glow or held-weapon FX (optional) |

### 2.2 Slot list (owner's list)

Hair; facial expressions; tops; bottoms; robes; shoes; gloves; under armor; over armor; dresses; slings; holsters; belts;
clips; accessories; hats; helmets.

Two slots are supporting additions, not new gear categories:
- `weapon_main` and `weapon_off`: held items, needed for action poses.
- `band` (Rassira): a fixed accessory sub-slot.

### 2.3 Occlusion and conflict rules

- `dresses` blocks `tops` and `bottoms`.
- `helmets` hides `hair_front` and `hair_back` (or swaps in a `hair_helmet` variant if a hair item provides one) and
  blocks `hats`.
- `hats` swaps hair to its `hat` variant (flattened crown) where provided. Otherwise the hair stays and the hat sits on top.
- `over_armor` (chest) may hide `slings` straps (sling front drawn above armor when equipped together, z 58 > 45 already).
- `robes` with the `hooded` flag blocks `hats` and `helmets`.
- **Head classes**
  - H-TOGRUTA: helmets and hats need a montral variant with openings or a sculpted shell. Lekku are never covered by hair.
  - H-REPTILE: needs snout and crest variants. Rhowarr's hair slot is empty by default.
- **Feet:** `clawed` feet (Rhowarr) can only wear `shoes` items that have a clawed variant (open-toe wraps, claw
  guards).
- **Hair compatibility:** all hair is drawn for **H-HUMAN** heads, so Aero, Varon and Rassira can share any hairstyle in
  either body type. Each hairstyle is drawn once per body type for neck and shoulder fall. Togruta and Rhowarr have no
  hair slot; head wraps and headdresses for them go under `accessories` or `hats`.

### 2.5 Species anatomy layers and species base sets

These are owner decisions, relayed 2026-12-13. The owner's words:
> "the anatomy for those species like the lakku … we'll have to generate Lekku that fits as a layer on the paper doll and
> then for Rhowarr and Wookies or just non humanoid characters we will just have to make a species specific set of base
> assets."

**Lekku and montrals**
- They become a **species anatomy layer** (`species_head`). They are never part of the hair slot and are never baked
  into the shared base.
- The layer is split into front and back parts, as long hair is:
  - `species_head_back`, z 12: the rear lekku behind the shoulders.
  - `species_head_front`, z 66: montrals and front lekku over the shoulders, above `hair_front`.
- Any humanoid base of the matching species and body type can wear it.
- Helmets and hats need montral or lekku variants (head class H-TOGRUTA, Twi'lek and others).

**Non-humanoids:** Rhowarr, Wookiees and similar get their own species-specific base sets, outside the shared BT-F and
BT-M bodies:
- their own body type, e.g. BT-L/reptile or BT-L/wookiee;
- their own pose renders and their own gear variants.

Shared gear applies to them only where an item ships a variant for that species body type.

**Community LoRA policy** (owner cleared on 2026-12-13): a community species LoRA may be used only if it **keeps the
Genesis art style**, judged strictly against the approved Aero and Varon look. The licence must be checked before any
download.

### 2.4 Facial expressions (per character, not shared)

Faces are identity, so expressions are per character overlays, limited to the face region and drawn on the bald head:
`neutral`, `focused`, `smirk`, `smile`, `angry_shout`, `pain`, `surprised`, `concentrating` (Force or casting).

Rassira's expressions are carried by brow and mouth only. The eye region stays smooth and eyeless, and the band layer sits
over it.

## 3. Poses

**Coordinate frame:** every pose is a **3D joint skeleton** (OpenPose-18 joints plus toes), held per body type in
`paperdoll/poses/poses.json`. A 3D skeleton can be drawn from any view: front, profile or 3/4. This gives the same pose,
camera and scale for every character, which keeps sprites consistent.

**Sprite camera (proposal):** 3/4 view, character facing screen-left, 30° yaw, orthographic, same floor line. Front and
profile are also rendered for the base pose.

**Frame:** each pose has its own canvas, 768×900, floor at y=864, with a shared pixel-per-cm scale across all characters.
Action poses need more width than the 480 px base frame.

### Pose library v0.2

The owner sent pose references on 2026-12-13: lightsaber forms I–VII, blaster and rifle sketches, an archer sheet, a
staff sheet, a dynamic-pose sheet and a layered Jedi concept. The library now has 23 action poses plus the base.

Each pose is a deterministic 3D skeleton, defined in `scripts/pd_poses.py`.
- Two-hand grips use a 2-bone IK that puts both hands on the weapon grip.
- Weapons are drawn **only** on the review wireframes (`*_wire.png`), because weapons are their own `weapon_main` and
  `weapon_off` layers.
- The generation mannequins (`*_mannequin.png`) have empty gripping hands.
- v0.1 (P01–P12) is kept in `poses_v01/` and `scripts/pd_poses_v01.py`.

| Group | ID | Pose |
|---|---|---|
| base | P00_base | neutral stand (front / left profile / rear / 3/4) |
| movement | M01_idle, M02_walk, M03_run, M04_leap, M05_sneak, M06_kneel_cover, M07_hit_react | combat idle, walk, sprint, leap, stealth crouch, kneel/cover, stagger |
| blaster | B01_pistol, B02_dual_pistols, B03_rifle, B04_run_and_shoot | one-hand pistol, dual pistols, shouldered rifle, advancing fire |
| lightsaber | S1_shii_cho … S7_juyo_vaapad (label corrected in §10.3: Form VII **Juyo**) | Form I high vertical guard · II one-hand fencing extension · III compact defensive guard · IV aerial leap strike · V/Shien–Djem So high power guard · VI balanced low extension, open off-hand · VII aggressive lunge thrust |
| Force | F01_force_push, F02_channel | push, two-hand channel/cast |
| melee/ranged | U01_punch, U02_staff_guard, U03_bow_draw | cross, spread-grip staff guard, full bow draw (Rassira's energy bow) |

**Sprite camera:** 3/4 view (`q34`), turned 55° toward screen-left, orthographic.

## 4. Generation pipeline (proposal)

1. **Pose wireframes** (procedural, deterministic). Each pose is drawn per body type as:
   - a construction mannequin wireframe for review;
   - an OpenPose-format control map for the generator.
2. **Bases per pose.** Generate each character in each pose (bald, underwear, barefoot) with the pose control map. A
   Qwen ControlNet is used if available; otherwise a reference/edit model.
3. **Gear.** Draw each gear item on the body-type mannequin per pose with the same control map. Cut it out to a
   transparent layer with a mask, then check it against every character of that body type.
4. **Identity.**
   - The per-character text anchors stay fixed: species anchor sentence, skin, markings.
   - Owner-picked seeds are noted:
     - Rassira: **s74003** (VFR2 design stage).
   - **Recommended later:** small per-character identity LoRAs trained on owner-approved original art. Needs approval.

## 4b. Findings so far (2026-12-13)

- **References:** Qwen-Image 2.1 Turbo accepts reference images in `TextEncodeQwenImage21`. That gives identity
  carry-over, layout control and localized edits from one model, with no LoRA and no downloads.
- **Bases:**
  - Each base uses refs = [identity image, P00 mannequin layout] at 1536×960. All 5 characters follow the
    front/profile/rear layout.
  - Togruta montrals and lekku work once the provisional Togruta base is the reference.
  - Rhowarr keeps his identity, tattoos included, from the Main_POC_REFS original, which is read only.
- **Scale:** Qwen fills the frame whatever the mannequin's scale. A deterministic normalisation pass to the true height
  (3.6 px/cm, floor 984) is still TODO.
- **Action poses:** use **edit mode with the mannequin as image 1** and the base as image 2. With the base as image 1,
  the figure mostly stands still. OpenPose maps produce artefacts.
- **Women's underwear:** two owner-requested variants from their 4×4 grid, made as localized edits of the bases:
  - `uw3a`: row 3 col а, an asymmetric high-neck lace-up bodysuit.
  - `uw2g`: row 2 col г ("2R"), a strappy two-piece with a thigh strap.
  - The default charcoal sports bra and boy-shorts stay as a third option. The owner picks one.
- **Underwear caution:** whichever is chosen is the only baked layer and sits under every outfit. Strappy or asymmetric
  shapes can show through gaps in sheer or open garments. Tops and dresses should be drawn opaque over it.

## 5. Rassira eye rule fix

- The base head is always eyeless: smooth skin over the eye region.
- The band is an `accessories/band` layer.
- Any eye that a generator paints is removed by a localized edit inside an eye-region mask only, followed by a check in
  front, profile and rear views.


---

# Revision 2 (2026-12-13): owner review decisions + equipment set 1

## 6. Provisional bases and per-character checks

| Character | Selected P00 base | Status | Open checks (owner/Rowan) |
|---|---|---|---|
| Aero | s77003 | provisional | hips/knees/hands: OK at sheet scale; no defect found that blocks fitting |
| Varon | s77002 | provisional | shoulders/hands OK; no extra muscularity added by any fit (fits never touch outside-mask pixels) |
| Rassira | s77002 | provisional | **exact permanent marking map not yet established** (see §7); Miraluka eye region: candidates in `identity_fix/` (s80002 smoothest, faint lid line remains), not adopted |
| Togruta | s77001 | provisional | montrals, lekku, markings locked as anatomy; no human hair generated beneath them (hair item = incompatible) |
| Rhowarr | s77001 | provisional, **Rowan's final approval** | lettering preserved untouched. **Discrepancy flagged: the original reads "BATLE"; the owner's text says "BATTLE". Not altered.** Invented rear markings: removal candidates `identity_fix/…rearclean_s80001/2` (not adopted, no new rear markings invented) |

Rules kept: every alternative seed and every original is preserved; views of one turnaround are never mixed across seeds;
identity fixes are separate derivatives (never overwrite the selected base).

## 7. Appearance channels (architecture)
Channels, back to front, each a separate layer/asset: **anatomy** (base body, species parts: montrals/lekku, crest, claws) →
**pigmentation** (skin colour fields) → **permanent tattoos/markings** → **emissive** (glows, e.g. Rhowarr's molten lines) →
**removable accessories** (sensory band, jewellery) → **clothing/armour** (slots, §2).
- Markings are authored ONCE per character per view and are never regenerated per pose. Pose frames must reproject the
  marking channel (future work), not re-invent it.
- v0 extraction (`channels/`, sheet PE1) is a colour-rule diagnostic, not the authoritative map. Findings: Rassira's
  markings differ between front/profile/rear (rear sparse) → an owner-approved exact map is required before any pose work;
  Varon's mark correctly absent at rear; Rhowarr rear contains invented marks (see §6).

## 8. Registration and coordinate systems
- **GW1** (versioned profile, `registration/registration_profile_GW1.json`): 1024×1024, floorY 984, 3.6 px/cm, originX 512.
  Subject to verification; not a silent replacement of any earlier contract.
- **LF0** (legacy): 480×900, floorY 864; mapped per character from the existing fitting-points.json (approximate head-top).
  GW1→LF0 transforms are stored per view. LF0 remains valid for the legacy fitting bases; nothing was rewritten.
- Coordinate spaces, kept distinct: **physical** (cm, body frame X = character's anatomical left, Y = down, Z = forward) →
  **character-local** (per-character panel px of the generated turnaround) → **shared world** (GW1) → **normalized sheet**
  (0-1 within a sheet cell) → **sprite** (final frame px; not defined yet).
- One scale per turnaround (from the front view) so views stay consistent.
- Heights: Aero 178 (inferred), Varon 183 (fitting notes: six feet), Rassira 160 (R0 brief), Togruta 168 cranial (species
  range 5-6 ft; **total incl. montrals 178.8 cm**, registration uses cranial height), Rhowarr 205 (estimate). Owner to confirm.

## 9. Foundation garments (decision)
- **2R** = initial aesthetic foundation; its thigh strap is a separate optional accessory (independent item).
- Default athletic set kept for diagnostics; **3A** kept as a wardrobe option. No foundation is mandatory.
- Switching foundations never alters proportions (mask-local edits; outside-mask pixels bit-identical to the base).

## 10. Pose guides vs production frames
### 10.1 Status
The 23 pose guides and the 115 generated frames (`actions_v3`, eye-fixed Rassira in `eyefix/`) are **reference studies,
not production sprite frames**. They are kept, not regenerated.
### 10.2 Contamination record (visual audit at sheet resolution, PD6 sheets)
| Type | Frames |
|---|---|
| Hair appeared on bald bases | Aero M04_leap (silver hair); Varon M04_leap, M06_kneel_cover (dark spiky hair) |
| Weapon baked into body | Rhowarr B01_pistol (pistol) |
| Marking drift | Rassira: stripe density/placement varies frame to frame (e.g. M03, M05, B04, S7 heavier) |
| Miraluka eye defects | Rassira: eyes reappeared in raw frames; all 23 corrected in `eyefix/` (raw frames kept) |
| Appendage changes | none obvious at sheet scale (Togruta montrals/lekku present in all frames); Rhowarr lettering not legible at sheet scale → **not verified** |
| Pose adherence | weapon/lightsaber guides (B02-B04, S1, S3, S5, S6, U02, U03) mostly collapsed into generic guarded/crossed-arm poses; weapon-free mannequins are not enough to drive weapon poses |
### 10.3 Lightsaber terminology (High Republic)
- Pose `S7_juyo_vaapad` is relabelled **Form VII: Juyo**. Vaapad is a later Juyo variant associated with Mace Windu,
  i.e. after the High Republic era; Juyo and Vaapad are not interchangeable. The file/pose id is kept for continuity.
- Forms I-VI (Shii-Cho, Makashi, Soresu, Ataru, Shien/Djem So, Niman) are used as stance archetypes only.
  Owner/lore review still requested for era-specific details.
### 10.4 Semantic poses vs temporal animation
A **semantic pose** (e.g. "Soresu guard") is a single key state used for equipment validation and sheets. **Temporal
animation** (an N-frame cycle) needs per-frame consistency of identity, markings, equipment and fitting, which the current
pre-generated approach does not guarantee. The motion investigation and the 8-frame Aero proof stay **P2**, after equipment.

## 11. Equipment architecture
### 11.1 Separation of concerns (addendum)
Per item: **artwork** (lossless PNG; WebP derivatives allowed later) | **fitting geometry** (SVG: rings, anchors,
coverage regions, sockets) | **metadata** (JSON: components, materials, behaviours, fitting strategy per character,
compatibility). Sources (masters) and derivatives (fits/layers) are separately identifiable; SHA-256 recorded.
### 11.2 Material behaviours
fabric = regional (character-conditioned fits) · leather = limited (strap length adapts, width fixed) · straps = adjust
length · buckles/hardware = keep geometry (translate/rotate only) · rigid armour = translate/rotate + discrete size variants.
### 11.3 Fitting strategies (per item × character)
exact · adjustable · regional · character-specific · size variant · species incompatible · missing art. Shown in sheets as
coloured status tiles.
### 11.4 Assemblies, sockets, nesting
Belt = strap + buckle + clip sockets + holster sockets. Clips and holster are independent child items attached to belt
sockets; unequipping the parent cascades. Sockets are defined on the fitted geometry (ring angle θ; 0 = front centre,
+90 = character's left).
### 11.5 Occlusion and coverage
Coverage mask per item per view (alpha of the fitted layer). Anatomy occluders: arms (Qwen-painted mask per base,
`occluders/arms_*`), Togruta montrals/lekku (`occluders/lekku_togruta`) — species anatomy stays in front of garments.
Back-facing hardware draws behind the body. Clearance per size variant (fur/scale volume for Rhowarr: 1.6 cm).
### 11.6 Species rules applied in set 1
Togruta headwear/hair must accommodate montrals and lekku (hair = incompatible). Rhowarr: claw-compatible footwear and
gauntlets and large-body gear are species-specific sets (boots = incompatible; tunic = missing art; belt = size L;
pauldron = size L).

## 12. Equipment set 1 (P0) results — sheets EQ0-EQ7
| Item | Strategy | Aero | Varon | Rassira | Togruta | Rhowarr |
|---|---|---|---|---|---|---|
| Jedi-style tunic (2 design candidates s82001/s82002) | pre-generated character-conditioned fit | fit | fit | fit | fit (lekku in front) | missing art |
| Practical boots | pre-generated fit | fit | fit | fit | fit | incompatible (claws) |
| Adjustable belt + buckle | **programmatic** waist-ring fit | M 84 cm | M 91 cm | M 82 cm | M 83 cm | **L 130 cm** |
| Belt clips ×2 (independent) | programmatic, belt sockets | ✓ | ✓ | ✓ | ✓ | ✓ |
| Holster (independent) | programmatic, belt socket | ✓ | ✓ | ✓ | ✓ | ✓ |
| Rigid pauldron (left) | **programmatic** rigid attach + size variants | M | M | S | S | L |
| Humanoid hairstyle (Aero's) | pre-generated fit | fit | cross-test fit | cross-test fit | incompatible | incompatible |
| Sensory band | character-specific | — | — | fit | — | — |

Belt over tunic: the same belt re-measured over the clothed silhouette (Aero 84→94 cm, Rassira 82→94 cm; hardware unchanged).
Equip/unequip: removing everything restores the base pixel-exactly (checked per character; EQ3/EQ7).

## 13. Capability status (do not over-read the sheets)
- **Implemented:** waist-ring belt fitting with arc-length strap; rigid fixed-size hardware; nested sockets; view-dependent
  occlusion; size variants; layered re-fit over a garment; rigid pauldron attach with S/M/L; registration GW1/LF0;
  compatibility states; pixel-exact unequip.
- **Pre-generated (not dynamic deformation):** tunic, boots, hair, band — a common design master + character-conditioned
  Qwen fits, extracted to layers. Selecting these demonstrates nothing about deformation.
- **Not implemented:** programmatic cloth deformation; pose-driven fitting (all fits are P00 standing only); holster
  edge-on art (front/rear use compressed side art); pauldron rotation (translation + size only); Rhowarr tunic;
  claw-compatible footwear/gauntlets; marking reprojection into poses.
- **Known defects:** design masters drew people despite "ghost mannequin" wording (used only as references, cropped);
  occasional thin outline slivers at layer edges; Rassira hair cross-test fit redrew her eyes in the raw fit (the layer
  excludes the face, so the composite keeps the base eye region).

## 14. Next (awaiting owner review — no work started)
P1: starter outfits per character from set 1; choose tunic design (s82001 tabard vs s82002 wrap); approve/reject identity-fix
candidates; Rassira marking map; Rowan on Rhowarr lettering/rear. P2: motion investigation, 8-frame Aero proof.
