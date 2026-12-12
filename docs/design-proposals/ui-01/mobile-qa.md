# Mobile-size visual QA

**UI-01 candidate proof · 12 December 2026**

The local static Explorer was rendered in Chromium/Edge through a file URL. Review covered the actual-size preview, the responsive host, and exported layer files. Candidate A and B were viewed side by side at their native logical scale. Desktop inspection shows the ceramic grain in B on exposed rims. At smaller sizes the difference is deliberately subtle and the static focus and reading surfaces retain their hierarchy.

| Check | Result |
|---|---|
| Portrait viewport matrix | Passed at 320, 375, 390 and 430 CSS px with 2× and 3× device scale. Page and viewport widths matched. Visible sample buttons and selects measured at least 44×44 CSS px. |
| Actual-size embedded portrait stage | At desktop width each selector value produced the declared 320, 375, 390 or 430 px stage at 100% browser zoom. On narrower hosts the Explorer reports the actual displayed width. |
| Native fallback and input | Hiding the authored layers preserves the inspect text and controls against an opaque plane. Space operated the 44 pt close button, returned focus to the cartridge and reopened the housing. |
| Text and grayscale | A 200% document font-size stress check with the preview’s enlarged-text setting passed horizontal reflow at 430 px. Grayscale retained distinct focus outline, selection notch, warning glyph and visible specimen labels. |
| State and layer inspection | Nine state standards render in the catalog. The two objects expose their applicable states. Single-layer selection isolates the requested layer and the exploded view shows all eight authored/runtime planes. The separate emission alpha can be tinted from the palette. |
| Geometry and transparency | All 24 PNG exports passed physical dimensions and sRGB straight-alpha channel checks. Both housing finishes have byte-identical alpha per object and density. Shared well, rim, shadow and mask files are identical references across A/B. The mask alpha stays within the applicable body silhouette. |
| Reading contrast | Bone, mist, brass and cyan on carbon and graphite use the UI-00 verified 6.71:1 to 15.10:1 token pairs. Production release checks should sample effective worst-case backgrounds after compositing. |
| Manifest and provenance | Four manifests validate. Negative checks reject an approval without review evidence and a parent traversal path. The ComfyUI guide and comparison retain their hashes and the proof reports a verified decoded resample. |

| Object | Logical size | 2× export | 3× export |
|---|---:|---:|---:|
| Command cartridge | 176×56 pt | 352×112 px | 528×168 px |
| Inspection overlay | 328×190 pt | 656×380 px | 984×570 px |

Each combined portrait sample uses ten art files at the chosen density. File bytes for both objects are 50,872 / 77,283 in A at 2× / 3× and 124,221 / 206,636 in B. The largest layer is B’s 3× overlay housing at 113,835 bytes. The respective maximum 3× cartridge layer is 42,568 bytes. The bytes exclude the optional source comparison gallery and metadata. All layers share canvases, so decoded texture allocation must be profiled separately before release.

A 320 px layout pass exposed an expanding grid track and an early raster pass exposed cut-induced lighting artifacts. The proof now constrains grid tracks and uses a smooth authored light field. In the file-protocol Explorer, the tint is applied locally to the standalone alpha image so the emitter remains visible without a live service.

