# Artistic direction and visual DNA

**Proposed · Graphite instruments in warm scene light**

Genesis begins with the scene. Its interface feels like equipment the character could carry, with a housing, fasteners, visible contact surfaces and a single purpose. An ice-cyan projection can sit inside a dark ceramic frame. An amber lantern can light the room without changing the meaning of the display. A novel scene gets text and atmosphere. A tactical scene gives equivalent space to the board and its pieces. Roll Theater gets the same attention one would give to a physical die on a table.

| Type | Test | Use in Genesis |
|---|---|---|
| Diegetic | The character could see or operate it in the fiction. | Datapad reader, stock tray, vendor projector, socketed cartridge. |
| Spatial | It tracks a world position or object and may only be visible to the player. | Target corners, movement preview, cover hatch, world-anchored labels. Give screen readers and keyboard users a parallel list. |
| Meta | It conveys a feeling or reading about the fiction without representing a literal device. | Local damage vignette, speaker emphasis, disruption or encounter cut. Keep redundant outcome language. |
| Non-diegetic | It exists to operate or understand the game. | Accessible labels, menu, confirmation, history, system settings and input focus. Keep it visually quiet and explicit. |

Object identity survives across these modes. The same gear silhouette can appear in a vendor projector, inventory socket and fitted paper doll while each presentation retains its own housing and content. The Roll Theater stage can be meta presentation. Its readable result, roll breakdown and history are non-diegetic.

## Materials, proportion and lighting

| Role | Initial visual DNA | Use |
|---|---|---|
| Depth 0 · void | Carbon `#101518`, environmental shadows and unoccupied stage space | Calm background. Leave space around the next critical read. |
| Depth 1 · housing | Graphite `#242E34`, muted slate `#40525B`, ceramic edge and darker recessed sidewalls | Small bevel, contact shadow at rest, one cut corner or keyed edge. Fine texture in large specimens only. |
| Depth 2 · instrument | Etched bronze/brass `#D6AE76`, brushed steel and frosted glass insert | Warm light from upper left at roughly 35–45°. Use brass for material, occasional outcome halo and a physical active-turn notch with explicit geometry. Avoid giving each surface its own rim light. |
| Projection | Ice cyan `#A2D8DB`, alpha mask and localized cool spill | Interactive focus, target preview, thin locator. Use a distinct geometric signal with the color. Use an opaque scrim under text when art varies. |
| Reading plane | Bone `#F0E8D9`, secondary mist `#B6C4C5` | Native system sans, 17 pt body and 15 pt secondary target. Normal case, 1.4–1.55 line height. Tabular numerals for changing readings. The board’s serif is review typography. A narrow authored display face may be tested at title size. |
| Exceptions | Threat/cost `#F19D95` and confirmed `#A4D3A6` | Pair alert with chevron/triangle and text, confirmed with check/label. Amber warning uses triangle and explicit label. Color never carries turn, status or approval alone. |

Shape grammar uses a long keyed command cartridge, a broad clipped plate for an instrument, minted circular tokens with identity cut-outs, faceted dice, split-corner spatial reticles, and inset slots with visible loading direction. Reserve circles for tokens and lenses, bevels for physical housings, and lines for projections. Give each anchor one dominant silhouette, one surface treatment, and one active lighting cue. Keep only one loud object in a scene unless a cinematic transition temporarily takes the stage. No continuous scanlines over text. Use high contrast on reading surfaces and keep environmental illustration dim at reading edges. Primary affordances carry an action verb and a raised or bounded surface. Quiet affordances use line icons at a target of 20–24 pt plus native labels where needed. Use icon, label, shape and state-dependent focus in concert.

## UI object taxonomy

IDs use `ui.<family>.<name>`, with stable kebab-case slugs within each segment. Art recipe version travels separately. Family records name the scale variants, input slots, shapes, casing, and renderer. Object references use a stable ID plus approved version. Content records resolve to the same object even when identity glyph, layout and appearance differ by presentation.

| Level | Definition | Example |
|---|---|---|
| Primitive | A reusable shape, material, texture, glyph or state mask. | Edge bevel, brass highlight, circle aperture. |
| Compound component | A reassembled visual/interaction unit usable by multiple objects. | Slot, status socket, segmented light rail, counter group. |
| Complete UI object | Has identifier, anatomy, intent, states, roles and scaling. | Command key, range marker, die, vendor pedestal. |
| Screen presentation | A temporary composition of objects and text by purpose and context. | Scene Datapad, Roll Theater, tactical targeting, vendor inspection. |

