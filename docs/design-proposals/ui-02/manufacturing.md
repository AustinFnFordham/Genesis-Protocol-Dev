# UI-02 manufacturing and provenance

The collection uses the existing [Asset Forge qualification](../ui-01/comfyui-proof.md), [static manufacturing standard](../ui-01/manufacturing.md) and [content registration](../ui-01/button-registration.md). The UI-01 conditioned graphite coupon is the material source for the two new Finish B housings. The original cartridge and inspection Finish B exports are resolved directly. Quiet forms use Finish A authored color ramps. All new silhouettes use deterministic contour, shadow, well, rim and emitter geometry. The receipt, status and tooltip reuse the same manufacturing primitives with different exclusion bands.

The [catalog](catalog.json) records the canonical bounds, fit, treatment, material recipe and layout family. [Manifest schema v0.3.0](asset-manifest.schema.json) extends the existing version with batch, registration revision, per-edge reading insets and illumination treatment. Paths in a manifest are relative to the shared `docs/design-proposals` package root, so unchanged UI-01 files and UI-02 exports resolve without copying layers. The v0.2.0 schema and its manifests remain the record for the first proof.

## Layers and exports

- Five art planes at 2× and 3× use the same registered canvas: contact shadow, housing, recessed well, rim, and emission. Exports use sRGB straight-alpha PNG. The emitter is white RGB with coverage in alpha and local tint supplied by the Explorer. The lab can isolate that alpha plane.
- Native glyph, label, status, content, focus treatment, and rectangular target remain independently addressable. Their anchors are nominal guide points and the registered reading region is the final layout constraint. The large-text cartridge uses the existing UI-01.1 simplified rim. Each new shell has fixed slice margins documented in its manifest.
- The verification step checks all export dimensions, transparent corners, sRGB records, nonempty alpha, emitter containment, layer ordering, anchor/slot existence, candidate status and digest parity. It checks the 110 new PNGs and 20 inherited layer references. The two inherited geometries retain the conditional 18/20 pt slices.
- The browser composes the registered sources with density-aware slicing. Native fallback uses the same content bindings and nominal target, with the art masked out over an opaque base.

To regenerate the exact local pack from the recorded source and verify it, use the existing Python/Pillow environment from this directory.

```powershell
python forge/manufacture.py --write
python forge/manufacture.py
```

## Reference artwork and lineage

Both background plates are byte-identical copies from the December Watch Post art review under `C:/Users/Austi/.codex/visualizations/2026/12/08/01a256a8-d39c-78a0-ba1b-a86cebe22e6e/genesis-art-review`. They are contextual scene references for the Explorer and stay outside the component packs.

| Review scene | Original filename | SHA-256 |
|---|---|---|
| [Lantern room](scenes/current-room.webp) | `current-room.webp` | `e025b62bc87f5a28644559d92fe4d9fe44aeff191b06478c219289abe91ffa03` |
| [Exterior at dusk](scenes/watch-post-dusk.webp) | `watch-post-dusk.webp` | `146a21af86f947ecec2d539fc24d26af80b0380d22f4f7da7c40e80b20c7c168` |

The [UI-01 source run record](../ui-01/proof/run-record.json) preserves the conditioned texture, model digests and generation log used here. The Forge reads its retained sample and renders local geometry. Release review should confirm all material and reference art rights for the exact deployment use.
