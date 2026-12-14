# UI-06 · Mobile visual QA

The 390 × 844 captures use the iPhone 13 portrait profile in desktop WebKit. The browser uses a 3× device scale with CSS-size image outputs. Edge ran the same interaction and geometry checks. The physical device and VoiceOver remain separate gates.

## Portraits

| Specimen | Capture |
| --- | --- |
| Narrative-focused workspace | [390 × 844](reading.png) |
| Turn-building workspace | [390 × 844](build.png) |
| Expanded narrative during construction | [390 × 844](expanded.png) |
| Context trays | [Speak](tray-speak.png) · [Act](tray-act.png) · [Skill](tray-skill.png) · [Move](tray-move.png) |
| Configured Inspect and custom dialogue | [Inspect and insertion](inspect.png) · [Custom Speak](custom-speak.png) |
| Historical example review | [Turn Plan Review](review.png) |
| Decision and validation | [Branch and fallback](conditional.png) · [Revision with affected row](revision.png) |
| Enlarged text | [Turn construction](build-large-320.png) · [Scrollable Inspect](inspect-large-320.png) |
| Command Core studies | [D20 states](core-d20.png) · [D6 + D8 states](core-dice.png) |
| Ring study | [Previous](ring-existing.png) · [Removed](ring-none.png) · [Mechanical](ring-mechanical.png) |

## Measured console

| View at 390 × 844 | UI-05.3 | UI-06 | Recovered |
| --- | ---: | ---: | ---: |
| Narrative-focused | 161.83 px | 153.73 px | 8.10 px |
| Turn-building and expanded narrative | 155.08 px | 147.33 px | 7.75 px |

The recovery is approximately 5% in both forms. The standard 131.03 px Core in narrative and 121 px Core in compact planning retain their source size. Across 320, 375, 390 and 430 CSS px profiles, the housing reached the lower edge and the five primary control targets cleared 44 CSS px without overlap or breaching the 23 px visual reserve. At 390 × 844 the modeled 34 px reserve provided at least 35.72 px to the bottom of the lowest primary target. Enlarged text retains the original height allowance and separate native Core label.

## Browser-verified interactions

- Independently restored narrative and sequencer offsets of 155 px and 170 px through repeated view switches while retaining the selected activity, active sequence and original 15-step draft.
- Preserved Inspect target, optional player flair and insertion point when the overlay was dismissed, the narrative reopened, and the activity resumed. Insertion landed between the intended steps. The added entry moved later and could be removed without affecting other entries.
- Created a fifth sequence, added a suggested speech line directly from the tray, configured and added multiline custom dialogue, and reached the read-only Submit Plan specimen.
- Confirmed the separate historical examples for a blocked Inspect, a two-case branch with Otherwise, continuation after an interrupted sequence and a stale-context notice. Revising order kept 15 activities and the previous preflight reason.
- Verified keyboard Escape for trays and character access, focus return to the avatar, enlarged modal scrolling with the full Add Activity target inside the housing, and both dice geometry choices.

[Browser measurements](browser-metrics.json) · [Owner and promotion gates](../approval.md)

## Reproduce

From the UI-06 directory, run the browser harness with Node and an installed matching Playwright/WebKit. The existing Playwright location can be passed in GENESIS_PLAYWRIGHT_MODULE.

~~~powershell
node browser-qa.cjs
~~~
