# CC-011 — Gameplay Contract Integration

Branch `dev/cc011-contract-integration`, from `40c6c81`. **Sandbox integration, noncanonical.** Nothing is merged, deployed or published. Hask Meadow, shared-1/shared-0002, production Oracle, canonical mechanics and live character records are hash-checked unchanged. The M13 branch `dev/datapad-pilot-player-api` (`1838b5c`) was **read, not modified**. The shed-door correction was **not appended**; it remains `development/cc010_2/proposals/correction_shed_door_identity.json`, awaiting the owner.

## Design: no second engine

```
turn_contract.js  (single source of rules: validate, preflight, rulesOf, reservationState, reconcileReservation,
                   commitAdjudication, transition, manifestDigest)
     │  `node turn_contract.js contract <fn> <ctx> -`   (same CLI pattern turn.py already uses for validate/halt/progress)
     ▼
contracts.py      (processor glue: builds the server manifest; turns contract results into event drafts)
     │  batch.apply  (existing litrpg-ledger: atomic two-stream append, crash recovery, receipts, stale-revision refusal)
     ▼
ledger            (committed events)  ──►  projections (substepsFromEvents, compoundRows, projection_audit, flow2)
```

## Changed modules and interfaces

| Module | Change |
|---|---|
| `campaigns/starwars_litrpg/ui/turn_contract.js` | `rulesOf(ctx)` / `DEFAULT_RULES`: Action-for-Object conversion only when the ruleset authorizes it (default = live ACTION_ECONOMY_RULING §1). Otherwise `OBJECT_INTERACTION_SPENT` and the preview says "(no object interaction left)". `commitAdjudication(adj, null)` returns drafts without ids (the ledger assigns them). New CLI: `contract reconcile / reservation_state / substeps / transition / validate_reserve / manifest_digest / rules` |
| `campaigns/starwars_litrpg/ui/src/composer.js` (+ rebuilt `genesis_datapad.html`, not published) | Object hints offer the action only when `rulesOf` authorizes it; otherwise "no object interaction left; this ruleset has no Action-for-Object conversion" |
| `.claude/skills/litrpg-process-turn/contracts.py` **(new)** | `build_manifest`, `gateway_manifest_response`, `reserve`, `reconcile`, `release`, `fold_reservations`, `commit_substeps`, `record_hands`, `record_transition`, `recover`. CLI: `manifest`, `fold`, `commit` |
| `.claude/skills/litrpg-process-turn/test_contracts.py` **(new)** | 28 processor checks on throwaway campaigns |
| `development/cc011/flow_sandbox.cjs` **(new)** | Atomic duel → committed events → Flow v2 |
| `development/cc011/test_cc011.cjs` **(new)** | 21 checks (Flow, projections, manifest end to end, Action-for-Object in the browser) |

## Capability manifest

The gateway's `GET /v1/campaigns/{id}/capabilities` response is in `evidence/gateway_manifest_response.json`. It holds:
- **Identity:** `schema genesis-capability-manifest/0.1`, `version 1`, `fixture_id`, `limited`, `authored_by: "server"`, `generated_from {context_id, mode}`.
- **Two separate sections:**
  - **`fixture`:** a test limit, *not a rules judgment*.
  - **`rules`:** the real restrictions (`extra_object_interaction`, `basis`).
- **`supported`:** options, objects, movement and reactions, sorted.
- **`digest`:** FNV-1a over `[fixture_id, limited, supported]`. It is identical in Python and JS, including for non-ASCII ids (test 1c), and stable across builds.

The contract accepts only a server-authored manifest with a matching digest. A capability missing from it is "Not available in this test fixture"; a supported capability used illegally (e.g. `POSITION`) stays a real rules error (M1b).

## Structured event examples (from `evidence/sandbox_events.json`)

```json
{"kind":"reservation_held","details":{"action_id":"amw_c11_a","context_id":"evt_1400","reserved":{"action":1},"budget_at_reservation":{"action":1,"bonus_action":1,"reaction":1,"movement_ft":30,"object_interaction":1}}}
{"kind":"reservation_reconciled","caused_by":["evt_0002"],"details":{"action_id":"amw_c11_a","ruling":{"cost":"object_interaction","basis":"GM ruling citing ACTION_ECONOMY_RULING §1"},"charged":{"object_interaction":1},"released":{"action":1},"budget_after":{"action":1,"object_interaction":0,"...":"..."}}}
{"kind":"reservation_released","caused_by":["evt_0004"],"details":{"action_id":"amw_c11_b","why":"abandoned:cancelled","released":{"action":1}}}
{"kind":"substep_resolved","actor":"aero","details":{"action_id":"amw_c11_a","step_id":"u1","index":0,"text":"Enter shed","status":"completed"}}
{"kind":"hand_state","details":{"actor":"aero","hands":{"left":{"item":"hatch","kind":"held_object","label":"holding the hatch open"},"right":{"item":"lightsaber","kind":"inventory"}}}}
{"kind":"mode_transition","details":{"from":"scene","to":"combat","carried":[{"step_id":"p1","status":"invalid_in_mode","reasons":["UNKNOWN_OPTION"]},{"step_id":"p2","status":"needs_reauthorization"}],"executed":[],"charged":{},"by":"encounter_controller"}}
{"kind":"combo_attempted","actor":"aero","details":{"combo":"opening_cut","legal":true,"dice_failed":true,"encounter":"duel1"}}
```

