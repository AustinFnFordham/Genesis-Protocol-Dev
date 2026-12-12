# UI-02 illumination ownership

**Proposed default · One Focal Cue**

A graphite housing can show identity as an unlit object. Emitter light signals a reason to look at an object right now. A composed interface has one eligible focal owner with discernible output above the ambient ceiling. Shapes, glyphs, text and focus remain available when illumination is off.

| Treatment | Independent mask opacity | Static treatment |
|---|---:|---|
| Dormant | 0 | Surface finish and contour establish identity. |
| Ambient | 0.14 | A slight cool datum locates an instrument. |
| Focal | 0.88 | A crisp cyan rail emphasizes the current reading or action. |
| Selected | 0.68 when owner | A shaped notch plus selected state or switch position. |
| Warning | 0.76 when owner | Amber source, left datum, triangle and plain-language warning. |
| Destructive | 0.70 when owner | Rose source, angled endcap and explicit consequence wording. |
| Disabled | 0 | Dashed boundary and availability wording or an accessible disabled control. |

Opacity applies to the separate alpha plane. Cyan uses `#A2D8DB`, amber `#D6AE76`, and destructive `#F19D95`. Avoid glow over reading surfaces. Keep color cues redundant with geometry and words. A quiet component can use an optional static accent at its material edge. Numbers describe the reviewed design recipe and remain subject to device and owner review.

## Assign the owner

1. The composition names a preferred eligible owner for the current purpose. A disabled, dormant or ambient source is ineligible for the strong cue.
2. When the named owner is absent, select the strongest eligible semantic state. The default tie order follows stable reading order. Fallback rank is destructive, warning, focal, selected.
3. The eligible owner uses its treatment opacity. Other accents are limited to 0.14. A competing state keeps its warning message, selection notch, or consequence label at full reading contrast.
4. If the scene has no eligible owner, it stays at ambient or below. Never imply focus by lighting a disabled control.

The approach and gear specimens emphasize their primary controls. The journal gives the aperture ownership. The confirmation puts attention on the **consequence housing** and keeps the separate destructive verb readable with its angled red edge and wording. The destructive verb receives the high cue only when it owns a composition. [Try the portrait lab](collection.html#portrait)

## Inspection budgets

- **One Focal Cue** applies the proposed group rule.
- **Off** hides emitter masks while preserving all visual semantics, typography and grouping.
- **All Accents** reveals every eligible source at a diagnostic minimum of 0.48. It preserves disabled darkness.
- The **Emitter mask** layer in the inspector shows the untinted alpha by itself, even for an inactive specimen. This is an anatomy view.

The [catalog](catalog.json) supplies the exact treatment values. Illumination is independent of keyboard focus. Focus and selection can coexist and keep their own outlines and state labels. Static state changes in the Explorer serve inspection. The art layers carry no timeline or game outcome.
