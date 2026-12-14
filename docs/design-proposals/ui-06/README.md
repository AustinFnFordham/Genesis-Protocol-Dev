# UI-06 · Narrative Workspace and Interaction Architecture

[Open the Design System Explorer](index.html) · [Actual-size portrait captures and QA](evidence/QA.md) · [Owner review](approval.md)

UI-06 carries forward the owner-approved Datapad direction and its scene artwork, independent theme palettes, portrait access, radial keys and Command Core. Its new work is the relationship between reading and building a draft on the same mobile surface.

## Narrative Anchoring

The region selector sits immediately beneath location and character identity. **Narrative** returns to reading. **Turn** shows whether a draft exists and how many activities it contains. The body contains both regions. A collapsed region keeps a visible header and no hidden interactive tab stops. The expanded narrative keeps a compact, independently scrollable sequencer in view. The command console stays at the bottom.

| Focus | World and reading | Draft |
| --- | --- | --- |
| Narrative | Taller cinematic environmental plane with the substantial response below. | Turn header and live draft count stay visible. |
| Turn building | Shallower world crop preserves location and identity. The narrative header keeps an Expand control. | Active sequence, ordered activities, draft issue and review stay close to the Core. |
| Expanded narrative during building | Short world crop yields space to the scrollable response. Restore view returns to the previous focus. | A compact sequencer remains independently scrollable. Returning to Turn enlarges it at the same reading position and retains the selected step. |

A single in-memory draft owns sequence membership, order, literal player text, selected step and active group. Each region maintains its own scroll position. Native text, target and insertion selection in an unfinished configuration can be resumed from the draft after dismissing the overlay. Explorer selectors load separate initial specimens. They serve as a fixture reset and are outside the in-portrait workflow.

## Progressive interaction surfaces

| Player need | Treatment |
| --- | --- |
| Quick published choice | Speak, Act, Skill or Move opens a small tray directly above the console. Suggested dialogue, equipment and movements can be placed in the active sequence with one selection. |
| More nearby choices | The same tray scrolls when its content exceeds the available height. It shows the nearby cart, shed and silo as context. Wick’s five authored suggestions keep their published approaches. |
| Detailed choice or authored intent | A manufactured modal uses the existing Modal layers, native labels and scrollable form. Inspect shows the source activity, Aero, the one published cart location, Investigation text and location prerequisite. A player can contribute exact flair, optionally author an observable condition, and choose destination sequence and position. Custom Speak reads a native multiline line addressed to Wick. |
| Sequence construction | Use the sticky sequence ports, expanded step, explicit insertion, Earlier/Later, Edit, Remove and New sequence. A destination can be changed in Edit. Moving across a sequence boundary follows the documented ordering behavior. Earlier actions remain in view when a later action needs review. |
| Substantial reread | Expand the narrative surface while keeping the turn reachable from the same location and restoring the sequencer when done. |

The local configuration exposes only relevant context. For the cart, the source carries a distance and proximity requirement without a separate granted cost for this fixture. Published requirements, risks and hand metadata belong alongside the activity when supplied. Optional intent stays in native player wording. Preview edits create intended draft entries. The authorized service retains ownership of preflight, eligibility, resources, actual targets, costs, adjudication and commitment.

## Revision

The warning is anchored to the affected activity and includes the source-backed prerequisite. Revising the draft retains the previous failure as historical context marked for recheck. The rest of the plan stays available. A separate stale-context specimen uses copy from the composer’s guard. The continuation specimen exposes unattempted activities and requires an explicit Continue to load them. Clarification, adjudication and technical errors retain their producer-supplied reasons when available. Future binding should treat unknown classifications as unknown.

## Console, Core and future combat

The standard-height console is approximately five percent shorter by reducing mounting and decorative space. Core dimensions and the existing radial key specimens retain their reference scale. The noninteractive surface continues to the bottom edge. Enlarged text keeps its prior console allowance. The mechanical bearing is the lead review treatment. Its quiet fasteners register on an independent visual plane. The prior ring and a ringless assembly remain available for comparison.

The narrative assembly retains four side controls. A future combat brief can define a distinct geometry, more contextual control positions or tactical trays with contract-authorized names and states. The Core cutaway and static roll stages establish the shape of that future relationship. [Core and Animation Forge contract](core-contract.md) · [Player-visible workflow evidence](workflow.md)
