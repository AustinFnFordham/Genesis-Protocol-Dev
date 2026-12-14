# Genesis Visual Asset & UI Register v0.1

**Supplemental UI backlog · December 13, 2026 · UI-05.3 final visual review**

This register consolidates UI components, presentation states and source dependencies. Published game records supply eligibility, values and outcomes wherever a component needs them.

| Status | Meaning |
| --- | --- |
| Existing | A registered layer set, native pattern or fixed specimen already exists. Its approval record controls reuse. |
| Refine | Start with the cited specimen and address the listed UI gap in its assigned milestone. |
| Future | Define and review the interface component in an authorized milestone. |
| Mechanic-dependent | Design the presentation around authoritative published availability, states and outcomes. |

## Identity, glyphs and player state

| ID | Component | Status | Existing basis and next UI requirement |
| --- | --- | --- | --- |
| ID-01 | Active identity and portrait frame | Existing | UI-05.3 mounts the Aero crop in a separate frame. Keep portrait, frame, name, telemetry and focus independently replaceable. |
| ID-02 | Identity and affiliation symbols | Refine | UI-03 player, ally, neutral and hostile tokens provide distinct silhouettes. Keep the native actor name available. Separate affiliation and status from portrait art. |
| ID-03 | Roster and character summary | Future | Reuse the identity frame and quiet telemetry. Establish compact and expanded rows, long labels and loading/empty treatments. |
| GL-01 | Attribute glyph set | Future | Reserve monochrome masters for the authoritative attribute list. Pair each with a native name and value. |
| GL-02 | Resource glyphs and gauges | Refine | UI-03 charge rail/socket and UI-05 telemetry provide value, label and reserve models. Establish interchangeable symbols, numeric fallback and empty/full/unavailable treatments. |
| GL-03 | Skill glyphs | Future | UI-05.3 Inspect/Assess provides the entry specimen. Map masters and native names to the published skill registry. |
| GL-04 | Capability and ability glyphs | Refine | UI-03 ability housing and Force glyph establish a shared socket. Register label, eligibility and condition overlays separately. |
| GL-05 | Activation and recovery badges | Mechanic-dependent | Reuse UI-03 condition/seal anatomy. Provide available, active, recovering and unavailable states with a native reason or remaining amount when published. |
| ID-04 | Avatar Character Access | Existing | UI-05.3 provides a manufactured modal, Close, telemetry and six destination specimens with native labels and glyphs. |

## Progression and creator controls

| ID | Component | Status | Existing basis and next UI requirement |
| --- | --- | --- | --- |
| PG-01 | Progression node shells | Future | Establish compact and expanded node geometry with a title/glyph socket and independent hit boundary. |
| PG-02 | Progression edges and relationship labels | Future | Provide monochrome rails, branches and discernible line styles. Keep relationship label and focus path independent of the edge artwork. |
| PG-03 | Progression node state overlays | Mechanic-dependent | Distinguish focused, available, locked, acquired and conditional states. Show sourced requirements and reasons. |
| PG-04 | Progression choice cards | Mechanic-dependent | Adapt UI-02 inspection and confirmation housings for mutually exclusive choices, preview, requirements and confirmation. Selection and consequences require published authority. |
| CR-01 | Creator selection controls | Future | Reuse UI-02 disclosure, toggle and dismiss for swatches, selectors and grouped choices. Include selected/disabled states, large text, focus and stable labels. |
| CR-02 | Creator review and confirmation | Mechanic-dependent | Use the UI-02 confirmation hierarchy for native summary and explicit confirm/revise. Display validation and any irreversible effects when sourced. |

## Equipment, companion and party UI

| ID | Component | Status | Existing basis and next UI requirement |
| --- | --- | --- | --- |
| EQ-01 | Equipment slots | Future | Define empty, occupied, selected and incompatible shells using native item and slot labels. Keep art and eligibility badge independent. |
| EQ-02 | Inventory cells and list rows | Future | Provide geometry for a label, optional thumbnail, quantity and status. Separate equipment location and focus from decoration. |
| EQ-03 | Equipment inspection | Refine | Reuse UI-02 inspection, reading well and Close. Reserve independent planes for details, properties and requirements. |
| EQ-04 | Equipment comparison | Mechanic-dependent | Use current/proposed columns or a portrait stack. Pair deltas with text. Source deltas and equip eligibility from the authoritative record. |
| PT-01 | Companion and party panels | Future | Reuse roster identity and telemetry for member summary, active actor and conditions. Expose readable names and distinguish affiliation and target states. |
| PT-02 | Companion/party action availability | Mechanic-dependent | Keep published actor, selection, eligible commands and unavailable reason in separate slots. |

## Static tactical, action and resolution UI

| ID | Component | Status | Existing basis and next UI requirement |
| --- | --- | --- | --- |
| TC-01 | Static tactical overlays | Existing | UI-03 and UI-04 provide token rings, objective marks, reticles and initiative. Reuse registered alpha layers with independent target, label and focus ink. |
| TC-02 | Action budget display | Mechanic-dependent | Use UI-03 resource rails and UI-04 cockpit specimens. Distinguish planned, reserved and spent values when published. |
| TC-03 | Target picker and validation | Mechanic-dependent | Use the registered reticle and brackets with a native target name, eligibility state and reason. Candidate targets come from context. |
| TC-04 | Conditional and revision states | Refine | Reuse UI-05.1 condition, fallback, Needs revision, reason and prerequisite readings for open, blocked, waiting and resolved branches. |
| TC-05 | Authorized dice checkpoint | Mechanic-dependent | UI-03 d20/cradle and the UI-05.1 Roll Core supply the static anatomy. Present requester, purpose and recorded result independently. |
| TC-06 | Result and resolution housings | Refine | Reuse the UI-03 resolution frame and UI-05.1 receipts. Keep submitted, processing, publication pending, committed and revision readings distinct. |
| TC-07 | Static feedback | Existing | UI-03 includes guard, damage, healing, critical, resist, condition and Force feedback. Reserve shape, label and numeric payload separately from semantic tint. |
| TC-08 | Core and contextual instrument keys | Existing | UI-05.2 establishes the raised Core, radial keys and contextual positions. Preserve separate writing, review, Submit Plan, Roll and End Turn presentations at applicable checkpoints. |

## Shared asset rules

Create reusable glyphs as monochrome masters with transparent bounds and consistent optical weights. Apply affiliation, semantic or focus tint through a separate mask or native paint rule. Support color with a readable label, shape, pattern, or numeric status. Keep graphic, native label, content socket, touch boundary, focus outline, state overlay and emitter independently inspectable. Register reference dimensions, exclusion zones, layer order, provenance, licensing and owner disposition. Provide an opaque native fallback. [Genesis registration](../ui-01/button-registration.md) · [Static components](../ui-02/catalog.json) · [Game-native objects](../ui-03/catalog.json) · [Cockpit specimens](../ui-04/README.md) · [Application inventory](../ui-05.1/application-inventory.md)

The register authorizes no manufacture beyond the final Datapad polish. Character and equipment art, paperdolls, progression mechanics, companion implementation, battle-grid development, animation and combat redesign remain out of scope.
