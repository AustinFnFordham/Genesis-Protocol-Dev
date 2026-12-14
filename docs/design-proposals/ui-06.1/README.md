# UI-06.1 · Speak interaction review

[Open the Design System Explorer](index.html) · [Portrait captures and QA](evidence/QA.md) · [Owner review gate](approval.md)

UI-06.1 begins with Speak. The two radial candidates sit on the approved UI-06 workspace, short console, Facet Core, radial keys, colors and manufactured housings. Both use the five Wick replies and published approaches from the same player-visible CC-011 fixture.

## Reference and visual direction

The owner’s annotated reference groups approaches around a small, clear center and connects outer labels to sectors. The original game manual also places the dialogue instrument near the bottom of the conversation view, with position helping the player anticipate the kind of choice. Genesis uses its own graphite and ceramic facets, its existing ally token for Wick, and one selection cue. The angular order is the published array order. There is no moral hierarchy, alignment coloring, shortcut dialogue text or inherited permission logic. [EA conversation-wheel manual](https://eaassets-a.akamaihd.net/eahelp/manuals/mass-effect-manuals_PC_en_US.pdf#page=8) · [Pinned Genesis player-visible fixture](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/3a0f0ec50250a524d1ade1417b0ade7ab69d4f6c/campaigns/starwars_litrpg/ui/fixtures/hask_r2_sequencer.json)

| Candidate | Organization | Review trade-off |
| --- | --- | --- |
| **Facet Ring** | A closed five-sector instrument around Wick. Each source approach has a native label and glyph. The full reply sits in a separate reading plane just below the ring. | All five replies have one visible address. Recommended lead for this fixture. |
| **Lantern Arc** | Four larger ceramic blades open toward the scene. Wick is seated beneath the fan. **More replies** brings the remaining published choice into view. | More open silhouette and room for larger blades at the cost of another step to reach the fifth reply. |
| **All replies** | Full-width native list, verbatim sentences in source order, distinct approach labels and the same Add or Configure actions. | Available from each candidate and selected by default in the enlarged-text specimen. |

Selecting or focusing a segment changes the preview. **Add reply** inserts that published option into the current sequence or explicit insertion slot. The source wording remains intact in the draft. **Configure** opens the existing manufactured modal with the published sentence as read-only native text. **Write own** opens the same family around an unrestricted multiline writing plane. Its actor, published conversational target, sequence, insertion position and optional condition retain their native fields. Placement and condition are progressively disclosed. An unfinished custom line, condition and placement survive closing the overlay, rereading, opening another reply configuration, and returning to Write own. Draft state is local to the portrait session.

## Workspace selector

**Narrative**, **Split**, and **Turn** share a single control directly beneath location and identity. Split opens the expanded narrative and compact sequencer together. The former duplicate Build, Expand and Read scene controls are removed from the portrait headers. Review remains on the Core. Edit order appears only when inspecting a review. Direct in-portrait switches retain the two scroll positions, active sequence, open row and draft. Explorer selectors load separate specimens for review.

## Construction and registration

The radial housing uses original procedural geometry registered in a 360 × 204 ring view box and a 360 × 176 arc view box. Each has independent mount, bearing, segment shadow, chassis, reading well, trim, seam and emitter paths. The palette paints those planes independently. Hit rectangles, approach glyphs, partner identity and complete response text are native planes. The selected segment has a visible boundary and an exposed pressed state. Art remains pointer-inert through assembled, emitter and native inspections. [Layer manifest](manifest.json) · [UI-06 mounted console and workspace](../ui-06/README.md)

## Contextual families for a later review

| Command | Direction to explore after Speak selection |
| --- | --- |
| Act | Group source-backed capabilities, equipment and nearby activities as tangible objects with visible requirement plates. |
| Skill | Use recognizable glyph masters and label the associated published opportunities and prerequisites. |
| Move | Use oriented destination marks with explicit names and sourced distances. Spatial order can suggest orientation when published. |

The UI-06 trays for these three commands remain the reference implementations. The review gate concerns the two Speak alternatives, the speech configuration and the shared selector. Production authority, keyboard behavior on iPhone and VoiceOver are separate acceptance steps.
