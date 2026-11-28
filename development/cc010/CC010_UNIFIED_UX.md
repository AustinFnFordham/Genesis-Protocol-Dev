# CC-010 — Unified Gameplay UX & Combo Discovery

Branch `dev/cc010-unified-ux`, from verified CC-009 `bdb84dc`. **Noncanonical.** Nothing is merged, deployed or published. Hask Meadow, shared-1, shared-0002, Oracle, canonical combat rules, progression content, character sheets and the dice system are unchanged (the suites hash the protected files).

**Device evidence, exactly.** Only Chromium 158 is installed. Every "iPhone", "iPad" and "desktop" result here is Chromium with Playwright device emulation: viewport, DPR, touch and user agent. It is **not** WebKit/Safari, not a real device, not a Magic Keyboard, and not Edge. Genuine iOS and iPadOS behaviour (safe areas, the soft keyboard, `:has()` support, hardware keyboard focus) is **untested** until it is run on devices.

## A. Audit and inventory

| Surface | Source | Notes |
|---|---|---|
| Datapad (live app) | `ui/src/{head.html,core.js,composer.js,tb4.js,whisper.js}` → `genesis_datapad.html` | Tokens `--fg --panel --line --accent --good --amber --bad --dim`; one stylesheet in `head.html` |
| M11 intent-first builder | `ui/src/tb4.js` + composer | Suggestions over published options; per-category Custom |
| M12 responsive | `head.html` CSS + preview | 44 px rules, immediate drafts |
| CC-009 v2 plan | `development/cc009/turn_plan_v2.js` | Layer over `turn_contract.js` |
| Combat slice + Roll Theater + Combo Judge | `development/combat_slice/{engine.js,playtest_src.html,predict.js}` | Own token set incl. slot colours `--main --bonus --reaction --move --object --free --secondary`; authored `catalog.synergies`; `confirmedCombos` from resolved events only |
| Combo Creator | the combat slice card builder + Combo Judge + synergies | Not a separate app |
| CMT-001 | `origin/docs/maneuver-mastery-lifecycle-v01-20261122` (read, not merged) | Combo / Maneuver / Tactic semantics; **combat rail never shows locked teasers** (§1) |
| Oracle player API | `combat_slice/player_api.js` (sandbox projection) | The mobile Datapad is not connected to the Oracle pilot |

Measured by `audit_ui.cjs` across 3 pages × 4 emulated profiles (`evidence/ui_audit_{before,after}.json`):
- no horizontal overflow on any page or profile;
- no unlabelled controls;
- 1 `:focus-visible` rule per page;
- Datapad touch targets under 44 px: **2 → 0** (the review checkboxes);
- inline `style` attributes: Datapad 228–230 rendered elements, playtest 63. Pre-existing; logged as U8.

### Prioritized UX issue matrix

| # | P | Issue | Evidence | Status / recommendation |
|---|---|---|---|---|
| U1 | P0 | "Submit turn" while the verdict says "Your turn continues"; End Turn is a checkbox elsewhere | before capture; `submitBar` | **Fixed:** the label comes from the contract verdict ("Submit plan · turn continues" / "Submit and end turn") |
| U2 | P0 | The combat note (`#w_note`) costs nothing in the preview and the GM rules its cost unseen (= Hask r10 `evt_1402`) | contract: note → `UNMAPPED`, `used` all 0 | **Disclosed:** "Your note: the GM rules its cost". Fully holding the action (D2) for unmapped text needs contract adoption |
| U3 | P0 | Custom steps are billed as the action but were not shown as provisional | CC-009 F1 | **Fixed:** `used.provisional_action` + "Provisional" chip; v2 `authorization.cost` |
| U4 | P1 | The budget strip scrolls away from the submit area | capture | **Fixed:** sticky inside the composer, updated on every keystroke |
| U5 | P1 | Two token sets (Datapad vs combat slice) | stylesheets | **Bridged:** `shared/capability.css` aliases both; no new palette |
| U6 | P1 | Options needing two hands are not flagged before selection (rake: "first one each turn is free") | capture | Recommend a hands chip from `needs_hands` (`turn_context_object` adapter already carries it) |
| U7 | P1 | Combat palette is long radio fieldsets on a phone | capture | Recommend M11 suggestions first + collapsed catalogue (exists in scene mode) |
| U8 | P2 | ~230 inline-styled elements rendered by composer/core | audit | One inline style moved to CSS this round; continue per component, no big-bang rewrite |
| U9 | P2 | Live has no player roll control or GM-resolution status in the builder | CC-009 H9 | D3 adopted; needs the Oracle/Atomic connection |
| U10 | P2 | Combat Datapad has 1 live region (the check panel) | audit | Announce submission and resolution state changes (`role=status`) |

