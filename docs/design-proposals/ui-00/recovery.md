# Historical design recovery

## What carries forward

Keep the device as the frame of reference. The earliest diegetic work gives the table a coherent fiction through the holotable, actor dossiers and projection surfaces. The later narrative Datapad proves that continuity can come from carrying the scene’s door, speaker or object through an encounter cut. Equipment work demonstrates how independent art layers can register against known anchors and swap independently of identity or state.

| Recovered principle | Keep, revise, or revisit |
|---|---|
| Projected cyan, amber warnings, hexes and scanlines | Keep cyan as a recognizable projection signal. Reserve amber for an explicit warning or warm material cue with independent shape and label. Move scanlines and grid texture behind the focal object. Revisit dense hex chrome. |
| Turn lights, attention and fading emphasis | Keep one compact current-turn cue in the relevant object. Put turn ownership on a distinct geometry, separate from focus, targeting, injury and class. Revisit legacy effects that pulse continuously or use merged color semantics. |
| Vendor diorama and spinning object | Retain one physical inspection object and vendor context. Default to still framing, with user-initiated rotation and a static multiside fallback. Full 3D shop scenery is a later performance hypothesis. |
| Progression as a place or ritual | Retain branch paths with meaningful themed habitats in detail. Preserve a readable branch graph at rest. Keep long environmental transitions for a single optional milestone beat. |
| Roll Theater and Crucible | Preserve physical anticipation and a distinct reveal moment for the supplied result. Inspect the source evidence after the reveal. The exact Crucible skin and roll/trace hierarchy remain unresolved. |
| Portal vs arena vs tactical vs novel | Retain Portal continuity, arena token size, tactical tools on demand, and the novel’s breathing room. Avoid showing all four visual densities at once. |
| Paper doll and visual inventory | Keep body/gear/lighting/foreground as separately registered plates, with controlled fallbacks. Revisit full miniature scale where readable iconography or a detached silhouette is clearer. |

## Recovered reference inventory

