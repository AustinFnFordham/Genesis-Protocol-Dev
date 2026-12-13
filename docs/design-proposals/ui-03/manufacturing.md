# UI-03 manufacturing and provenance

The collection uses the existing controlled Forge approach. Graphite body and ceramic lip are procedural vector planes on original geometry. Finish B adds the established conditioned ceramic coupon to the Core and tactical collars. The Explorer's two-up comparison keeps geometry, native content and illumination fixed.

## Recipe

1. [catalog.json](catalog.json) gives the stable family IDs, silhouette keys, fixture words, object dimensions and semantic color references.
2. [forge/manufacture.py](forge/manufacture.py) generates the transparent SVG planes, manifest and offline Explorer data. Python and the Pillow installation used by the existing Forge supply the crop. All assets are local. To regenerate, run `python forge/manufacture.py` from UI-03.
3. The Finish B plane samples (250, 126) to (506, 254) from the [conditioned ceramic coupon](../ui-01/proof/references/conditioned.png), derives a neutral 224 × 112 high-pass grain, and clips it to the registered collar. Its SHA-256 is in the manifest. The existing proof lineage is in the [run record](../ui-01/proof/run-record.json).
4. The renderer adds native words, numbers and original DOM-based glyphs above the art. The manifest and Explorer use the same registration data. An emitter file supplies independent tinted RGB with transparent exterior. Opacity is set at composition time and the file can be inspected at full strength.
5. Each SVG has the matching master viewBox. Use uniform containment to preserve the tactical, die and Core silhouettes. This milestone does not derive raster slices from these masters. Existing nine-slice cartridges and overlay packs retain their earlier contracts. Rasterization or stretch recipes for new assets require their own proof.

## Records

The [v0.4 schema](asset-manifest.schema.json) describes vector planes and optical registration. The [manifest](asset-manifest.json) records each digest, ordered path, reading plane and optional socket bounds, family ID, variant, reference dimensions, source recipe and candidate status. Every shape is locally authored for this collection. The earlier artwork and manifests remain available by their existing paths. No external game asset is included.
