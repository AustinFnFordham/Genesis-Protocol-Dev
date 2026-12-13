# Narrative Datapad visual QA

**Browser evidence · 13 December 2026 · Threshold review**

The primary render uses 390 × 844 CSS px. The other portrait sizes are 320 × 700, 375 × 812 and 430 × 932. At the reference size, the resting exploration bands measured **362 px world, 270 px narrative and intent, and 211 px command**, rounded to the nearest unit. The world and command measurements include their top or bottom safe-area study allowances. The Core art box is about 131 px wide. The polished screen gives the prose more room than the initial allocation while maintaining the full-bleed scene.

| Check | Browser result |
|---|---|
| Portrait and safe-space review | 52 rendered scenarios at 2× across four sizes. The checks inspected touch envelopes, Core reading registration, absence of viewport or writer overflow, and keyboard clearance below the Core. |
| Enlarged reading | The reading pane scrolls independently. Its world opening becomes shallower, with location and Aero still in view. At 200% the narrative is 34 px and the textarea is 32 px. Contextual actions and supporting access move into the reading flow. The Core stays reachable and the label moves below its art. |
| Unrestricted intent | A multiline Unicode draft survived context focus, reading expansion, the local Plan preview, and entry expansion and collapse. Context prompts change only the empty-field hint. The browser kept the document at its original scroll position as the passage scrolled. |
| Keyboard | The reference and narrow captures reserve space for a simulated keyboard. The short scene reminder, expanded native textarea, and lower-center Core share the available height. Separately, the browser check exercised the actual native textarea and focus. The physical iPhone keyboard, native viewport behavior and screen-reader testing are still pending. |
| Illumination and art | The ordinary view gives the Core the strong mask. The contextual relay states give it to the independent marker. Separate room, Aero, atmosphere, and marker inspections opened in the Explorer. |
| Contrast | Four 2× render pairs sampled 74 visible text regions against their actual backdrops. Suppressed-ink captures retained the underlying surfaces. Near-solid native text was compared with the corresponding background pixels. The minimum observed ratio was **5.49:1**, on the location label in Encounter. |
| Explorer and owner review | The frame measured the exact primary dimensions at desktop width and displayed its actual smaller size when constrained. State, entry mode, text, and layer picker were exercised. The owner form’s local note was verified with a temporary browser fixture. |

## Actual-size evidence

- [Ordinary exploration](evidence/exploration.png) · [Character-focused dialogue](evidence/dialogue.png) · [Expanded narrative](evidence/reading.png)
- [Environmental interaction](evidence/interaction.png) · [Discovery](evidence/discovery.png) · [Expanded discovery receipts](evidence/discovery-details.png)
- [Player decision](evidence/decision.png) · [Encounter trigger](evidence/encounter.png)
- [Expanded intent](evidence/entry.png) · [390 px keyboard study](evidence/keyboard.png) · [320 px keyboard study](evidence/narrow-keyboard.png)
- [200% narrative](evidence/reading-200.png) · [200% keyboard study](evidence/keyboard-200.png)
- [Browser matrix](evidence/browser-matrix.json) · [Rendered contrast results](evidence/contrast-results.json)

Before production, verify physical safe areas, thumb reach, Safari/WebKit, VoiceOver, Dynamic Type, iPhone keyboard behavior, and localized strings. [Approval record](approval.md)
