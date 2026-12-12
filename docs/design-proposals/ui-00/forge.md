# UI Asset Forge proposal

**Authority:** The visual specification and owner approval establish the pack. The Forge renders, extracts and checks candidates using versioned specifications. The application can eventually resolve approved art by ID through a presentation adapter. Object availability, disclosures, labels, player data and rules belong to their existing owners.

## Flow and responsibilities

| Step | Inputs | Output and decision |
|---|---|---|
| Reference ingest | Source pointer, author, rights, capture date, immutable original or locally hashed pointer | Reference index records intended use, original checksum, review notes and observed provenance. Study-only proprietary material remains outside released packs. |
| Art direction | Visual DNA revision, object spec, fixed anchors and target-size mock | Art reviewer signs silhouette, palette role, light direction, hierarchy, fallback and state cases. |
| Candidate generation | Versioned editable graph plus pinned API graph, prompts, model/conditioning inputs and local environment record | Immutable candidate directory per run. Maintain exact graph and parameters plus raw output digests and contact sheets. Native, vector and 3D work share this lineage as applicable. |
| Extraction | Approved draft and layer recipes | Separate housing, texture, art, contact alpha, optional emission mask and overlay assets. Store straight alpha and documented mask channel semantics. Crop, pad and align to registered anchors. |
| Design review | Actual-size portrait views, contrast/compositing and accessibility checks | The asset director reviews shape, lighting and identity. Mobile review checks reading size. Check rights and provenance before release. Record review identity, time, decision, notes and exact revision. |
| Publish | Approved manifest, immutable asset files and export report | Copy-by-digest into a versioned local pack, verify again, then advance the approved reference. Keep prior version for rollback. |
| Showcase / regression | Approved packages and constant fixtures | Grid and exploded view, state, motion, 2×/3×, neutral backgrounds, missing assets, contrast and visible bounds. Compare approved baselines using pinned renderer, font, logical dimensions and mask where applicable. |

Candidate paths and approved pack authority remain independent. Failed or interrupted export leaves the last approved revision readable. Record one artifact per hash, keep a normalized raster digest where metadata or compression can differ, and never silently substitute an unapproved candidate. Store pack promotion as an atomic reference update. Use Git for specs/manifests, and the existing local artifact store or file storage for large immutable intermediates. Back up accepted source art and manifests together. No recurring subscription or paid inference is needed for this proposal.

## Reuse and integration boundaries

The lab already has a Visual Resolver pattern in `genesis-visual-equipment.js` and a distinction between mechanical eligibility, physical fit, and artwork in VIS-08A. Reuse its stable reference, ordered layers, anchors, fallback concepts, content-addressed source records, and own-toolchain presentation QA. Existing Equipment Forge API graphs, runner, raw artifacts and contact sheets supply an example of exactly how to save a pinned run. Character and gear logic stays with its present owner. Offer a common cross-project package for mask and alpha validation, digests, overlays, contact sheet rendering, source IDs and runtime inventory. The UI extension owns its own content sockets, 9-slice margins, safe areas, density, contrast and motion channels. Verify the standalone Visual Resolver specification with its owner before choosing adapter names.

For a future consumer, render an object only when the player-facing source gives it meaning and access. A missing approved asset can fall back to an icon and name on an existing authorized object. A pack never introduces a hidden category, tells a player an opponent’s stats are known, gives a character a command, or changes a result. The prototype board uses isolated samples.

## Proposed directory structure

```text
visual/
  shared/                                  # shared provenance, alpha, contact sheet and QA adapters
  ui/
    art-direction/v1/                      # review decision, palette, materials, motion
    references/index.json                  # IDs, usage rights and external media pointers
    objects/<family>/<object>/spec.md      # geometry, roles, data sockets, reduced motion
    recipes/<workflow>/<version>/          # editable graph, API graph, prompts, deps
    candidates/<object>/<run-id>/          # immutable runs in the local artifact store
    reviews/<object>/<revision>/           # contact sheets, decisions, comparison results
    packs/<pack>/<version>/                # approved manifest plus validated exports
    showcase/                              # isolated fixtures and approved snapshots
```

