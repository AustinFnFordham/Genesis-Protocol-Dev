# CC-010.1 — Gameplay UX Truth & Continuity

Branch `dev/cc010-1-ux-truth`, from `fa98c0c`. **Noncanonical.** Nothing is deployed, published or merged. Hask Meadow, Oracle, shared staging, canonical rules, live campaigns and the M13 pilot branch are untouched. The tests hash the protected ledgers, the sheet and the catalog before and after.

**Device evidence.** Chromium only, with Playwright **emulation** (iPhone 13). Nothing here was run in WebKit/Safari, on a real iPhone or iPad, with a Magic Keyboard, or in Edge.

**Sandbox B.** It was not reachable from this session. Its name and its shed-door/handcart evidence appear on no branch (all remotes searched), in no shared-1/shared-0002 staging record, and in no published artifact. The pilot gateway sessions are local to the owner's machine. Requirement 4 was therefore audited on the committed Hask Meadow record and the Datapad export. Its symptoms map onto findings there (below). A Sandbox B export can be fed to `projection_audit.cjs` unchanged.

## 1. Preflight language (`turn_contract.preflight`)

| State | Headline | Submit |
|---|---|---|
| ready | "Ready to submit" (listed options only, nothing awaiting the GM) | yes |
| needs_gm | "Can be submitted · the GM must rule on part of it" (custom steps, unmatched text, unlisted items/powers, conditions, NPC cooperation) | yes |
| unsupported_fixture | "Not available in this test fixture" + "a limit of the test, not a rules judgment" (only when `ctx.fixture.limited` and every error is an unknown-option kind) | no |
| illegal | "Not allowed under the current rules" (any real rules error, even inside a fixture) | no |
| stale / blocked | "Out of date · refresh before submitting" / "Blocked by an earlier step" | no |

"Legal turn" no longer appears. Risks, halts and GM notes stay visible; only the standing "how preflight works" text folds away (Enter or tap opens it).

## 2. Provisional reservation (owner D2), as a versioned sandbox feature

- **The flag.** `ctx.contract_features` includes `"provisional_reservation"`. Live contexts don't carry it, so they are unchanged.
- **What it reserves.** Unmapped combat text reserves one Main Action: `used.reserved.action` and `used.provisional_action`, counted for legality.
- **When no Main is left.** Nothing is held and nothing is refused (`NO_RESERVATION`, explained to the player).
- **Reconciliation.** `reconcileReservation(budget, reserved, ruling)` is atomic and charges exactly one cost:
  - **Object interaction ruled:** the OI is charged and the action is released.
  - **OI already used:** the action pays instead of the OI (ACTION_ECONOMY_RULING §1), never as well as it.
  - **"none":** nothing is charged.
  - **Unaffordable ruling:** `RULED_COST_UNAVAILABLE`, and the budget is unchanged.
- **Still to wire.** The processor calls this when the GM rules (owner adoption needed).

## 3. Compound actions (`compoundRows`)

- **Parts come only from evidence:** they are listed only when `plan_result.substeps[step]` lists them.
- **"Completed" needs an event:** a part is completed only with an `event_id` the client knows. Otherwise it shows "reported, no event yet" (`unverified`).
- **No evidence, one row:** a custom step without part-level evidence stays a single row. Nothing is inferred from its text.
- **Speech:** completed speech reads "said" with `reply: false`, never "resolved".

The Datapad's pending panel renders these rows.

## 4. Projection consistency (`projection_audit.cjs`, read-only)

