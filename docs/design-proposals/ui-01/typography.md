# UI-01.1 typography specimens

The interface uses two contrasting roles. A system sans carries verbs and continuous prose. The serif supplies the inspection and identity voice on large, quiet headings. The typography sheet shows three button weights on the same label. Weight 650 is the reference for clear, stable action reading on graphite. It retains more counter space than the 750 specimen and holds a stronger hierarchy than 500. Browser weight selection can vary with available local system fonts.

| Role | Font stack and weight | Default / minimum logical pt | Case, tracking and line height |
|---|---|---:|---|
| Button label | System UI sans, 650 | 16 / 15 | Sentence case. +0.01 em. 1.25. Never shrink to force a fit. |
| Narrative | System UI sans, 400 | 17 / 16 | Natural sentence case. Default spacing. 1.48. |
| Item and character title | Georgia, Times New Roman, serif, 400 in the Explorer | 28 / 24 | Preserve authored capitalization. −0.018 em. 1.14. |
| Overlay heading | Georgia, Times New Roman, serif, 400 in the Explorer | 24 / 20 | Sentence case. −0.02 em. 1.16. Styles apply to the primary heading, with body and side metadata in the sans. |
| Telemetry | System UI sans, 630 | 16 / 15 | Sentence-case label. Default spacing. Tabular numerals. 1.30. |
| Technical metadata | System UI sans, 550 | 13 / 12 | Compact uppercase for optional short identifiers. +0.07 em. 1.35. Preserve full accessible words. |
| Navigation | System UI sans, 620 | 15 / 14 | Sentence case. Default spacing. 1.30. |
| Status indicator | System UI sans, 630 | 14 / 13 | Sentence case. Default spacing. 1.35. Pair a glyph and a visible word. |

The sizes above are base review values. At enlarged text, preserve relative hierarchy and use natural-height rows. Telemetry can wrap between its label and value. Labels in native controls use system accessibility sizing. In the prototype, the laboratory's enlargement option renders 32 pt button labels at the original logical device width. This tests reflow under a larger display request while the in-game native typography stays a release verification item. [Apple Human Interface Guidelines on typography](https://developer.apple.com/design/human-interface-guidelines/typography)

## Font sourcing and promotion

The Explorer resolves local system fonts through CSS and ships no font files. On iOS, use platform-native font APIs when evaluating the system sans and serif. A native font choice must pass optical, fallback, localization and Dynamic Type review on the supported devices. Before bundling or converting any chosen typeface, record the exact font file and version, source, rights for the intended app/web distribution, required attribution and any modification or redistribution conditions. Do not treat availability in the operating system as app embedding permission. [Apple system typography guidance](https://developer.apple.com/design/human-interface-guidelines/typography) · [Microsoft font redistribution FAQ](https://learn.microsoft.com/en-us/typography/fonts/font-faq)

[Open the rendered typography sheet](explorer.html#typography)
