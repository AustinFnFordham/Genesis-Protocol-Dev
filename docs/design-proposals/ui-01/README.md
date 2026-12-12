# Genesis Protocol · UI-01

**Genesis Interface Design System v1.0.0 · Static manufacturing proof · 12 December 2026**

[Open the Design System Explorer](explorer.html) · [Compare the cartridge and overlay candidates](explorer.html#candidates) · [Open the approval record](approval.md)

UI-01 formalizes the direction approved in UI-00. Graphite instruments, warm scene light and restrained projection now have a shared material vocabulary, stable IDs, static states, exact geometry and a versioned export contract. The proof covers the command cartridge and inspection overlay. Each has a procedural finish and a reference-conditioned ceramic finish on the same authored geometry.

| Deliverable | Review |
|---|---|
| 1–2 · Versioned standard and design tokens | [Interface standard](standard.md) · [Machine-readable design system](design-system.json) |
| 3–4 · Material, shape and geometry | [Material library and shape grammar](standard.md#material-library) · [Explorer swatches](explorer.html#materials) |
| 5–7 · Component families, shared primitives and static states | [Component family standard](standard.md#component-families) · [Primitives](explorer.html#geometry) · [State specimens](explorer.html#states) |
| 8 · Updated manifest and manufacturing | [Manufacturing workflow](manufacturing.md) · [Manifest schema v0.2.0](asset-manifest.schema.json) |
| 9 · Qualified ComfyUI environment | [Qualification report](comfyui-proof.md) · [Run evidence](proof/run-record.json) |
| 10 · Layered button and overlay candidates | [Layer inspector](explorer.html#anatomy) · [Cartridge A](manifests/cartridge-a.json) · [Cartridge B](manifests/cartridge-b.json) · [Overlay A](manifests/overlay-a.json) · [Overlay B](manifests/overlay-b.json) |
| 11–12 · Design System Explorer and mobile QA | [Portrait preview](explorer.html#mobile) · [Visual QA](mobile-qa.md) |
| 13–14 · Decisions, open issues and recommended collection | [Approval and next production collection](approval.md) |

The original [UI-00 review](../ui-00/review.html), historical sources, proposed motion language and Forge architecture remain the milestone archive. The Explorer runs as local static files, with its two sample objects composed from individual layers and native HTML. Exact workspace lineage begins at the UI-00 commit `69653a6`.

The owner approval gate covers the reference specimens, finish, and manufacturing rules before additional families are produced.