## B. Shared architecture (`shared/`)

- **`capability.js`: one typed descriptor** (`genesis-capability/0.1`, schema-checked by `validate`).
  - Adapters are **registered by source kind**: `engine_profile`, `turn_context_option`, `turn_context_object`, `turn_context_movement`, `turn_context_reaction`, `custom_intent`, `progression_node`, `creator_preview`. No action-type switch.
  - Each adapter copies its owner's verdict and names it in `authority.by` (`engine.validatePlan`, `turn_contract.validate`, `progression.executableBlockers`, `gm_adjudication`). It never decides legality itself.
  - `present()` returns a DOM-free view-model; `render()` builds elements with classes only.
  - Combat-rail mode hides locked items (CMT-001 §1); inspiration and preview modes show them, non-actionable.
- **`capability.css`:** `--cap-*` tokens alias each app's existing tokens; 44 px targets; visible focus; reduced-motion aware.
- **`combo.js`:** the compatibility index, classification via the engine, and combo records.
- **`inspiration.js`:** suggestions, deterministic names, and the optional Flow meter.

State, validation and presentation stay separate. Validation lives in the existing authorities, state in the existing stores, and presentation in the view-models.

## C. Turn Builder changes (live Datapad source, not published)

1. The submit label follows `ends_turn`.
2. The budget strip is sticky and refreshes on every keystroke (`#liveBudget`).
3. A provisional chip appears for custom steps (`used.provisional_action`, additive to `turn-contract/3`, equal to what it already bills) and for the combat note.
4. Checkbox rows are at least 44 px.

CC-009 v2 also applies owner D2 (provisional Main) and D7 (only an explicit End Turn ends it). See `../cc009/OWNER_DECISIONS_2026-11-28.md`.

## D. Combo compatibility index

`evidence/combo_index.json` (`genesis-combo-index/0.1`) is regenerated by `tools_build_index.cjs` from `combat_slice/catalog.json`, whose sha256 it records. It has 194 edges, and every edge cites a structured basis: a catalog field path, an authored synergy, or the engine's stated stacking rule.

| Relation | Edges |
|---|---|
| requires | 104 |
| consumes | 43 |
| combines_with | 13 |
| enables | 9 |
| sequences_into | 9 |
| triggers | 7 |
| conflicts_with | 6 |
| amplifies | 3 |
| suppresses | **0** |

`suppresses` has no structured basis in the catalog, so none is inferred. Seven profile effects (Taunt, Grapple, Blade Bind, …) describe their consequence in prose only. They are listed as `unsupported_effects` and have no edges.

`classify()` asks `engine.validatePlan` and maps its reason codes to five states:

| State | Engine reason codes |
|---|---|
| available | none |
| conditional | any other code: setup is needed (reach, range, ignition, hands, a prior attack…) |
| over_budget | `NO_*`, `CAP_REACHED` |
| timing | `REACTION_ONLY` |
| locked | `NOT_GRANTED`, `SA001_DISABLED`, `SWITCH_OFF`… |

Reactions in a combo are reserved triggers, never turn steps.

Combo records (`genesis-combo/0.1`):
- **Player name wins:** a player name survives every edit and reorder, and is never overwritten by generation.
- **Generated names expire:** a generated name is dropped when the components change.
- **No self-promotion:** the library refuses records claiming `kind: "maneuver"`, and `maneuverStatus()` lists what a Maneuver would require (purchase receipt, authored benefit, owner approval). It never grants one.
- **Shared with the Turn Builder:** `toV2Activities()` hands a combo to the Turn Builder with the same slots.

