# UI-06.1 · Actual-size Speak review

The standard portraits are 390 × 844 CSS px from WebKit’s iPhone 13 profile on Windows, with a 3× browser device scale. The captures are CSS-sized for review. Desktop Edge ran the same interaction and geometry checks. These results establish browser behavior. Physical Safari, VoiceOver, native keyboard behavior and tap comfort remain separate.

| Specimen | Capture |
| --- | --- |
| Facet Ring | [Default](ring.png) · [Cool metallic](ring-cool.png) |
| Lantern Arc | [Four primary positions](arc.png) · [Fifth response](arc-overflow.png) |
| All replies | [390 × 844](list.png) · [320 × 700 enlarged](list-large-320.png) |
| Configuration | [Published reply](suggested-configuration.png) · [Custom line and placement](custom-configuration.png) |
| Workspace | [Split with independently scrollable regions](split.png) |
| Registration | [Independent emitter masks](emitter-masks.png) |

## Verified

- Both radial treatments retain the exact UI-06 command, Core and side-key rectangles at 320, 375, 390 and 430 CSS px. Every tested spoke target is at least 44 × 44 CSS px, with no overlap. The workspace selector sits below the identity area.
- Focusing all five stations displays every published response exactly. The list includes all five full sentences in source order. The Lantern Arc can reach its fifth reply through More replies and retains that selection when moving from the list back to the dial.
- Opening and focusing the dial leaves the draft intact. Add reply inserts one unchanged published choice into the selected sequence. Custom editing preserves multiline text, spacing, destination, insertion position and an optional condition after dismissal and after opening another published configuration.
- Narrative and sequencer retain their separate scroll positions through Split and Turn. The open activity row survives the round trip. The Core still opens Review, and Edit order appears while reviewing. The prior Act, Skill and Move trays still open with their source choices. The original UI-06 browser suite also passed in both engines.
- All four theme palettes render the exact same dialogue. The environment’s grade is stable across themes. Emitter-mask inspection keeps the native geometry and controls independently attached. Enlarged text defaults to the full list with a persistent action footer.

[Browser geometry and workflow evidence](browser-metrics.json) · [Owner review gates](../approval.md)

## Reproduce

From this directory, run the Node harness using the workstation’s existing Playwright package, matching WebKit browser and Edge. GENESIS_PLAYWRIGHT_MODULE can point to an installed Playwright module.

~~~powershell
node browser-qa.cjs
~~~