Physical iPhone safe areas, thumb reach, Apple WebKit rendering, VoiceOver, Dynamic Type behavior in a native container, and low-end device decode performance are open. [Inspect the mobile fixture](explorer.html#mobile) · [Open the review gate](approval.md)

## UI-01.1 content registration QA

**12 December 2026 · Headless Edge/Chromium · Local file Explorer**

Reviewed 62 composition cases. The portrait matrix exercised 320, 375, 390 and 430 pt browser widths at 2× and 3× for adjacent controls, actions underneath the inspection overlay, and a 200% text/pending composition. It also exercised 14 realistic labels in both finishes, nine static states, and the second overlay context. An exact 390 pt embedded lab frame was verified on a wide view at 100% zoom. At narrow host widths the capture records the available frame inside the Explorer and its gutters.

| Check | Result |
|---|---|
| Glyph and label alignment | Within the reading-plane insets for the complete fixture matrix. Horizontal glyph-to-label separation is at least 8 logical pt. Multi-line actions retain their first-line alignment at base size. |
| Long labels and enlargement | Review Turn Plan stays on one line on the 256 pt extended reference with the tested Windows font. At 200% text it wraps and places both glyphs in their own row. The pending label and overlay copy remain visible. A dual-socket request at compact size uses the standard width. |
| Clip and touch bounds | Checked label ranges, icon boxes and status lines against the reading plane. No tested browser width overflowed horizontally. All reviewed action bounds measure at least 44×44 logical pt. Space closes the interactive mobile inspection fixture, restores focus to the cartridge, and reopens it. |
| Slicing and densities | Ordinary and extended sections retain a shared outline at both densities. The first enlarged render stretched the grip ribs and divider. The simplified enlarged rim now omits those interior marks while retaining the registered bevel. The 18/20 pt slices remain conditional. |
| Adjacent hierarchy | The captured ceramic group keeps its primary above quiet secondary and tertiary controls. Discard sits in its own separated row. The lab can suppress all light or show all available accents. Glyph and label differences remain apparent in grayscale and in the native fallback. |
| Inspector and provenance | All eight layer views still open. A/B use the same content layout. UI-01 2× and 3× source exports, four manifests and ComfyUI evidence retained their binary/file records after a fresh manufacturing verification. |

### Rendered overlap and contrast

Three matching passes recorded each sample with full native content, with the content hidden to sample the actual art backdrop, and with only the trim and emission layers over transparency. Native ink was isolated using a difference threshold of 20 per RGB channel. Decorative overlap used alpha coverage of at least 48 out of 255. Contrast used near-opaque label or status cores and the actual underlying RGB sample. These are rendered spot checks across the high-risk compositions.

| Rendered specimen | Density | Trim / emitter overlap with native ink | Lowest sampled contrast |
|---|---:|---:|---:|
| Inspect · B | 2× | 0 px | 12.59:1 |
| Inspect · B | 3× | 0 px | 12.59:1 |
| Review Turn Plan · dual socket · A | 2× | 0 px | 12.29:1 |
| Review Turn Plan · B at 200% | 3× | 0 px | 11.97:1 |
| Pending secondary line · B at 200% | 3× | 0 px | 9.14:1 |
| Review turn plan overlay heading · B | 3× | 0 px | 11.68:1 |

### Screenshot evidence

- [Original UI-01 Finish B composition](evidence/ui-01-original.png) and [revised A/B comparison](evidence/ui-01-1-candidates.png).
- [Object inspection at an exact 390 pt](evidence/ui-01-1-overlay-390.png) and [plan review using the same overlay shell](evidence/ui-01-1-plan-review.png).
- [200% text in the 320 pt Explorer viewport](evidence/ui-01-1-enlarged-320.png), [adjacent controls in the 375 pt viewport](evidence/ui-01-1-adjacent-375.png), and [grayscale native fallback](evidence/ui-01-1-fallback.png).
- [Rendered typography sheet](evidence/ui-01-1-typography.png).

The registered append-only rim treatment is reproducible with `python forge/render_layers.py --registration-rim`. It uses the existing geometric rim recipe with the grip and divider excluded. The original layers are preserved.

| Review-only derivative | SHA-256 |
|---|---|
| [2× plain rim](refinement/plain-rim@2x.png) | `b08857019e99f34db9c0ac8ef1cfda8cc2bc48e0ac5362cab9bac58d6f29a0eb` |
| [3× plain rim](refinement/plain-rim@3x.png) | `123032a2d29d8a5180cda7462e575c7c5449e57d7ff5e262f2ea527feb7321b2` |

Physical iPhone rendering, WebKit, VoiceOver, production licensing, localized long strings in the intended native font stack, and owner selection of final emission stay open at the [revised visual review gate](approval.md#revised-visual-review-gate).
