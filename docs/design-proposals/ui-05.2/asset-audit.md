# Recolorability and mask audit

## Theme contract

[theme-tokens.json](theme-tokens.json) defines palette values and indexed roles. The shared roles provide texture, semantic states, shadows, and native typography. The browser assigns semantic CSS properties and renders registered palette templates. Environmental grading changes the existing scene image as its own plane. Four palettes use the same geometry, layer order, typography, content, viewport and state for the resting comparison.

| Role | Runtime use |
| --- | --- |
| Material | Neutral shell value ramp from reflective shoulder through graphite and ceramic to deepest recess |
| Texture | Low-opacity diagonal grain, kept independent of trim and emission |
| Metallic | Highlight, midtone and oxide/shade trim |
| Decoration | Quiet printed accent and dividing edges |
| Reading | Text, supporting ink, raised reading plate and protected well |
| Illumination | Primary independent Core emitter and secondary independent key emitters |
| Interaction | Focus outline and selected reading surface |
| Semantic | Warning, destructive, confirmed and disabled |
| Shadow | Bearing/contact shadow and ambient overlay shadow |
| Environment | Source plate grade and composition vignette |
| Typography | Shared native system sans and Georgia family stack |

The state bench repeats the same glyph and label per state for each palette. Warning keeps its triangle and single rule. Destructive keeps explicit Discard copy, a trash glyph and a double rule. Confirmation uses its check. Focus carries a surrounding outline. Disabled uses a slashed glyph, dashed rule and dark emitter. Monochrome retains those cues. The reading and state treatments resolve separate tokens from decorative accents.

## Asset audit

| Source | Baked information | Treatment in this review | Derivative needed for wider adoption |
| --- | --- | --- | --- |
| [UI-03 Core Facet Finish A](../ui-03/assets/core-facet) | Color values repeat in individual already-registered SVG housing, ceramic, well, trim, socket, shadow and emission planes. | The compiler maps named source values to material, trim, well, shadow and primary emission roles. Shape, view box, paint order, masks and native anchors come from the original files. | None for these four Finish A specimens. Use separate swatches in new source files for easier inspection. |
| [UI-03 Core Facet Finish B](../ui-03/assets/core-facet/material-b.svg) | Baked conditioned grain/value data mixed with plate color. | Preserved in the original Finish B comparison. UI-05.2 uses Finish A. | Bake a luma-matched neutral grain plate and compare against the original conditioning before binding themes to Finish B. |
| [Console Instrument Keys](forge/keys) | The default SVG exports resolve their palette values at manufacture time. | Browser paints independently tintable shadow, housing, trim, well and secondary emitter layers from the registered templates. Labels and glyphs remain native. | The reusable source formulas already provide the derivative path. Raster production exports would need separate layer, edge and scale acceptance. |
| [UI-03 structured objects](../ui-03/assets) | Token identity/faction, action housing, initiative and resolution can carry baked pigments in their own planes. | Small action housings are neutralized in this composition. Original identity planes are preserved in the chromatic comparisons and displayed in grayscale in the monochrome specimen. Authored state text and native glyphs remain independently styled. | Neutral material planes and separately registered pigment maps for full recoloring. Preserve faction or condition signals independently of the theme. |
| [UI-02 raster plates and scene fixtures](../ui-02) | Metal pigment, local highlights and some bevel color can be fused into multi-scale plates. Watch-post lantern light and reflections are baked into the scene WebP. | Existing plates remain in the source collection. Only the watch-post area receives a scene grade and a tokenized separate vignette. | For fully recolorable plates, start from neutral material outputs and recover approved trim/emitter mattes from their production layers. For independently relit scenes, use separately retained practical-light/reflection mattes. |
| [UI-05 Aero foreground](../ui-05/art) | Costume color, local shadows and rim light are baked into the foreground artwork. | Original foreground stays a separate layer. The monochrome review desaturates it; colored themes use the inherited foreground grade. | An authored lighting or material derivative is needed for independent relighting. |

[forge/compile.py](forge/compile.py) builds the browser templates and native-independent SVG exports from the machine-readable theme and registered source drawings. The [manifest](forge/manifest.json) records source and export SHA-256 digests, layer order, touch envelope and protected plane. The original Core and other families retain their source files and lineage. The compiler uses the Python standard library. The static viewer uses native browser CSS, SVG, HTML and JavaScript.
