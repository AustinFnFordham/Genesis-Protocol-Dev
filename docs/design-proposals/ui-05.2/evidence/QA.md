# UI-05.2 · Visual QA

## Browser result

Edge Chromium, Windows, local files, portrait emulation. The standard and enlarged fixture text modes were checked at 320 × 700, 375 × 812, 390 × 844 and 430 × 932. The enlarged mode preserves the inherited larger reading and writing treatment and uses separate expanded native ink surfaces for console labels. The mode is a rendered specimen for large text. Native iPhone Dynamic Type and Safari zoom remain separate checks.

| Actual CSS viewport | UI-05.1 console | UI-05.2 console | Returned to scene and reading tracks |
| --- | ---: | ---: | ---: |
| 390 × 844 resting / dialogue / writing | 207.83 px | 161.83 px | 46.00 px |
| 390 × 844 proposal / sequencer / review / revision | 186.73 px | 155.08 px | 31.66 px |
| 390 × 844 enlarged text | 170 px | 168 px | 2 px |

Measurements use CSS box geometry and retain fractional values before computing differences. The world and workbench share the recovery in narrative views. Planning maintains the inherited fixed world strip and returns the height to the workbench. The decorative surface closes the perceived gap below the console and reaches the viewport bottom to within CSS subpixel rounding.

- **Registration and safe area.** Fifty-six viewport, state and text combinations checked the bottom edge, previous console footprint, touch rectangle collision, minimum key size, and key ink against its registered well. The initial checks exposed larger labels crossing the original well. The final treatment uses the wider native reading strip at enlarged text size and preserves stroke and copy. The 34 px reserve model cleared the bottom control bounds. The screen preserves the native writer.
- **Hierarchy and anatomy.** The dark seat, body, face trim, contact shadow and emitter remain distinct in all four themes. The Core carries the active lighting cue. The flanks carry low emitter levels and a selected lens has a persistent visual shape and an exposed pressed state. Off and All Accents render as inspection overrides.
- **Exact-theme comparison.** The resting fixture holds the world, body, input, console, Core and key geometry, labels and state constant across all four captures. The semantic strip repeats the same warning, destructive, confirmation, focus and disabled specimens across the palettes. It keeps a triangle, paired rules, check, focus outline and slashed/dashed treatment distinct in monochrome.
- **Rendered contrast.** Paired ink and background captures at 2× sample actual rendered backdrop beneath full-coverage pixels. The 244 measured regions span six states in four palettes and include the console keys, Core labels, representative headings, scene copy, dialogue, structured action text, plan words, revision text, avatar telemetry and character destinations. The lowest sampled contrast was 7.29:1 on Aero’s HP text in the monochrome overlay. See [contrast and alpha evidence](contrast-and-alpha.json). Focus and other semantic shapes were inspected separately from text contrast.
- **Transparency and scale.** All 15 exported key planes rendered into a transparent browser plate at 4× source dimensions. Each contained nonempty art and transparent corners. Shared view boxes and anchored CSS stacking maintain registration across viewport widths. Source-shape artwork scales proportionally and native hit rectangles retain their independent geometry. The fixed instrument keys and console use proportional layers and native reflow. Legacy slice settings stay in their respective asset records.
- **Access and interaction.** Browser checks exercised the Investigate and Movement lenses, freeform draft carryover, the existing sequencer-to-review route, the noncommitting Submit Plan specimen, the expandable writer, the avatar dialog, all six destination rows, and Escape focus restoration. Explorer checks covered theme and state counts, viewport changes and isolated emitter inspection.

## Portrait captures

| Scene or state | Capture |
| --- | --- |
| Resting Narrative Datapad | [390 × 844](reading.png) |
| Dialogue with Wick | [390 × 844](dialogue.png) |
| Freeform intent | [390 × 844](writing.png) |
| Proposed actions | [390 × 844](proposals.png) |
| Four-sequence Turn Sequencer | [390 × 844](sequencer.png) · [390 × 844 at 2×](sequencer-2x.png) |
| Turn Plan Review | [390 × 844](review.png) |
| Preflight revision | [390 × 844](revision.png) |
| Character Access | [390 × 844](character.png) · [320 × 700 enlarged](character-large-320.png) |
| Exact resting comparison | [Genesis Default](theme-default.png) · [Cool metallic](theme-cool.png) · [Warm metallic](theme-warm.png) · [Monochrome accessibility](theme-mono.png) |

[Browser measurements](browser-metrics.json) · [Contrast and transparent margins](contrast-and-alpha.json) · [Owner and device gates](../approval.md)

## Reproduce

From the UI-05.2 directory, run the built-in Node browser harness with Edge installed. The contrast pass uses the same local Pillow tooling as UI-05.1 and writes intermediates to a temporary directory. The browser files require no new dependencies.

~~~powershell
node forge/browser-qa.cjs
$env:GENESIS_CONSOLE_PIXEL_DIR = Join-Path $env:TEMP 'genesis-ui052-pixels'
node forge/browser-qa.cjs --pixels
python forge/pixels.py $env:GENESIS_CONSOLE_PIXEL_DIR
~~~
