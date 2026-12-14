# Fitted Speak console visual QA

[Default and Speak at 390 × 844 CSS px](comparison.png) · [Assembly at 3×](assembly-3x.png) · [Playwright measurements](browser-metrics.json)

## Geometry and finish

Reviewed the monochrome assemblies and their exploded and registered variants before applying material. The paired top and bottom shoulder cuts follow the Core diagonals. Matching rows carry the same silhouette and visual mass on both sides. The six-position study uses 87.21% of the master canvas and keeps the smallest side hit area at about 45.95 CSS px at a 320 px viewport. The mid-row and diagonal seams measure 4 and 4.5 px respectively at the 390 px reference. Compared with the four- and eight-position studies, the six-position family fits all five published approaches and Own words while maintaining the 44 px target threshold. [Assembly studies](../../README.md#geometry-gate)

Viewed the assembled finish at actual size and at 3× beside the stock console. The ceramic grain and upper-left bevel lighting are consistent across corresponding contours. Each key contributes a portion of the perimeter. The recessed reading faces, thin trim and contact shadow give the keys depth while keeping the native glyphs and labels visually seated. The Core retains the strongest silhouette and the selected key gains the clearest state cue. Physical material fidelity remains part of owner review. [1× assembled surface](assembly.png) · [Bevel](layer-bevel.png) · [Material](layer-material.png) · [Emitter mask](layer-illumination.png) · [Native registration](layer-native.png)

## Browser verification

Desktop WebKit 26.4 and Edge 159.0.4402.55 passed the mobile-profile checks at 320 × 700, 375 × 812, 390 × 844 and 430 × 932 CSS px. Seven hit rectangles meet 44 × 44 CSS px and do not overlap. Glyph and label ink lies within the registered envelopes. The Core stays centered, the preview lands directly above the assembly, and the bottom inset honors the 23 px baseline and a simulated 34 px inset. Returning to the default console restores the original geometry, focus and workspace scroll. [320 px portrait](speak-320.png) · [Default portrait](default.png) · [Speak portrait](speak.png)

Published text was compared verbatim in focus, All replies, configuration and insertion. Checks covered direct placement in the active sequence, optional written configuration, preservation of unrestricted custom speech including whitespace, conditions and placement, and access to existing Act, Skill and Move trays. The enlarged-text fixture uses the complete, scrollable expanded list at 320 px. [Expanded replies](all-replies.png) · [Configuration](configure.png) · [Own words](own-words.png) · [Enlarged text](enlarged-320.png)

Contrast was sampled at 390 px in all four assembled themes. The harness held layout fixed, suppressed native ink, and compared its computed foreground to every rendered background pixel in each visible ink rectangle. The lowest measured ratios across both engines were 6.57:1 for text and 4.30:1 for glyphs. The acceptance thresholds were 4.5:1 and 3:1 respectively.

Themes reuse every plane’s geometry and keep the environment grade fixed. [Default](theme-default.png) · [Cool](theme-cool.png) · [Warm](theme-warm.png) · [Monochrome](theme-mono.png)

## Export and provenance verification

The Forge verified 56 registered SVG planes, 14 transparent straight-alpha sRGB PNGs at 2× and 3×, seven matched wireframes and the monochrome partition masks. Standalone plane files share a 390 × 184 viewBox and contain no native text. Runtime and export use the same contours and plane order. Scaling is uniform and requires no slicing. Geometry, qualified material inputs, reference digests, output hashes and content sockets are recorded. [Asset manifest](../asset-manifest.json) · [Reference record](../reference-record.json)

## Remaining owner gates

Review the physical iPhone portrait fit and trim under Safari, including true safe-area insets and sunlight legibility. Verify VoiceOver order and announcements, text enlargement with device settings, touch reach and focus restoration. The owner’s fitted geometry and manufacturing review is pending. Release promotion requires a separate decision. [Owner record](../../approval.md)
