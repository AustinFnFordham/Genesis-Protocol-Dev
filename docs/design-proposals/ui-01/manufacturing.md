# Static manufacturing and manifest standard

**Genesis Interface Design System v1.0.0 · Manifest v0.2.0**

This extension keeps the [UI-00 manifest](../ui-00/asset-manifest.schema.json), naming rules and Character Visual Forge untouched. The static revision retains their stable ID/revision, bounds, anchors, layers, slots, scaling, fallback and lineage contract. Its new fields pin the design system, candidate, canonical outline, touch ownership, state overlays and density exports. Existing v0.1 manifests remain readable by their existing consumers.

## Manufacturing flow

1. Confirm the family record, stable ID, measured silhouette, anchor set, state scope and touch ownership.
2. Compare swatches using the same upper-left light, material range and visual scale. Pull the material recipe by ID.
3. Author the exact polygon and shape layers first. Use ComfyUI reference conditioning for text-free surface detail when valuable. Pass the result through the authored mask. Keep geometry, registration and spacing deterministic.
4. Export the registered planes as sRGB straight-alpha PNGs at 2× and 3×. Use per-layer checksums and density metadata. Keep the optional illumination mask white RGB with the alpha channel supplying coverage. Alpha 0 is off and 255 is full.
5. Bind live labels, glyphs, states, focus and interactions at native or composition level. Apply each content socket's reading measure and target. Record responsive parts and fixed cut corners using the logical slice values.
6. Validate actual dimensions, per-density alpha parity across finish variants, readable default and all applicable state treatments, contrast and mobile layout. Use dark, light and transparency backgrounds. Review candidate A/B at actual size before publishing.
7. Record owner approval against an exact checksum and revision. Advance an approved pack pointer only after review. Preserve prior review and rollback evidence.

## Manufacture the proof from saved inputs

From the UI-01 directory, use the existing Python interpreter with Pillow.

```powershell
python forge/render_layers.py
python forge/manufacture.py --write
python forge/manufacture.py
```

The renderer accepts an optional `--sample` argument for a different review texture. Related candidates must preserve the documented center crop and tonal process or record a new recipe revision. The proof uses the retained source PNG under `proof/references/`, so the layer export step requires neither API access nor model weights. Re-running the [ComfyUI graph](comfyui-proof.md) qualifies generation upstream.

## Package controls

- Manifest `geometry.outlinePt` describes the authored silhouette inside the full visual canvas. `scaling.sliceInsetsPt` protects the corners. It maps to percentage cuts in the Explorer's raster border-image so the same logical slices apply at both export densities.
- At a given density, finish A/B have the same alpha and use the same non-housing exports. B adds sampled ceramic detail only where the housing is exposed. Surface detail is high-pass filtered, remapped to the existing tones, and rendered on the same physical scale in both independently exported objects.
- `anchors` use normalized top-left coordinates. Native slots bind by name. The right-edge illumination has its own alpha and tint. The Explorer preview can show it independently against a checkerboard.
- The design catalog and schema reserve motion-compatible layer addresses. Static export carries zero timelines, animation frames, particle assets, or gameplay content.
- Future promotion verifies export files exist inside their pack, schema version is supported, binary hashes and real alpha match, IDs/orders are unique, mask semantics and density math are correct, and provenance and approval resolve. Mixes of approved geometry and an unapproved finish remain candidates.
- The local proof is PNG-based and intentionally small. Assess compressed transfer bytes and decoded texture cost separately in a production host. Retain the verified PNG masters if a later renderer adopts another alpha-capable container.

[Manifest schema](asset-manifest.schema.json) · [Cartridge B manifest](manifests/cartridge-b.json) · [Overlay B manifest](manifests/overlay-b.json)
