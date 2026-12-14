# UI-06.1 · Precision-Fitted Command Console

[Open the review Explorer](index.html) · [Portraits and visual QA](fitted/evidence/QA.md) · [Owner review](approval.md)

The supplied detail and full portrait determine the spatial arrangement. All three geometry sizes share the central octagonal Core and complementary shoulders. The six-position Speak assembly distributes three controls per side. The approved Genesis kit supplies materials, finish, typography and illumination behavior. The references contribute geometry and proportions; their artwork is outside the runtime.

## Geometry gate

All studies use a 390 × 184 CSS px reference with axes at x = 195 and y = 92. Horizontal seams are 4 px. The side plates follow a 4.5 px offset of the finished Core contour, including both diagonals. The top and bottom corners complete the silhouette. Congruent left and right contours and measured content envelopes are generated before any material is applied.

| Study | Silhouette | Boundaries | Exploded | Native registration |
| --- | --- | --- | --- | --- |
| Four side positions | [Assembled](fitted/studies/4-assembled.svg) | [Seams](fitted/studies/4-seams.svg) | [Exploded](fitted/studies/4-exploded.svg) | [Areas](fitted/studies/4-registration.svg) |
| Six side positions | [Assembled](fitted/studies/6-assembled.svg) | [Seams](fitted/studies/6-seams.svg) | [Exploded](fitted/studies/6-exploded.svg) | [Areas](fitted/studies/6-registration.svg) |
| Eight side positions | [Assembled](fitted/studies/8-assembled.svg) | [Seams](fitted/studies/8-seams.svg) | [Exploded](fitted/studies/8-exploded.svg) | [Areas](fitted/studies/8-registration.svg) |

Four positions have comfortable target height but cannot seat all five approaches and Own words. Six fills 87.21% of the full reference canvas, including the usable geometry around the Core, and provides a 45.95 px shortest side target at the 320 px viewport. Eight reduces that target to 33.64 px at 320 px. The fitted wheel renderer pages dense menus through six positions on narrow phones. Exploded sheets translate the parts without scaling or rotating them. The browser lab exposes a native-sized wireframe and protected glyph and label sockets for every manufactured part. [Assembly data](fitted/geometry.json)

## Asset manufacturing

The Forge generates original contours, two nested bevel levels, ceramic surfaces, recessed reading planes, restrained oxide-metal trim, contact shadows and independent emitter, focus and selection planes. Each component shares the registered coordinate frame. Native glyph, label and hit rectangles sit inside the exact protected regions. The label plane never mirrors. The material ramps use the same upper-left assembly light on both sides.

The retained UI-01 ComfyUI graphite coupon supplies ceramic micrograin through the existing high-pass harvest routine. Its source never determines an outline, bevel or mask. The precision outlines and thin metal glints are manufactured deterministically. The grain is exported separately at 2× and 3× as transparent sRGB PNG; paint, structure and state use reusable SVG planes with the shared theme tokens. No additional generation pass was needed. [Asset manifest](fitted/asset-manifest.json) · [Qualified UI-01 run](../ui-01/proof/run-record.json) · [Source and reference record](fitted/reference-record.json)

## Installed command layouts

The default console keeps its shoulder, faceted Core, and original Act, Speak, Skill and Move keys. Any of the four keys reconfigures the same bottom instrument. All four states carry the original tapered chassis silhouette through the transition. Outer controls share the established graphite ceramic and preserve separate illumination, focus and selection.

| Command | Positions | Watch-post fixture |
| --- | --- | --- |
| Speak | Six | Five published approaches, Own words, a full reply preview and the Add reply Core |
| Act | Four | Holster, signal, sense, and unrestricted written intent |
| Skill | Four | Inspect, study and search, with the unused fourth position left inactive and unlabelled |
| Move | Four | Hold, cart, shed door and Silo Three, with the published distances shown on selection |
| Dense menus | Eight when the width is at least 420 px | Shared rule for seven or more options. Dense menus use six positions per page at narrower widths. |

The narrative and Turn Sequencer each have a dedicated framed workspace. The header icon switches between them. Draft counts, existing configuration and sequence placement remain available. The narrative and scene art keep their own space while a command is active. [Interactive review](index.html#workspace)

## Reproduce the manufacturing pack

From this directory, use the existing Python/Pillow environment for the geometry, Forge export and verification.

~~~powershell
python fitted/forge/geometry.py
python fitted/forge/manufacture.py
python fitted/forge/verify.py
~~~