| Family and example ID | Object language | Reusable parts |
|---|---|---|
| Foundation/environment · `ui.surface.field-stage` | Recessed black plane or site-specific atmosphere | Floor tile, contact plane, scene vignette |
| Materials · `ui.material.graphite-ceramic` | Ceramic, oxide brass, frosted emitter, woven backing | Grain plate, tonal ramp, emission channel |
| Decorative chrome · `ui.chrome.cut-rim` | Thin stamped bevel or corner seam | Cut corners, inset seam, rivet |
| Controls · `ui.control.latch` | Raised, labeled toggle or press face | Key face, pressed inset, focus outline |
| Command · `ui.command.key` | Keyed cartridge with a bold verb | Grip rib, etched glyph well, state rail |
| Dice · `ui.dice.facet-d20` | Physical faceted die silhouette | Facet mesh, numeral plane, contact shadow |
| Ability · `ui.ability.insignia` | Distinct small emblem or cut-out on a slotted plate | Glyph, socket ring, compact label |
| Equipment · `ui.equipment.inspect-plate` | Detached item with blueprints or photographic surface detail | Art plate, anchor, part mask, slot fallback |
| Resource/telemetry · `ui.telemetry.charge-rail` | Recessed labeled segments and always-readable value | Segment, depletion notch, change marker |
| Tactical token · `ui.token.actor` | Minted piece with silhouette or initials | Base, identity well, active notch, condition socket |
| Targeting/spatial · `ui.spatial.reticle` | Split corners, patterned cells and anchor dot | Brackets, hatch, outline, off-map label |
| Status/condition · `ui.status.condition-tab` | Small attached glyph plus recoverable text | Shield, plus, bar, or triangle on keyed tab |
| Container/inspection · `ui.container.inspection-tray` | Inset surface around one item or inspect focus | Clipped housing, content region, focus return |
| Diegetic instrument · `ui.instrument.datapad` | Physical casing and swappable reading aperture | Bezel, optics, control rail, portrait socket |
| Navigation · `ui.navigation.index-tab` | Small spine tab or low track that repeats its label | Index plate, selected underline, type |
| Progression · `ui.progression.waypoint` | Stamped nodes with an open linking path | Socket, branch edge, milestone mark |
| Environmental prop · `ui.prop.projector` | Physical emitter and distinct light cone | Stage shadow, housing, alpha envelope |
| Feedback · `ui.feedback.guard-arc` | Readable contour and paced settle | Motion curve, edge tracer, outcome label |
| Transition · `ui.transition.scene-aperture` | Shared anchor moves from scene to spatial view | Aperture, scrim, match cut, static equivalent |

## Composable object anatomy