## Replay and idempotency evidence

| Property | Evidence |
|---|---|
| Atomic | A crash injected mid-settlement leaves the ledger **unreadable** until recovery (batch pending gate); `recover()` finishes the exact persisted request (2e, 2f) |
| Exactly-once settlement | Reconcile and release share batch id `rsv-final:<action>`; a second ruling is `duplicate`; release after settlement adds nothing (2g, 2h, P4) |
| No double charge | OI ruled → `charged {object_interaction:1}`, `released {action:1}` (2f). An unaffordable or basis-less ruling writes nothing (2d, 2l) |
| Replay | `fold_reservations(events)` rebuilds every reservation state from the ledger (2c, 2i, 2j). Flow recomputed from the ledger is byte-identical (F5) |
| Idempotent retries | Reservation, substeps, hand state, transitions and Atomic turn batches all return the same receipt on retry (2b, 3b, 6c, F6) |
| Lifetime (ruling 1) | Abandoned → released; stale context → released; interrupted → released; still adjudicating → refused (2j, 2k) |
| Live unchanged | Without the `provisional_reservation` feature nothing is reserved (2m) |
| Ledger integrity | The sandbox ledger validates, with contiguous ids (R) |

## Scene → Combat → Scene

- **Processor (2 committed transitions):** entering combat revalidates carried intentions. In the example, `push_cart` became `invalid_in_mode` (no such combat option) and the speech became `needs_reauthorization`. Nothing was executed or charged. Leaving combat does the same (6, 6b, 6c, P3).
- **Contract and Datapad:** the CC-010.2 suite still covers five ordered scene activities, the interruption, both transitions, budgets, explicit End Turn, and Hask still being in combat (M1–M8, S4).

## Combat Flow v2 on committed events

In the Atomic duel (seed 7):
- **The feint lost its contest** (dice), yet the committed `combo_attempted {legal, dice_failed}` scored +1 (F2).
- **Aero's unarmed strike** answering Ilsa's committed `npc_action` scored +1 as an adaptation (F3).
- **Repeating the same strike** was refused as "same move as last time".
- **Flow is pure:** it changes no engine state, writes no ledger event (F4), and ignores drafts (F7).

## M14 compatibility and migration (gateway `1838b5c`)

| Topic | M13 today | Compatibility | Migration for M14 |
|---|---|---|---|
| Ledger writes | `gateway.commit` → one `batch.apply` per action (`batch_id = action_id`) | Same batch module; CC-011 uses distinct ids (`rsv-hold:`, `rsv-final:`, `substeps:`, `hands:`, `mode:`), so there are no collisions | Run reservation hold at submit-accept and settlement at commit, each its own batch. Or fold them into the commit batch as extra drafts (ordering: held before the declaration's consequences) |
| Player-character events | `ACTS_FOR_PLAYER`: events with `actor == PC` must cite a declared `step_id` in order | `substep_resolved` carries `step_id` | Providers propose `substep_resolved` drafts in `proposal.events`, or the gateway converts a structured `substeps` field via `contract substeps` |
| `turn_context` | Reserved kind; provider proposes, gateway writes; `context_id` assigned by the ledger | Unchanged | The manifest is **not** in the provider's context. The gateway builds it after commit (`gateway_manifest_response`) and serves it on `/state` and `/capabilities` |
| Validation | `turn.node_validate` (same contract) | `rulesOf`, `preflight` and the reservation all live in that contract | None. Enable `provisional_reservation` per campaign via `contract_features` in the published context |
| New event kinds | Free-form kinds; `RESERVED_KINDS` excludes them | `reservation_*`, `substep_resolved`, `hand_state`, `mode_transition`, `combo_*` are allowed | Decide which are provider-proposable (substeps, hand_state) and which are gateway-only (reservation_*, mode_transition) |
| Player API | `GET /state`, `POST /actions` (stale check on revision, head and context) | The stale check already enforces ruling 1's "stale" release condition | On `STALE` or withdrawal, call `release(..., action.status)` |

Smallest safe M14 step: the gateway serves `GET /v1/campaigns/{id}/capabilities` from `gateway_manifest_response` on a sandbox campaign. It is read-only, with no ledger writes and no Datapad change.

## Requires owner approval

1. **Shed-door correction:** append the `world_correction` event (prepared, not appended).
2. **Live adoption of each sandbox contract:** `provisional_reservation`, the basis-cited cost rulings, structured substeps, `hand_state`, `mode_transition`. Each needs a versioned runbook and processor change.
3. **Event-kind authority:** which new kinds GM providers may propose and which only the gateway writes.
4. **Live manifest:** whether the hosted M13 Datapad should show "not in this test" (requires the gateway to serve the manifest).
5. **Flow v2 in any player-facing build:** it is sandbox-only today.
