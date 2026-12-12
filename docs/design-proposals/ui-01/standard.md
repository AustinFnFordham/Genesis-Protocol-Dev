# Genesis Interface Design System v1.0.0

**Static interface standard · Effective for UI-01 proofs · 12 December 2026**

Genesis uses graphite instruments in warm scene light. The device, prop or scene remains the first point of reference. Objects have physical silhouettes, stable contact planes and distinct optical layers. Render type and controls at the viewing scale. Show intensity through one purposeful surface or cue in a scene. The UI-00 direction supplies these design principles. This document makes their static application normative for the proof. Approval of an individual asset remains recorded separately.

| Presentation type | Application |
|---|---|
| Diegetic | A physical Datapad aperture, switch, keyed tray or projector housing can be understood as part of the world. |
| Spatial | Location-dependent corners, brackets and object tags use a world anchor plus an equivalent textual or navigable read. |
| Meta | A composition can show tension or consequence through a restrained local tone and explicitly supplied state information. |
| Non-diegetic | Navigation, accessibility labels, focus, confirmation and receipts stay available and clearly readable. |

## Foundations and design tokens

[The typed source of tokens and component metadata](design-system.json) uses CSS hex color, logical points, integer density and normalized anchors. Stable token names do not carry a color value or an implementation selector. Change tokens through a versioned standard review. Document renamed IDs with a compatibility mapping. CSS on the isolated review host applies those tokens to the page chrome. Its Georgia display typography is editorial. Interface specimen prose uses the system face, with the conditional display title treated as an inspection heading.

