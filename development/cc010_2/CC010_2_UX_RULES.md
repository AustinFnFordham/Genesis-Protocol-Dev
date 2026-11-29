# CC-010.2 — UX rules, preflight edge cases, and the two gameplay modes

Branch `dev/cc010-2-ux-rules`, from `50dcab8`. **Noncanonical sandbox contracts.** Nothing is merged, published or deployed. Protected campaigns, ledgers, the sheet and the catalog are hash-checked unchanged. Browser evidence is **Chromium with iPhone 13 emulation only** (not Safari, not a device).

## The seven rulings, as sandbox contracts (`turn_contract.js` unless noted)

| # | Ruling | Implementation | Tests |
|---|---|---|---|
| 1 | Reservations survive only active adjudication | `reservationState(res, action, ctx)`: held only while the action is submitted, processing, adjudicating or awaiting plan approval **and** its context is current. It is released when the action is abandoned or stale. | R1–R1d |
| 2 | Any rules-authorized resource; no automatic Action/OI substitution | `reconcileReservation` accepts action, bonus, OI, movement (by amount) or reaction, but **only with a `basis`**. If the ruled resource is unavailable the result is `RULED_COST_UNAVAILABLE` and nothing changes. **This supersedes CC-010.1's automatic substitution**; that test was updated and says so. | R2–R2d |
| 3 | GM supplies substeps, Atomic commits, projections read committed evidence | `commitAdjudication(adj, seq)` produces `substep_resolved` events. `substepsFromEvents` and `compoundRows` show "completed" only with the committed event in view. | R3–R3d |
| 4 | Shed-door identity: append-only alias correction plus stable ids | `proposals/correction_shed_door_identity.json` is a `world_correction` event **candidate**; no ledger edit. `projection_audit` applies aliases only from proposals or committed corrections. `identity.cjs targetIdLint` rejects aliases in new events. | R4–R4d |
| 5 | Held non-inventory objects are structured hand state | The `hand_state` event shape (`hands.left = {item: "hatch", kind: "held_object"}`) is read by projections. A held hatch occupies a hand under the rules. | R5–R5c |
| 6 | Server-authored capability manifest for limited fixtures | `capability_manifest` (`genesis-capability-manifest/0.1`, `authored_by: "server"`, digest over fixture, limit and supported lists). Only a valid manifest yields "Not available in this test fixture". A client flag, a non-server author or a digest mismatch is ignored. **This supersedes CC-010.1's `ctx.fixture`.** | R6–R6d |
| 7 | Flow adaptations from committed contextual events, anti-farm | `inspiration.flow2` scores +1 each for a legal combination attempt (dice failure still counts), a contextual adaptation and a completed combination. See the definition below. Each event counts once, at most 3 per turn, and a repeated signature stops scoring after 2. Drafts never count. The CC-010 `flow` is kept. | R7–R7d |

**Contextual adaptation:** a committed action whose `responds_to` names an earlier committed change in the same encounter (environment, condition, or another actor's action or movement). It must not be a repeat of the actor's last pid, and must not be a trivial move, speak, wait or hold.

## Screenshot issues

1. **"10 ft remaining" while a step needs about 20 ft.** The number was right (30 − 20 planned), but it read as the whole allowance. It now says "10 ft left after this plan · 20 of 30 ft planned" (S1).
2. **Every object option said "first one each turn is free".** That hint was static. Each option now states its own cost given what is already planned: "would use your object interaction", "would use your action (object interaction already planned)", "free", or "theirs to do". It also flags "needs a free hand" or "needs both hands" (S2–S2c).
3. **(Found while capturing)** Planned resources were drawn struck through like spent ones. Now only spent ones are; planned and reserved are distinct.

**Fresh recheck on edits.** Typing in the custom note immediately marks the old verdict "checking your edit…" (dimmed, `aria-busy`) and disables Submit until the recheck (250 ms debounce) replaces it (S3–S3c). Clearing the text clears its GM verdict.

## Two gameplay modes (one capability and turn-plan model, mode-specific validation)

- **Scene Mode:** no action budget; ordered multi-activity plans. Hands, equipment and position still apply. Custom parts await the GM, and interruptions halt into pending steps (M1–M3, S4).
- **Combat Mode:** the action economy, explicit End Turn, and speech still possible at zero budget (M5–M5c, S4b).
- **Transitions** are owned by the encounter controller; `modeOf` reads only the published mode (M7). `transition(prev, next, pending)` carries intentions, revalidates each one under the new mode, runs nothing and charges nothing retroactively, both into combat (M4) and back to the scene (M6).
- **Hask Meadow** is still in combat in its committed record: no `combat_end` since its `combat_start` (M8).
- **Sandbox B** remains unreachable from this session. The Scene Mode rule is proven on the committed sequencer scene fixture instead.

## Evidence

- **Suites:** `test_cc010_2.cjs` (51 checks); CC-009 32, CC-010 41 and CC-010.1 39 all still pass.
- **Captures:** `captures/iphone13_object_hints.png` and `captures/iphone13_budget_movement.png` (emulated).

## Remaining gaps

1. **Not yet wired into the live processor:** the processor does not yet call `reservationState`, `reconcileReservation` or `commitAdjudication`. The GM runbook needs lines for basis-cited costs and structured substeps.
2. **No gateway publishes a manifest yet:** no server (M13/M14 gateway) publishes `capability_manifest` today.
3. **Correction pending approval:** the shed-door correction is a proposal. It needs owner approval and a GM-appended `world_correction` event.
4. **No producer for Flow v2 inputs:** the events it reads (`combo_attempted`, `responds_to`) have no producer yet. The Atomic engine and processor must emit them before Flow v2 can show real play.
5. **`hand_state` not emitted yet:** neither the processor nor the GM writes `hand_state` events.
6. **Narrow edge case:** `preflight` can't tell a manifest-supported option that is missing from the context apart from an unsupported one, because error records carry no option id.

## Smallest safe next integration step

Have the **sandbox gateway publish `capability_manifest`**, built server-side from the fixture's option, object and movement lists. Keep the published Datapad build unchanged until release verification. The change is read-only for the ledger, touches no live campaign, and is the one prerequisite for the hosted test showing "not in this test" instead of rule errors. Second step: the processor's reservation lifecycle (`reservationState` + `reconcileReservation` with a cited basis), behind the `provisional_reservation` feature on a sandbox campaign only.