This structure is proposed. The only first-phase artifacts live beside this proposal. Use [the draft JSON Schema](asset-manifest.schema.json) and [command-key specimen](command-key.example.json) to review the naming, slots and document shape.

## Manifest and export standard

- Every object has schema version, stable object ID and revision, status, material/recipe revision, bounds, named anchors, ordered layer declarations, runtime slots and fallback. Layers are `vector`, `native`, `procedural`, `raster`, or `geometry`. Vector/raster/geometry exports require relative file path, media type and SHA-256. Runtime slots have semantic types. Normalized anchors use 0–1 with origin at top left. Hit bounds and export recipes use logical points. The example models a CSS/procedural specimen and contains no release exports.
- The approval transition adds evidence and explicit reviewers. Publish checks resolve allowed paths inside the pack, confirm all digests, enforce unique layer orders and IDs, validate anchor references and layer-slot registrations, check transparent bounds, and reject a manifest with runtime semantics in generated artwork. Validate every native fallback and restricted state. Record store version, exporter identity, content rights and dependency-lock artifacts with production lineage. Runtime distribution only consumes reviewed signatures/status via its approved pack index.
- Use sRGB. Keep lossless PNG or lossless WebP masters and SVG for authored linear shapes and masks. For web exports, use lossy WebP or AVIF for opaque illustration only after device inspection and maintain a verified format fallback. Alpha layers use lossless WebP or PNG. Convert into the native framework’s required color and alpha convention at the adapter. Keep export alpha semantics explicit and check for halos on black, neutral and white backgrounds. Store one-channel masks marked `alpha` or `luma` with 0 meaning off and 255 fully on. Use vector geometry or shader light from the mask.
- Target 2× and 3× physical raster variants for explicitly sized parts. An initial tile may use 96 pt / 192 px / 288 px. Avoid rasterizing critical strokes or labels into the art. A 9-slice defines fixed logical margins in the canonical export with nonstretching corners. Reserve padding for all highlights. Fully specified mobile art targets for UI-01 are ≤40 KB median small asset, ≤140 KB for a hero piece, and ≤500 KB total initially visible UI art excluding ambient scene illustration. Treat them as review targets pending profiling, with decoding and texture costs recorded alongside transfer sizes.
- Label state in the rendered fixture, never as baked art. Contact sheets cover default, focused, selected, disabled/ineligible as appropriate, pending, committed, reduced motion, missing-art fallback, large type and grayscale. Review 1× for legibility and actual 2×/3× for texture and thin-line clarity. Approved motions compare start, midpoint and settled frame and test keyboard, screen reader order and skip. A real device confirms safe area and touch.

## First collection

| Order | Candidate | Proof it should provide |
|---|---|---|
| 1 | Field surface, cut ceramic housing, contact shadow, cyan mask and brass edge sampler | Recognizable system identity with three scales and no decorative text. |
| 2 | Command key and physical action tray | Small clear verb, press, selection, disabled and missing-data handling with independent focus geometry. |
| 3 | Tactical actor token, condition tab and targeting corners | Turn, affiliation, current target and condition can all coexist. Small glyph/fallback legibility. |
| 4 | Roll Theater die and receipt | Clear steady face, separate result text, reduced-motion reveal and repeatable receipt. |
| 5 | Datapad aperture, scene-object marker and inspection tray | Same world landmark can survive narrative and map. Thumb reach and readable native prose. |
| 6 | Detached equipment plate, vendor projector and progression waypoint | Shared material grammar without forcing one housing shape onto every object. |

Approve the first three object families for proof before committing to the full collection. Manufacture a deliberately small number of assets and produce them against the same low-cost local pipeline. Inspect the review specimens before scheduling generation.
