# Genesis visual-forge: asset library art (rounds 2–3, 2026-12-14)

This branch holds art only. It is an orphan branch with no shared history with the code branches. Do not merge or deploy it.

The owner asked for this push on 2026-12-14 and plans to make the repository private.

## Contents (under `visual-forge/`)
- `paperdoll/assets/`
  - `weapons/`: 38 weapons plus 6 procedural lightsaber blade colours.
  - `gear/`: 50 carry-gear and kit items.
  - Each item comes as a cutout PNG/WebP with a 256 px icon.
  - `library/`: icons for every apparel piece and hairstyle, plus `library_manifest.json` (sex/species routing tags) and `README_library.md`. Start here.
  - `mobile/`: the single-file phone studio.
- `paperdoll/sets/fit/<set>/<character>/`: fitted GW1 paper-doll layers.
  - The 50 Star Wars gear sets (`sw_*`) and 12 high-fantasy gowns (`g*`, female characters only).
- `paperdoll/hair/fit/`: 40 hairstyles. `paperdoll/expr/layers/`: expressions.
- `paperdoll/selected/`: character bases in GW1 space.
- `scripts/`: the generation, cut, fit and icon code. `paperdoll/HASHES_PAPERDOLL.txt`: append-only SHA-256 record.

## Deliberately excluded
- Rowan's Rhowarr original art, and every image that depicts Rhowarr: his base, composites, expressions, his mannequin, and generations on it.
  - Only bare garment layers fitted to his rig remain.
- The style reference images (ref01–ref15) and all JPEGs, plus `refs/` and `anatomy-reference/`.
- Raw generation sheets (`setsw/`, `setsg/`) and debug diagnostics. They remain local and are hash-recorded.

No gameplay statistics, classes or equipment definitions are included or changed.