[Inspect the exploded command key](review.html#anatomy). Drawing order for a front-facing object follows its anchor and optical depth. Slots and interaction geometry are properties of the composition. Every optional layer has an intentional transparent or native fallback.

```text
Runtime focus, input boundary, accessible label  ── independent of art
  ↑   Temporary event and foreground highlight
      Selection / turn / condition overlays, each at its own socket
      Native text, numbers or result and inspect affordance
      Local emission mask and decorative frame
      Illustration or identity plate
      Surface finish clipped to housing
      Material housing and silhouette
  ↓   Contact shadow at the registered anchor
```

| Object | Layers and sockets | Dynamic state, input and size |
|---|---|---|
| Command key | Left keyway and cut housing, separate shadow, ceremony-free grain, nested bevel, optional icon art plane, separate etch and narrow emission strip, front highlight. Place grip at normalized x=.12, glyph at .26, light at .87. | Live verb, pending/blocked reason and focus. 112×50 pt standard, compact 88×48 with one line at regular size, allow two lines or full width at large text. Full rectangular touch boundary, independent of the cut corners. |
| Tactical token | Minted silhouette and soft contact oval, steel rim, portrait or initials in circular inset, optional class etch outside identity well. Active turn indicator bottom center, condition socket at upper right, split target corners off-rim, temporary flash ring behind glyph. | Identity and tactical labels live. Visual size 36–56 pt, 44×44 pt target where board spacing permits. When cells are denser, use an alternate eligible target list with 44 pt controls and keep labels from overlapping. Token and slot stay usable if portrait is missing. |
| Roll Theater die | Standalone geometry in an approved neutral pose, controlled key light and contact, background stage, separate etched face glyph variants for 3D only, stable result overlay, emission on facet edges, optional transient accent. | Display authoritative face/total and breakdown in native text. The die is decorative unless there is a clearly labeled inspect action. Hero die 88–132 pt. Receipt uses 32 pt silhouette and 17 pt value. Static result and breakdown remain in reduced motion. |
| Datapad aperture | Cut shell, contact plane, raised rim, recessed display, optional native-text scrim, lower keyed tray, projection mask inside bezel, quiet foreground wear. | Scene, speaker, text, controls and telemetry remain modular. At 320 pt give the label and content the full measure. Slice housing along straight axes only, preserving corner dimensions and lining up sockets. Keyboard, screen reader, explicit back and reduced-motion support are independent of framing. |
| Gear inspection plate | Recessed shadow, adjustable graphite stage, neutral detached gear alpha, optional alternate view, explicit slot and condition overlays, separate warm rim mask. Uses original fit anchor where provided. | Description, state and access are live. At 80 pt show silhouette and name, compact mode opens a bottom sheet. At 180+ pt keep one hero plate with dedicated external text region. If no artwork exists, show native slot glyph and name. |

The paper-doll analogy is exact at the layer boundary. Preserve originals. Publish derived layers with written anchor coordinates, bounds, occlusion order, fallback and deterministic transforms. A replacement texture leaves hit geometry and the named content sockets intact. Render per-view exceptions through the recipe. A display face, ownership record and condition outcome remain independent.

## Motion and feedback

| Intensity | Timing target | Use |
|---|---|---|
| 0 · Rest | Static at baseline | Show presence through edge, volume and shadow. Optional slow ambient shimmer has an explicit off state. |
| 1 · Contact | 70–180 ms | Quick touch acknowledgment and focus. One short haptic only when appropriate and enabled. |
| 2 · Change | 180–360 ms | A targeted press, receipt, localized status or brief transition. Ease-out on arrival, standard ease-in/out when moving between positions. |
| 3 · Event | 320–650 ms | Roll reveal, acquisition, damage or guard outcome. One focal movement with a persistent text endpoint. |
| 4 · Cinematic | 500–950 ms once and skippable | Encounter or authored dramatic reveal. Preserve landmark, provide bypass, keep input and information available. |

| Event | Proposed motion and emphasis | Reduced-motion / nonvisual cue |
|---|---|---|
| Idle | Grounded shadow and matte face. Optional slow single light shift during loading only. | Static object and labeled loading status. |
| Selection | Split edges resolve toward target and stay visible. | Static corners, focus outline and Selected label. |
| Press / release | 1–2 pt compression or elevation change, return in place. | Border/label state, optional short haptic. |
| Materialization / projection | Silhouette or local aperture appears, then edges and clean content. | Direct show or short crossfade, visible accessible name. |
| Acquisition / transfer | Lift once, travel between matching anchors, seat in recess. | Source and destination update together, receipt names the object. |
| Activation / resource expenditure | Use one edge trace. The applicable meter segment steps down on confirmed change. | Label and value change, with a persistent receipt if significant. |
| Damage | Short directional mark and soft settle at the affected token. | Damage label and visible outcome, with a static cue. |
| Guard / mitigation | A local arc stiffens, then recedes to shield marker or receipt. | Shield glyph and outcome text. |
| Buff / debuff | Badge resolves into fixed socket with one directional in/out cue. | Status name, expiry if supplied, list access. |
| Targeting | Corners attach and the route outline settles. The turn notch persists. | Static target brackets plus target name and alternative list. |
| Success / failure | Positive snap vs brief recessed stop. Let text name success, miss, failure or retry. | Persistent result and one optional haptic, independent of hue. |
| Critical | Momentary facet rim and brief pause in theatrical replay. | Static emphatic outcome label with no delay. |
| Progression | Path fills toward revealed node and closes one short focus loop. | Node/state labels and route update in place. |
| Encounter transition | Match cut on door, route or actor. Scene and board take sequential ownership. | Short opacity swap or immediate cut, focus restored to next meaningful action. |
| Cinematic reveal | One shot, predicated on available narrative data, no looping. | Skip, quiet equivalent, caption and repeatable inspection. |

Reserve animation for changes the player can interpret. Preview has a distinct dashed contour and wording. Confirmed changes alone get event effects. Coalesce simultaneous effects by actor, dedupe by event ID, and use a concise announcement instead of firing every transient. Freeze offscreen activity, prefer transform and opacity, and cap concurrent decorative effects at two on portrait. A performance profile should target 60 fps with 16.7 ms per frame and record p95 frame time against the real device floor. Keep priority information visible when effects are skipped or interrupted.

## iPhone portrait acceptance targets

Review logical widths 320, 375, 390 and 430 pt, safe-area insets in portrait, 2×/3× raster integrity, one-handed left/right reach, keyboard, VoiceOver and larger accessibility text sizes. The lower thumb band carries one primary commitment action at a time. Keep secondary irreversible actions separated with native confirmation where the product already requires it. Use near-edge horizontal breathing room, at least 44×44 pt for touch with 8 pt preferred separation, and respect bottom safe area. Wrap instead of shrinking copy. A 200% text test should reflow metadata, move optional information to inspection and preserve state and focus. Use 4.5:1 normal text and 3:1 for large text or required graphical boundaries, checked against the effective composited background. Honor system reduced motion and pause/skip decorative playback. Use persistent, accessible text for effects and optional audio/haptics. [Apple accessibility guidance](https://developer.apple.com/design/human-interface-guidelines/accessibility) · [W3C text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [W3C non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) · [W3C animation](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