## E. Inspiration and Flow

- **Inspiration:**
  - **Sources:** authored synergies and verified `sequences_into` / `amplifies` chains, classified for the current state.
  - **Names:** deterministic templates (`deterministic/v1`).
  - **Optional flavour:** an async provider (e.g. Soul) may replace a name's text later, cached, never the mechanics.
  - **No polling:** the cache is keyed on ownership, weapon, form, budget used, FP, distance, switches, round and turn, so an unchanged state never recomputes.
  - **No paid AI:** it works without any model.
- **Flow (optional, off by `enabled: false`):**
  - **Input:** only events with an `event_id` and `accepted: true`; drafts score 0.
  - **Signals:** confirmed combos (+3, repeats decay 1/n), variety within a turn (+1), defensive reactions (+2), safe positioning (+1).
  - **Anti-farming:** at most 5 per turn; every point itemised with its event id.
  - **No effect:** on damage, XP, odds, budgets, dice or advancement. No timer.

## F. Acceptance (`test_cc010.cjs`, 41 checks; in `run_all_checks.sh`)

| # | Scenario | Result |
|---|---|---|
| 1 | Compose and edit a complex combat turn by touch (emulated iPhone 13); words kept across edit and reload; sticky budget; no overflow | pass |
| 2 | Custom actions disclose provisional cost (contract, preview, Datapad chip, shared card) | pass |
| 3 | A partial submission keeps the turn open; End Turn is explicit | pass |
| 4 | Available suggestions are owned and engine-legal; every index edge has a basis | pass |
| 5 | Locked compositions visible as inspiration, never executable, hidden from the combat rail | pass |
| 6 | Budget (two Mains), timing (reaction as reserve), reach (conditional), Secondary off (locked) | pass |
| 7 | Naming never makes a Maneuver | pass |
| 8 | Player names persist through edits, reorder, generation and save/load; combo → v2 activities | pass |
| 9 | Pending steps visible after the round-9 interruption | pass |
| 10 | Flow from accepted events only; dedup, decay, switch-off | pass |
| 11 | Works with no AI naming; cache hit on unchanged state; one refresh on change | pass |
| 12 | Progression node, Character Creator preview, live context options and all 42 catalog profiles share one contract | pass |

Captures are in `captures/compare/` (same composed turn, `bdb84dc` vs this branch) and `captures/selected/`. The full audit captures regenerate with `node development/cc010/audit_ui.cjs before|after` (git-ignored).

## Cross-workstream adapters

| Producer | Adapter | Notes |
|---|---|---|
| CC-009 turn plan | `combo.toV2Activities`, v2 `layers` | same slot vocabulary |
| Atomic catalog | `engine_profile` | ownership and legality from the engine |
| CMT-001 | `combo.js` kinds + `maneuverStatus` | Tactics need accepted-event evidence (not implemented) |
| CC-008 progression | `progression_node` | executability from `framework.executableBlockers` (injected) |
| Character Creator | `creator_preview` | always a locked preview |
| Oracle player API | not connected | Plan: an injected `results` source (`latest()`, `subscribe(fn)`) feeding receipts and outcomes into v2 `layers[].outcome` and Flow; mocked in tests only |

## Unresolved gameplay decisions

1. **D2 for unmapped text:** should the contract hold a provisional Main for the combat note, as it does for custom steps? That needs a versioned `turn-contract` change.
2. **Adoption of D1, D4, D5, D6 and D7 into live rules:** each needs a versioned contract or encounter-controller change; see the decisions record.
3. **CMT-001 open items:** Maneuver currency and pricing, purchased benefits, and Tactic evidence thresholds.
4. **Structured consumers for prose-only effects** (Taunt, Grapple, Blade Bind…): without them, `suppresses`/`amplifies` edges can't be derived.
5. **Locked items outside the combat rail:** whether the opt-in inspiration view may show them. The brief's scenario 5 requires visibility; CMT-001 forbids teasers in the combat palette. This branch shows them only outside the rail.
6. **Flow:** whether it ships at all, and its weights.
