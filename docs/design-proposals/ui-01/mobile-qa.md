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