| Area | Standard |
|---|---|
| Reading hierarchy | Bone `#F0E8D9` on carbon `#101518` or recessed glass. Mist `#B6C4C5` for secondary copy. 17 pt prose, 15 pt secondary, 16 pt action label and 24 pt prominent inspection title. Use mixed case and 1.45 body line height. Use tabular numerals for changing readings. |
| Materials and accents | Graphite `#242E34`, slate `#40525B`, oxide brass `#D6AE76`, ice projection `#A2D8DB`. Threat `#F19D95` and confirmation `#A4D3A6` support an already distinct cue and label. |
| Light | Warm 40° upper-left key and diffuse cool shadow. Use restrained fill with an opaque text bed. Emission is localized to its own strip, aperture, or authored mask. Avoid full-shell bloom. |
| Spacing | 4, 8, 12, 16, 24 and 32 pt. Compact groups use 4–8 pt, object groups 12–16 pt, and scene breaks 24–32 pt. Give the reading pane at least 14 pt interior start spacing on the proof housings. |
| Touch and focus | Child action targets or a full-object touch plane are at least 44×44 logical pt. Prefer 8 pt clearance between adjacent targets. Native, visible keyboard focus is independent of art and selection. Separate hit bounds from cut corners. |
| Contrast and access | 4.5:1 for ordinary text and 3:1 for required graphics and large text against the effective composited background. Review grayscale alongside color. Carry status in visible text and native semantics. Preserve reading order, name, focus return, and larger text reflow. |
| Density and layout | 2× and 3× sRGB transparent exports. Test 320, 375, 390, and 430 logical pt in portrait. Keep priority actions in the reachable lower area, allow vertical growth, and honor the platform's safe-area insets. |
| Future motion | Preserve named anchors and isolate illumination, state and temporary layers. The [UI-00 motion guidance](../ui-00/direction.md#motion-and-feedback) remains a reference for the future Animation Forge. |

## Material library

These are the UI-01 reference swatches derived from the approved direction. They define the comparison target for independent components. Candidate render files have their own approval records. [Inspect the paired full and 48 pt swatches](explorer.html#materials).

| Stable ID | Lower / middle / upper tone | Physical behavior and preferred scale | Applications and recipe |
|---|---|---|---|
| `ui.material.carbon` | #101518 / #151B1E / #1D262A | Matte light absorber. Omit fine grain below 80 pt. | Foundation and contact recess. Solid fill or subdued tonal ramp. |
| `ui.material.graphite-ceramic` | #182227 / #242E34 / #40525B | Bead-blasted face, muted cool body, warm left edge. Qualified detail uses a 144×72 pt repeat and lower visual strength at compact sizes. | Housings for cartridges and overlays. Use authored ramp A or precision mask + high-pass ceramic detail B. |
| `ui.material.brushed-steel` | #283438 / #65777B / #9EABA8 | Brushing follows the long axis of the part. Collapse the fine striations to two edge tones at small sizes. | Hardware, rims and fasteners. Use vector/linear filtering with one restrained directional highlight. |
| `ui.material.oxide-brass` | #514133 / #8E7052 / #D6AE76 | Tarnished low tones and a warm upper-left edge. One narrow edge at compact sizes. | Trim, datum, grip. Keep color distinct from any confirmation or warning cue by treatment and shape. |
| `ui.material.recessed-glass` | #121A1E / #182428 / #304349 | Dark reading plane with shallow bevel and low reflection. Use a solid low end where text sits. | Inspection apertures, reading planes, meters. Separate well from frame and use the authored opaque bed/ramp. |
| `ui.material.frosted-emitter` | #3B565B / #67979A / #A2D8DB | Diffuse cyan and a single narrow source. Core at least 1 pt at actual size. | Illumination strips. Pin mask, alignment and tint separately. |
| `ui.material.projection-surface` | #22383E / #537D81 / #A2D8DB | Cool thin edge over a shaded floor. Restrict spill and keep high-value text on an opaque bed. | Spatial marks, telemetry, projection edges. Vector outline and clipped low-opacity fill. |
| `ui.material.technical-woven-backing` | #151A1C / #252E31 / #3B484B | Fine twill in close inspection. Use a tone-only field below 96 pt or when grain produces moiré. | Case lining, equipment backing and stage pads. Procedural directional pattern, soft highlight. |

## Shape and geometry

The [UI-01.1 content registration standard](button-registration.md) controls the current proof layout. The 18/20 pt fixed-slice values below are conditional. The table describes the original UI-01 manufacturing bounds.

Use a keyed stepped cartridge for a command, a quiet shallow face for a secondary button, and a larger clipped shell for inspection. A left keyway communicates a physical insertion orientation. Reuse a basic cut and one ordered rim rather than using a unique shape for every action. Preserve 8 pt command corner cuts and 12 pt aperture corner cuts. Proof outer polylines use a 3 pt art buffer, then the material edge and recess. Use 1–2 pt bevels, registered independently of the reading plane. A legible glyph occupies 22–24 pt visually inside a separately sized control.

| Proof | Visual bounds | Touch and scaling |
|---|---:|---|
| Command cartridge `ui.command.key` | 176×56 pt | Entire 176×56 pt rectangular region is the standard button target. 18 pt fixed slices. The verb can wrap and grow vertically while the keyway remains fixed. |
| Inspection overlay `ui.container.inspection-tray` | 328×190 pt at rest | Housing is passive. Independent child targets begin at 44×44 pt. 20 pt fixed slices for width changes or larger text. Maintain safe-area spacing and reading measure. |

An object origin is top left. Anchor coordinates are fractions of the canvas, recorded as x/y. Continue applying frame slices in logical points. For deforming compositions, opaque reading space grows with content. Live labels and focus keep their own layout boundaries. Text never comes from a texture. Illumination geometry remains a standalone registered channel.

## Component families

The [design-system catalog](design-system.json) is authoritative for names, IDs, semantics, outline families, shared constituents and applicable states. It keeps the UI-00 identifiers where a family already existed. Only the representative pair has export files.

| Family group | Objects and assembly rule |
|---|---|
| Buttons and controls | Primary, secondary, command cartridge, icon button, toggle, segmented control, navigation tab, close/dismiss, expand/collapse and destructive. Compose a hit plane, physical face, native verb/glyph, state mark and focus ring as applicable. Toggles and segmented groups keep persistent selected meaning independent of keyboard focus. |
| Overlays and containers | Inspection, dialogue, narrative, confirmation, contextual tooltip, notification, status, bottom drawer, selection and modal housing. Use a reusable silhouette plus a reading pane, live content and approved disclosure/confirmation behavior. Implement modal trapping and focus restoration in the consumer when warranted. The static proof supplies the housing. |
| Shared primitives | Cut corner, beveled rim, contact shadow, recessed surface, emission mask, divider, glyph well, grip rib, corner bracket and status socket. [Inspect the primitive diagrams](explorer.html#geometry). Compose them from exact geometric parts. None is a new interactive target on its own. |

### Supporting glyphs and state channels

Shape and visible labels carry feedback alongside color. A shield or geometric glyph has a clear silhouette at 22–24 pt. Keep key strokes at least 1.5 pt where appropriate and use distinct terminals or forms. The Explorer state symbols are native specimen glyphs. Future production glyph exports require an artwork review using the same sockets and contrast. Decorative glyphs use hidden semantics. Action and control names stay available to the platform.

| State | Static representation | Native semantics when applicable |
|---|---|---|
| Default | Raised face, open label, steady rim | Ordinary control semantics |
| Pressed | Recessed inner line and inset contact edge | Momentary press treatment |
| Focused | Solid outside outline, unbroken at high contrast | Visible focus |
| Selected | Keyed notch or underbar plus selected label | Selected, checked or pressed, according to control pattern |
| Disabled | Dashed or hatched edge and plain-language availability | Disabled semantics with reason when supplied |
| Pending | Static hourglass and readable Pending label | Busy state or appropriate status text |
| Confirmed | Check and persistent receipt or label | Status text scoped to result |
| Warning | Triangle and sentence describing risk | Visible accessible warning text |
| Destructive | Angled or double endcap with explicit consequence verb | Labeled destructive control and approved confirmation |

No single state glyph can substitute for the label in a critical outcome. Multiple channels can coexist, with focus outside selection and state inside its socket. Commit state comes from the owning consumer. The Explorer lets reviewers inspect fixed specimen states at rest.