Git IDs identify the inspected source revisions. Local lab artifacts are working sources. Originals were inspected in place. The local December lab root below is `C:/Users/Austi/.codex/visualizations/2026/12/08/01a256a8-d39c-78a0-ba1b-a86cebe22e6e`. The connected repo is [Genesis-Protocol-Dev](https://github.com/AustinFnFordham/Genesis-Protocol-Dev).

| Reference | Provenance and status | Evidence for UI-00 |
|---|---|---|
| Diegetic UI architecture | [UI_ARCHITECTURE_v0.1.md](../../../UI_ARCHITECTURE_v0.1.md), first tracked at `0676551`. v0.1 architecture and QA mapping. | Field bindings, deterministic asset slots and a ComfyUI portrait hook. GOLD/WIP badges and prompt placeholders are QA evidence. |
| Holo theme | [theme.css](../../../app/genesis-os/src/theme.css), `0676551`. Legacy UI source. | #33E1FF cyan, amber, depth gradients, grids, scanlines, clipped hexes and luminous gauges. Contrast, size and glow usage need a fresh mobile pass. |
| Visual inventory and story overlay | [Contract 08](../../../Contracts/08_Visual_Inventory_System.md), [Contract 16](../../../Contracts/16_Tactical_Visual_Novel_System.md), `0676551`. Implementation plans. | Diorama character focal point, equipment inspection, portrait/emotion triggers, combat/narrative shared frame. |
| Progression and vendor | [Contract 14](../../../Contracts/14_Sub_Tree_Choice_System.md), [Contract 15](../../../Contracts/15_Holographic_Vendor_System.md), `0676551`. Implementation plans. | Choice-node environment, card reveals, themed inspection and projector-based vendor object. Full scenes and perpetually spinning items need re-evaluation in portrait. |
| Ender precedent | [The Ender Protocol README](../../../The-Ender-Protocol/README.md), [style](../../../The-Ender-Protocol/style_v2.css), [effects](../../../The-Ender-Protocol/enhanced_effects.css), `0676551`. Predecessor project. | World-themed tactical chrome and layered effects. Inspect styling only. Its terminal/admin motifs belong to its original context. |
| Desktop Genesis OS | [App UI source](../../../app/genesis-os/src), [mounted projection contract](../../../app/genesis-os/docs/architecture/UX_UI_ARCHITECTURE_CONTRACT.md), tracked `app/genesis-os/e2e/out/`. Active historical implementation and test captures. | Existing character, opening and ship views establish shell history. Root-level platform/master detail density calls for mobile recomposition. |
| Prior desktop acceptance | `E:/StarWars/_change_logs/PLAYER_ACTION_LANGUAGE_VISUAL_ACCEPTANCE.md`, `fb6f8a9`, UAT screenshots under `_uat/acceptance_screenshots`. Historical Player Release `5962b71`. | The prior reviewer recorded identical chrome on contextual suggestions and durable capability cards. UI-00 gives them distinct object roles, and treats older Tactical layout as evidence of the era. |
| Narrative Datapad | `campaigns/starwars_litrpg/ui/genesis_datapad.html` and iPhone test, anchored in `e6be8ea` / `4ef40df`, reachable through `dev/dev/cc011-contract-integration`. Also found under `E:/Genesis-Gemini-Staging`. Historical implementation branch. | Scene→plan→history behavior, sticky thumb actions and explicit pending/committed distinctions. Datapad state and layout are inputs to the study. |
| Combat and Roll Theater | `development/combat_slice/playtest_src.html` and `COMBAT_V04.md` at `2455ab7` (`dev/dev/cc004-combat-v04`), mobile audit at `bbbdcd8`, `fa98c0c`, `50dcab8`, and `40c6c81`. Prototype branches and archived captures. | Player Roll Theater, sticky composer, turn lights, grid, target affordance, preflight vs committed effect. Sample labels or values supply no permission. |
| Player-experience design proposal | `docs/design-proposals/2026-11-22-player-experience-pattern-systems.noncanonical.md` at `9c89abb`, `codex/noncanonical-player-experience-spec`. Historical proposal. | Explicit pending/resolved roll ownership and presentation, with Soul narration after the relevant receipts. This proposal supports keeping theatrical presentation attached to the receipt. |
| Turn lighting and diegetic discussion | `e6be8ea` changes Datapad action-economy lights. December lab session `01a256a8-d39c-78a0-ba1b-a86cebe22e6e`, searchable owner wording “a stylized border representing class”. Local `warden-room-*` and `warden-cockpit-*` captures preserve the design evolution. | Layer class trim, identity and current-turn cues independently. Archive discussion and earlier concept work establish intent, while approved cadence and exact semantics remain open. |
| Token Combat Visual Language v0.1 | `Downloads/Genesis_Token_Combat_Visual_Language_v0.1.md`, SHA-256 `2655216971e1b9c0e1a0c3c38394341a1ce84c9587eec73ed4504120e2c503a8`. Explicit noncanonical proposal. | Datapad Portal with arena readability, focused tactical lens, quiet novel mode. Effects driven by supplied outcomes, encounter continuity and reduced motion. |
| Combat UI Gallery | December lab `Genesis_Combat_UI_Gallery.html`, SHA-256 identified in the supplied source section below, plus an earlier export in Downloads, SHA-256 `f5aadb5fff0d95214650d06793bf5e2d170e8295510537b5224d1770138ddcd8` (both Downloads copies identical). Prototype. | Portal / Snap Arena / Holo Tactical / Living Novel. Compare the same beat across presentations. Distinguish the review chrome from player UI. |
| TCIS-001 and Crucible | `Downloads/genesis_protocol_tcis_001_pass_1_visual_sketch.html`, SHA-256 `ac022d9cb939b0248b258dfc683e798dac455a2c26b33b4243384a7e1b3f6a7a`. Standalone concept. | Branching selection, staged plan, quick edit, map, ribbon, speech/intent, and Crucible v1 engine trace. Extract token/selection patterns. Keep diagnostic trace behind deliberate disclosure. No rule adoption. |
| Visual Resolver / Character Visual Forge | December lab `genesis-visual-equipment.js`, `genesis-equipment-fit.js`, `genesis-art-review/vis08a-framework/framework.md`, `aero-starter/README.md`, `varon-vis08/production/visual-manifest.json`, `paper-doll/proof-notes.md`, and equipment Forge graph pair. Isolated working prototypes. | Verified local resolution of view-specific ordered assets. Sockets, bounds, anchors, scoped foregrounds and missing-art handling exist in lab. Workshop, portrait, wardrobe, fitting and prop studies are useful separate specimens. The standalone architectural specification remains a source gap. |
| Additional visual assets | December Watch Post site/room art, dusk, avatar and prop-layer review captures. `Downloads/fitting-bases.zip` SHA-256 `de84ebdbe41ea35c48dc4db0ef41fc9045993b6c32c813fceeb62f60d841a8fa`. Local `E:/StarWars/_uat` and `Claude outputs` contain UI captures. | Scene light, painted portraits, dark textile, hard plate seams and removable gear. The five December 12 Downloads PNGs show character turnarounds and alignment. |
| GP-SPEC-UI-MOBILE-001 | Exact document absent from inspected repository refs, targeted local design paths and session text searches. | iPhone Datapad harness, mobile audit and TCIS sketch give related coverage. The title remains a source gap. |

## Three supplied mobile concept images

The owner identified the December lab `Genesis_Combat_UI_Gallery.html` as the source. Its SHA-256 is `e6e82298b3782c5342cc3a43d2bbc8fca90ae2b23eda574b8997f2ddfb20da63`. The three `data-asset` images are embedded in the Gallery’s `reviewAssets` template with named annotation regions. The review copies below are exact decoded WebP bytes. The source HTML and its original embedding are preserved. These are recovered design references with no recorded final-art approval. Explore them in the [visual reference board](review.html#references).

| Image | Original dimensions | SHA-256 of embedded WebP |
|---|---:|---|
| [Combat cockpit](evidence/cockpit.webp) | 941 × 1672 | `1cd7634cdc7fd2c4f1d2c604ecf073169e62c17ee3dc3a02905386b437237d98` |
| [Token visual language](evidence/language.webp) | 1122 × 1402 | `969a07b8cf2b50baef665c8afc1813350896ef99d9dabeef25c585c163fcf22a` |
| [Mobile combat flow](evidence/flow.webp) | 1122 × 1402 | `c355269f51984ec279a69a39b33cd8634f777f82203e8ae464427aaf08f60417` |

### Combat cockpit

The warm door and lantern establish a real place. Cool tokens can sit over the blue-gray room without obscuring what the player recognizes. The die’s faceted silhouette, large wordmark and clipped primary control are stronger identity signals than the repeated glowing boxes. The bottom dock has identifiable icons and readily reached controls. Preserve the portrait-to-token initials, brief narrative result strip and physical map props.

The actor pair, initiative strip, cinematic illustration, initiative prompt, tactical board, narrative strip, full command dock and end-turn row are simultaneously visible. At 390 px the narrow level, move, and Force readouts and circular corner controls become materially smaller than their apparent scale in the full-resolution mock. A flattened image cannot verify native touch size. Give the map its own uninterrupted stage during active combat. Bring the roll forward only in its own beat. Drop persistent duplicate data from the command area and keep End Turn in the thumb band when applicable. The giant die face on an unresolved roll card can be read as a result. Use an unnumbered neutral die before reveal and render the actual face and breakdown from live content slots. Both visible resource figures and actions are concept content.

### Token visual language

The annotated anatomy provides an immediately usable production decomposition. Identity goes in the center, a ring sits outside it, brackets sit further out, and a small badge attaches to a socket. Some FX thumbnails have genuinely distinct silhouettes. The shield arc reads differently from a streak or a local pulse. Keep that shape separation and one brief, localized effect.

The source uses “active highlight” for turn, selection or focus, and brackets for target or selection. This ambiguity matters when a selected opponent, focused control, and acting ally appear together. Assign a bottom notch and label to turn, split corners to target, a distinct keyboard focus outline, and status at its own socket. Crop or simplify dense mini labels at phone size. The enemy-sheet drawing shows exact health, guard, move, attack, trait and strategy examples. Those are placeholders. The recovered Warden player-view explicitly demonstrates withheld information. Carry portrait, recognizable role, visible condition and known observations only when authorized by the player projection. Inspect full text as live content.

### Mobile combat flow

The three panels inside this board show scene → initiative → tactical as separate compositions. The shed door/lamp and character accents survive the transition, and the primary button falls within the low thumb band. That is the right scene continuity model. In portrait actual size, present one composition at a time. Give the story page a longer text measure and keep the same landmark from warm scene to muted map. Prefer one moment of clear visual emphasis over simultaneous lit panels.

The initiative panel displays ranked positions and exact modifiers under Preparing, as well as a numbered hero die before roll. Distinguish an unranked awaiting-participants presentation from an accepted order. Show only player-visible facts. Communicate preparing with durable text and optional quiet feedback. The scene panel’s Enter Combat and the tactical End Turn imply different phase verbs. Keep them visually recognizable as the same control family and driven by authoritative state. The illustrated combat options and motion sequencing remain proposals.

## Additional archived mobile captures

These six images from the earlier Warden Gallery interaction demonstrate related behaviors. They are supporting evidence alongside the three supplied reference boards.

| Archived original | Evidence and analysis |
|---|---|
| `01-door-dialogue.jpg` · `dfe4bee6fdc9…` | A centered door, small amber handle, short prose and one primary action create a clean order of attention. The in-world object is legible before the prose. Narrow width makes the title, meter and deck-like navigation compete. Keep the door as a landmark and give the story type airflow. |
| `02-encounter-intro.jpg` · `4370545116c6…` | Reuses the exact door silhouette with a red edge and encounter placard. The image shows continuity and a clear interrupt hierarchy. It supports an original scene-to-map reveal without proving a motion cadence. The red edge requires the visible encounter label. |
| `03-tactical-grid.jpg` · `db6fe79ce3f0…` | Patterned cover, amber door cell, blue circular player, green squared companion and red hostile with triangle encode several states without hue alone. Scannable placement works. Podium-free flat circles and repeated rounded cells undercut object tactility. Simplify the floor and keep a focused token silhouette. |
| `04-player-initiative.jpg` · `cae5d68fbbe8…` | Stable board plus a single recorded-roll affordance gives roll ownership a focal point without removing spatial context. The tactical block leaves little room for prose and the button sits low after a long slab. Let the roll inspect/replay view temporarily own the stage. |
| `05-resolved-guard.jpg` · `6ed99eed916f…` | An amber active ring, cyan shield marker and spoken callout tie result to actor. The speech plate almost covers grid context and three state cues compete at one anchor. Reserve separate sockets for actor status and turn ownership and offer a persistent text summary. |
| `06-warden-player-view.jpg` · `315460add952…` | A dimmed stage and low inspection sheet keep the selected encounter geographically present. Text-only detail protects legibility. The dimmed map needs a readable stable heading, visible return focus and compact sheet semantics. |

Three portrait studies are also available in the same archive as `warden-cockpit-390.png`, `warden-room-scene-390.png` and `warden-room-combat-390.png`. These show later presentation experiments. The archive distinguishes device presentation from source art. A live service or active campaign was unnecessary for review.
