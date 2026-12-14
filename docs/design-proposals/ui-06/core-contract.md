# UI-06 · Command Core mounting and future roll contract

## Mechanical mounting

| Treatment | Visual finding |
| --- | --- |
| Previous ring | The bright continuous edge separates the Core clearly. At the shorter console height, the visible arcs compete with the radial keys. |
| Removed ring | The center becomes quieter and retains the Core's own shadow. The chassis has less visible bearing depth. |
| Mechanical ring | A dark bearing, layered contact edge and two muted fasteners support the raised body. The Core owns focus and emission. This is the lead review treatment. |

The mount is an independent decorative layer between the chassis and the Core. It has no hit target, glow vocabulary, resource or game-state meaning. The ring comparison applies the same command state, console dimensions, material palette and light level. [Installed specimens](index.html#mounting)

## Static roll stages

1. **Normal command.** The registered UI-03 Facet remains a command instrument, with its own glyph and native label.
2. **Authorized request.** The published checkpoint specifies who rolls and its purpose/formula. The specimen gives the Core the request cue.
3. **Materialized dice.** Housing and geometry remain separately registered. An unknown face reads as pending.
4. **Recorded result.** Independent native numerals and a textual breakdown show the fixed fixture. The faces, formula and total are review examples.
5. **Return.** The command label, focus and illumination reflect the published next state.

The existing combat checkpoint reads an ordered list of dice with side counts. The pinned dice parsing tests cover D6/D8-style formulas in addition to D20. The shelf shows D20 and a D6 + D8 pair to test persistent geometry and reading at scale. The UI-03 D20 housing and UI-05.2 Core material/emitter templates are reused. The neutral D6 and D8 outlines are original procedural geometry for this static specimen. Values and labels are separate native ink. [Checkpoint rendering at 16b4750](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/16b4750445ed34b31093b879983e1555204d5983/development/combat_slice/play_src.html#L207) · [Formula tests](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/16b4750445ed34b31093b879983e1555204d5983/.claude/skills/litrpg-dice/test_roll.py) · [UI-03 objects](../ui-03/catalog.json) · [Core palette/source digests](../ui-05.2/forge/manifest.json)

## Proposed Animation Forge interface

- **Inputs.** The authoritative binding supplies the published checkpoint ID and context, actor and roller ownership, purpose, ordered die geometry, requested formula, and explicit current state. The result independently supplies its receipt, authoritative faces and modifiers/total, visibility and the next command state when published. A visual adapter should consume only authorized public fields.
- **Registration.** The Facet housing and mounting bearing remain independent of the well mask, the die planes, contact shadows, emission, face numerals, native labels and accessible status. Maintain a stable Core box, stage anchors, protected well and untouched neighboring targets. Move detailed multi-die text out to the reading surface when capacity is exceeded.
- **Authority and recovery.** Rendering begins from the published request. A waiting presentation has no final faces. Once the result is available, future motion can settle on the supplied faces. Repeated receipts play deterministically or stay settled. If the context changes, a request expires, or the client reconnects, the current authoritative view wins. A read surface can retain any permitted receipt. Reduced-motion presentation jumps between the same static states, with readable text and stable keyboard focus.
- **Acceptance.** Verify identical authoritative readouts with motion off and on, multiple side counts, mixed dice, unknown/missing shapes with a native fallback, delayed and duplicate receipts, appropriate masking, safe area, and the transition back to the published command. An independent approval will be needed for animation, physical-device performance and release inclusion.
