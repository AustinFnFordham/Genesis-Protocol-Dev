# UI-06.1 · Mounted console QA

[Side-by-side comparison](comparison.png) · [Interactive endpoints](../../index.html)

Both 390 × 844 portraits use the same scene, fixture, palette, viewport and draft. Captures were rendered with the iPhone 13 portrait profile in desktop WebKit on Windows. Edge ran the same geometry and workflow checks. Physical iPhone Safari, VoiceOver and keyboard behavior remain separate review gates.

| Specimen | Evidence |
| --- | --- |
| Default console | [390 × 844](default.png) |
| Mounted Speak | [Facet Ring](ring.png) · [Lantern Arc](arc.png) · [Arc overflow](arc-overflow.png) |
| Full reply list | [Standard](list.png) · [Enlarged at 320 × 700](list-large-320.png) |
| Retained speech configuration | [Custom wording and placement](custom-configuration.png) · [Published reply](suggested-configuration.png) |
| Workspace and layers | [Split](split.png) · [Cool palette](ring-cool.png) · [Emitter masks](emitter-masks.png) |

## What the browsers checked

- The closed console matches UI-06 dimensions at 320, 375, 390 and 430 CSS px in both engines. Its 390 px portrait is 153.73 CSS px tall. When Speak opens, the original four keys and command button leave the interactive surface, the same chassis stays against the bottom edge, and the Core retains its horizontal center line.
- The Focused response strip meets the transformed chassis directly. The raised control rail, fitted carrier, side braces, central spine and lower sill attach the dial to the surrounding assembly. The carrier is independent artwork with no pointer targets or illumination. In the full list the mounted Core and command rail stay visible, and the complete selected row supplies the reading plane.
- Every tested action around the dial or on its upper rail clears 44 × 44 CSS px, avoids neighbor overlap and stays outside the bottom reserve. The Facet Ring leaves about 32 CSS px of clearance for its lowest primary target at 390 × 844. The 34 px reserve model also passed.
- Back and Escape return focus to Speak and restore the default endpoint. Picking an approach merely updates the full line. Add reply places one verbatim choice into the active sequence. Custom text, target, condition and insertion position survive opening and dismissing the manufactured editor.
- Across the narrow enlarged list the narrative and turn headers remain distinct, the workspace selector stays reachable above the console, and the persistent Add reply control does not cover the scrollable response list.

[Recorded measurements](browser-metrics.json) · [Owner review](../../approval.md) · [Previous Speak study](../QA.md)
