# Genesis Protocol · UI-00

**Proposed visual direction · 12 December 2026 · Owner review pending**

Genesis should feel like field equipment in a place with a story. The proposed direction puts a dark, physically constructed instrument in the player’s hand. A restrained cool projection conveys information, a warm key light gives objects weight, and the scene gets the largest uninterrupted shape. Distinct objects carry their own silhouettes from narrative to combat, inspection, and archive.

[Open the interactive visual review](review.html) · [Read the visual specification](direction.md) · [Read the Forge proposal](forge.md)

| Deliverable | Where to review |
|---|---|
| 1–3 · Historical recovery, provenance, mobile concept analysis | [Recovery and evidence](recovery.md) |
| 4 · Cross-game design comparison and reference library | [Comparative matrix](references.md) |
| 5–7 · Artistic direction, visual DNA, taxonomy | [Direction and object library](direction.md) |
| 8–10 · Layer anatomy, materials and lighting, motion | [Specifications](direction.md) and [interactive layer and motion studies](review.html#anatomy) |
| 11 · Local ComfyUI capability | [Environment report](comfyui.md) |
| 12–13 · Forge architecture, directory and manifest | [Forge proposal](forge.md), [schema](asset-manifest.schema.json), [specimen](command-key.example.json) |
| 14–16 · First object collection, open decisions, milestones | [Review gate](#review-gate) and [Forge collection](forge.md#first-collection) |

The review uses original vector studies and isolated specimen states. Review fixture labels have no gameplay authority. The work is confined to this documentation package. The branch starts from the connected development repository’s `dev/main` at `b041513ec5312fd6fdb860a1370c160e94685671`. Historical branch behavior and local lab experiments are identified separately in the source ledger.

## Review gate

The owner can approve the material hierarchy, silhouette grammar, accent roles, presentation intensity, and first collection independently. Use the board to compare the Datapad, command key, Roll Theater die and tactical token together. The mobile acceptance target is a real iPhone portrait review in regular and reduced-motion modes before promoting assets.

| Open decision | Proposed review question | Dependency |
|---|---|---|
| Supplied concept status | The owner identified the three embedded originals through the Gallery link. Review which details to adopt, revise or retire. | [Image evidence and analysis](recovery.md#three-supplied-mobile-concept-images). |
| Historical authority | Where are the complete GP-SPEC-UI-MOBILE-001 and standalone Visual Resolver specification, and is there an approved lighting source beyond the recovered discussion? | Confirm files and reconcile any discovered conflicts before freezing v1. |
| Visual identity | Approve graphite ceramic, warm brass and desaturated ice cyan. Confirm whether class trim belongs on compact portraits or only in inspection. | Compare neutral, selected and active at 320 and 390 points with grayscale. |
| Narrative continuity | Retain a recognizable scene landmark through encounter entry. Confirm split between scene presence and tactical visibility at smallest width. | Review a scene → interruption → grid storyboard on device. |
| Turn lighting | Approve distinct projected cues for current turn, staged selection, pending, and spent. | Compare simultaneously on a single token and tray. Confirm reuse of existing state labels with their owners. |
| Forge readiness | Choose the existing ComfyUI instance for the first reproducible local workflow. Confirm approved art sources and model terms. | Verify live node registry, weight hashes, alpha extraction and portability. |
| Mobile integration criteria | Confirm target iPhone/Safari floor, form factor for native integration, and optional audio and haptic direction. | Real device and accessibility pass. UI-00 evidence is viewport emulation. |

## Subsequent milestones

1. **UI-00 owner review** · Approve or annotate the direction and document final source decisions.
2. **UI-01 material and object proof** · Produce one approved candidate set for the command key, token, and die after the gate. Review alphas, mask isolation, large text, motion, and two scale exports.
3. **UI-02 Forge and collection** · Qualify one local graph against pinned inputs, promote a small collection to immutable packs, and run contact sheets, render diffs, physical iPhone and accessibility checks.
4. **UI-03 composition trials** · Stage narrative, combat, character and vendor examples in an isolated showcase. Seek separate approval for any future application integration.

The current milestone ends at artistic review.

The approved direction advances in the [UI-01 Design System Explorer](../ui-01/explorer.html).

## Review verification

Chromium/Edge viewport emulation passed at 320, 375, 390 and 430 logical points at 3×. The review stayed within the viewport, specimen buttons measured at least 44×44 logical points, and the 390 pt large-text check reflowed at 200%. Layer selection, sample feedback, the system reduced-motion path, portrait disclosure and all three local image loads passed. Standard text and accent pairs tested against carbon and graphite ranged from 6.71:1 to 15.10:1. Asset manifest validation accepted the draft and rejected unreviewed approval and artwork-bound live content. Recovered image digests match the source bytes.

Physical iPhone and Safari rendering, VoiceOver, actual safe-area and thumb reach, device frame pacing, and live ComfyUI compatibility remain review dependencies.