| Symptom | Finding (Hask r2) | Class |
|---|---|---|
| Door reported closed, later shown open | The dig crew's shed door is recorded under **two target ids**: `barn_door` (`evt_0313`–`evt_0408`, last "barred") and `shed_door` (`evt_0828`–`evt_0830`, "open"). A target-keyed projection shows the same door barred and open at once. | **authoritative_state_defect** (identity split). Fix with a GM-published alias/correction event; history is not edited. With the alias, 0 contradictions remain. |
| Hand shown free while a description says it holds something | 5 contexts publish a held non-inventory thing (hatch, rake, both hands) that no structured `equipment_change` recorded. | **projection_defect**: any projection built from equipment events alone is wrong. The published context is the authority. |
| Pending steps persisting across revisions | 0 republished-unchanged pending sets after a non-continuing declaration | consistent |
| Stale narrative vs current state | Export cursor: revision 1125 = record events, ledger head `evt_1417` = last event = context. 1 voided narration never appears in feed or journal. | consistent; previous narrative is now labelled "As of evt_…", and the Now strip shows "as of evt_1417 (rev 1125)" (also in combat now) |
| Free dialogue "resolved" without a reply | 0 in Hask (Wick always reacted) | presentation rule added: "said", reply recorded or not |

## 5. Mobile preflight

- **Action-economy tracker (owner D5 idea).** One diamond per slot, with the text always stating the numbers:

  | State | Diamond |
  |---|---|
  | available | lit |
  | planned | hollow |
  | **reserved** | dashed, pulsing; never struck through |
  | spent | dim, flickers off once |

  Reduced-motion turns the animation off. Movement has a meter.
- **Ammunition (owner D5).** A charge meter renders **only** when the context publishes `weapons[].charges`; it says "charges unknown" when that is what's published. Nothing is invented.
- **Unchanged:** the CC-010 submit labels, a 44 px submit, and no horizontal overflow.
- **Captures:** `captures/iphone13_*.png` (emulated).

## Acceptance (`test_cc010_1.cjs`, 39 checks; in `run_all_checks.sh`)

| Requirement | Checks |
|---|---|
| Unmatched custom intent not presented as legal | 1, 1b, 1c, B1 |
| Unsupported fixture capability isn't an invalid ability | 2, 2b, 2c |
| Reclassification never double-charges | 3–3h, B2 |
| Compound actions show exact committed and pending parts | 4–4d, B9, B10 |
| Current state = committed cursor | 5–5e, B12 |
| Stale narrative visibly historical | B11 |
| Continuation vs explicit End Turn | 8, 8b, B3 |
| No live gameplay or protected ledger changes | final hash check |

## Owner rulings adopted as the target contract (2026-11-29)

D1–D8 as restated by the owner. They are integrated **only** through versioned sandbox features before any live use. D6 numbers wait for verified source rules; until then, objects and cover are GM-adjudicated. The six CC-010 answers are recorded: actually reserve for notes (done, sandbox); versioned adoption of D1/D4–D7; separate Maneuver currency with a defined benefit; Tactic recognition prototype after 3 meaningful executions across 2 or more encounters (experimental); typed effect records for the seven prose-only effects; locked abilities only in the Inspiration view; Flow as an optional nonmechanical sandbox preview. The owner's Flow scoring is recorded (+1 legal combination attempt supported by committed evidence, +1 contextual adaptation, +1 completed multi-step combination; capped, one count per event, anti-farm, and failed dice still count). It is **not yet implemented**; the CC-010 Flow weights remain until it is.

## Unresolved rule questions

1. **Reservation lifetime.** Does a reserved Main survive an interruption (the step never resolved), or is it released at the halt? The current design releases nothing until a ruling.
2. **What a note may cost.** May the GM rule a note to cost the **bonus action** or **movement**, or only Main/OI/none? Reconciliation supports all of them; the rules don't say.
3. **Compound evidence.** Who writes `plan_result.substeps`: the GM per step, or the processor from separate events? It needs a runbook line before the parts can appear in live play.
4. **Identity split.** Should the correction for `barn_door`/`shed_door` be one alias event, or a policy that every environment target id is stable per object?
5. **Hands for held non-inventory things** (hatches, rakes, doors held open). Should they become structured `equipment_change` records, so projections never need to read prose?
6. **Fixture declaration.** Which field marks a hosted fixture as limited (`ctx.fixture.limited`)? The M13 pilot gateway would have to publish it.
7. **Flow v2 weights** (owner's model): what counts as a "meaningful contextual adaptation" in typed events?
