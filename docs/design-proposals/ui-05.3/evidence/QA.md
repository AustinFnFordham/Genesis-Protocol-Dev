# UI-05.3 · Portrait evidence

**WebKit 26.4 on Windows with an iPhone 13 portrait profile · 390 × 844 CSS px · device scale factor 3.** The links below open the 390-pixel-wide review captures. The Character Access 3× export retains the 1170 × 2532 raster. Edge 159.0.4402.55 ran the same checks separately.

## Same watch post across themes

| Genesis Default | Cool metallic | Warm metallic | Monochrome |
| --- | --- | --- | --- |
| [390 × 844](theme-default.png) | [390 × 844](theme-cool.png) | [390 × 844](theme-warm.png) | [390 × 844](theme-mono.png) |

The comparison uses the same scene, frame and state. Browser checks temporarily hide the interface text and location marker inside the world region, then compare the interior pixels against the UI-05.2 Genesis Default scene. Both engines produced exact matches for all 16 combinations of four themes and four views (rest, dialogue, sequencer and review). The world geometry, workbench geometry, console envelope and Core face were equal to their UI-05.2 counterparts in each comparison. The comparison excludes the outer one CSS pixel to avoid subpixel compositing with adjacent interface surfaces. The same warm lantern, reflections, scenery and Aero appear in every palette.

| Additional view | Capture |
| --- | --- |
| Wick dialogue | [390 × 844](dialogue.png) |
| Four-sequence Turn Sequencer | [390 × 844](sequencer.png) |
| Turn Plan Review | [390 × 844](review.png) |
| Required revision | [390 × 844](revision.png) |
| Character Access | [390 × 844](character.png) · [1170 × 2532 at 3×](character-3x.png) |
| Enlarged Sequencer | [320 × 700](sequencer-large-320.png) |
| Enlarged Character Access | [320 × 700](character-large-320.png) · [320 × 560 scrolled to the last destination](character-scroll-320.png) |

## Targeted checks

- **Geometry and lighting.** The housing reaches the lower edge. The five primary touch bounds stay distinct and measure at least 44 × 44 CSS pixels. At 390 × 844 the visual comparison preserved the prior console footprint and Core face exactly. The 34 px reserve model cleared the touch bounds in the tested settings. The Core and radial keys still use independent material, trim and emission layers, with the established semantic state bench in the Explorer.
- **Native text and authority.** The fixture retains all five replies. The selected reply opens a draft and preserves previously authored text. The browser followed writing, proposals, sequencing and review, retained authored whitespace, and confirmed that activating the review specimen leaves the plan uncommitted. Revision leads to the original reason and available prerequisite. Scene affordances exclude combat commitment and dice checkpoints.
- **Character Access and enlarged text.** Actual browser interaction verified portrait entry, an accessible dialog name, six destination rows, native Close, Escape and return-to-avatar focus. At 320 px, row copy wraps inside each housing and the list scrolls while Close stays in place. The visible labels and resources remain independent of the portrait and slice layers.
- **Manufactured layers.** Browser rendering verified the existing registered 2× and 3× Modal and Dismiss sources as separate border-image planes. The prior Forge and UI-05.2 palette inspection remain available. All 68 measured text regions across the four overlay palettes cleared 4.5:1 against the rendered backdrop. The lowest was 9.09:1. [Overlay contrast samples](overlay-contrast.json)

[Browser metrics and modal accessibility structure](browser-metrics.json) · [Portrait and housing provenance](../art/provenance.json)

## Remaining gates

The browser results establish portrait geometry and cross-engine behavior on the workstation. A physical iPhone still needs Safari/WebKit home-indicator, native keyboard and visual viewport checks, density and slicing inspection, handheld contrast and large-text evaluation. VoiceOver spoken reading order, rotor behavior and focus return remain device checks. Artwork licensing and exact package approval remain release gates. [Owner record](../approval.md)

## Reproduce

From the UI-05.3 directory, run the QA harness with the workstation's installed Playwright package and its matching WebKit browser. An alternate Playwright install location can be passed through GENESIS_PLAYWRIGHT_MODULE. The local contrast pass uses the existing Pillow dependency for image analysis.

~~~powershell
$env:GENESIS_CONSOLE_PIXEL_DIR = Join-Path $env:TEMP 'genesis-ui053-pixels'
node browser-qa.cjs
python measure-pixels.py $env:GENESIS_CONSOLE_PIXEL_DIR
~~~
