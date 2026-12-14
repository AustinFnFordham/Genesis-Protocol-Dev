# Fitted Command Console visual QA

[Default and Speak at 390 × 844](comparison.png) · [Act](act.png) · [Skill](skill.png) · [Move](move.png) · [Turn Sequencer](sequencer.png)

## Narrative and composition

The narrative owns the full framed reading region. The Turn Sequencer opens in its own framed workspace from the small corner button beside Character Access. At 320 px the header still fits and Speak leaves more than 215 px for the narrative frame. The original scene art and warm scene grade carry across the interface themes. [320 px Speak portrait](speak-320.png) · [Default portrait](default.png) · [440 × 956 Speak portrait](speak-440.png)

Each of the four contextual keys replaces the default console face. The tapered shoulder, centerline and lower lip continue through every state. Act, Skill and Move use four positions. Speak retains the six complementary controls with its native reply readout mounted directly above. Skill’s vacant fourth position is physically present and inactive. The stock controls return on Back or Escape. [Assembled Speak surface at 3×](assembly-3x.png) · [Housing, material and mask geometry](../../README.md#geometry-gate)

The eight-position assembly uses the same Core and is available for dense menus at widths of at least 420 px. The browser harness mounts eight existing fixture choices to exercise that rule independently of the live specimen’s published menus. At 320 px the same set switches to a paged six-position assembly. All options lists the complete set at either width.

## Browser verification

Desktop WebKit 26.4 and Edge 159.0.4402.55 exercised 320 × 700, 375 × 812, 390 × 844, 430 × 932, 440 × 956 and 489 × 1062 CSS px. The wider 489 px case represents the space a 440 px-wide device can report at 90% page zoom. The harness verifies that the portrait fills each viewport and that the Speak chassis sits flush with the bottom of the portrait. The Speak target rectangles clear 44 × 44 CSS px, remain independent and contain the native glyph and label within the protected registration envelopes. The rim uses a 10 px baseline at the bottom and honors both the actual safe-area environment value and the modeled 34 px inset. The framed story holds its scroll position across command changes. Returning from the Turn Sequencer restores the reading workspace.

Checks covered complete published replies, direct insertion into the active sequence, editor configuration, restoration of unrestricted custom speech and placement, keyboard return focus, fitted Act and Move insertion, Skill configuration, and eight-position paging on resize. [Published replies](all-replies.png) · [Configuration](configure.png) · [Own words](own-words.png) · [Enlarged text](enlarged-320.png)

Contrast sampling held the layout fixed and measured computed native ink against the rendered background across the four assembled themes at 390 px. Each engine enforced 4.5:1 for text and 3:1 for glyphs. [Measurements](browser-metrics.json) · [Default](theme-default.png) · [Cool](theme-cool.png) · [Warm](theme-warm.png) · [Monochrome](theme-mono.png)

## Export and provenance

The Forge verifies 152 registered SVG planes, 38 transparent sRGB material PNGs at 2× and 3×, and 19 matching wireframes. The four-, six- and eight-position shapes use the same qualified graphite coupon, coordinate system and Core. This revision reuses the original Genesis chassis styling and environmental artwork. [Asset manifest](../asset-manifest.json) · [Reference record](../reference-record.json) · [Isolated bevel](layer-bevel.png) · [Isolated emitter](layer-illumination.png) · [Native sockets](layer-native.png)

## Remaining review

Physical iPhone Safari and VoiceOver checks remain pending, including actual insets, touch reach and reading order. The fitted geometry and visual finish await review. Release promotion is a separate decision. [Owner record](../../approval.md)
