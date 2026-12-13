# UI-04 visual verification

**Browser evidence · Edge/Chromium · Static candidate review**

The primary captures are 390 × 844 CSS px. The portrait emulator also rendered 320 × 700, 375 × 812, and 430 × 932. Three candidates × seven fixed states × four sizes produced **84 checked compositions at 2×**. A 3× pass covered the lighting diagnostics and the narrow guard proof. The checks describe the rendered browser geometry, with physical iPhone verification left open.

| Candidate | Field envelope at 390 × 844 | Core art box / visible housing | Core center and surrounding controls |
|---|---:|---:|---|
| A · Command Cockpit | 444 pt, 52.6% of full height | 132 / about 121 pt | (195, 703). Four controlled instruments form opposing upper and lower pairs. |
| B · Tactical Arena | 460 pt, 54.5% | 120 / about 110 pt | (195, 708). Four compact instruments make one quiet row above the Core. |
| C · Cinematic Tactical Hybrid | 350 pt, 41.5% | 122 / about 112 pt | (195, 713). Staggered side wings leave the round reading plane exposed. |

The field envelope includes edge fades, initiative or telemetry overlays where present, and space behind the narrative beat. Relative to the 769-point area inside the study's 47-point upper and 28-point lower allowances, those envelopes are 57.7%, 59.8%, and 45.5%. The area free for tactical ink is smaller than the envelope. A and B use the extra overscan for room continuity into the HUD.

## Results

- **Viewport and registration.** The principal composition fit in each tested portrait viewport. Actor marks, separate glyphs, Core text, and the draft or outcome read retained their bounds. Event overlays cleared the actor captions and narrative ink. The 44 × 44 minimum modeled touch envelopes cleared one another. The 320 px studies move the Core or Journal slightly as needed to keep navigation reachable. The artwork and labels remain separate. [Geometry matrix](evidence/browser-matrix.json) · [320 px guard proof with touch envelopes](evidence/c-320-guard.png)
- **Illumination.** Each fixed state had exactly one strong component emitter. The Core owns the ordinary decision specimens. The guard or combination object owns its outcome specimen and the Core recedes. Off suppresses masks. All Accents exposes eligible emitters. Environmental lantern light is part of the scene.
- **Effective contrast.** Three pixel-aligned draft views were sampled at 2×. The full captures were compared to renders with native text ink suppressed while keeping backings. Near-solid samples within three RGB values of their declared text tone were measured against the corresponding backdrop. The initial availability sublabel grazed the quiet rail, so the icon and Force label now share a row above the availability text. The **78 final text regions** measured at least **7.48:1**, with the minimum on A’s narrative line. [Contrast measurements](evidence/contrast-results.json)
- **Review entry point.** The laboratory presented three exact 390 × 844 frames at its wide desktop size. Its state, light and inspection settings reached all three frames together. The owner note was exercised in an isolated browser check. The UI-03 Game Objects Explorer still opened its 29 registered entries and links to this laboratory.

## Visual specimens

[390 px side-by-side comparison](evidence/comparison-390.png) · [Core and supporting controls](evidence/core-arrangements.png)

- [Normal tactical](evidence/b-normal.png) · [Aero selected](evidence/b-selected.png) · [Warden targeted](evidence/b-target.png)
- [Primary command available](evidence/b-ready.png) · [Drafted sequence](evidence/b-draft.png)
- [Combination confirmed](evidence/b-combination.png) · [Guard outcome](evidence/b-guard.png)

[Hierarchy and bounds A](evidence/a-hierarchy.png) · [Hierarchy and bounds B](evidence/b-hierarchy.png) · [Hierarchy and bounds C](evidence/c-hierarchy.png)

Physical safe-area and thumb-reach checks, Safari/WebKit, VoiceOver, Dynamic Type, long localized labels and physical display contrast remain open. The exact field plane and registered console backing would need further review for the selected direction.
