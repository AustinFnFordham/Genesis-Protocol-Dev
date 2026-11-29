# M14 hosted pilot integration

This branch is based on the Oracle pilot release `1838b5c`. The GitHub and Sites repositories have independent histories. The Datapad source is on the existing Sites repository's `dev/m14-unified-hosted-pilot` branch at `35ad8c431d9e47d23f9deba00da58fa59fdc7526`.

## Integration matrix

| Area | Evidence and current connection | Release dependency |
| --- | --- | --- |
| Scene plan, custom text, conditional steps | Hosted M13 accepts ordered declarations under one action ID, routes to a signed GM, and refreshes the published ledger. The new read-only preflight invokes the same CC-011 turn contract at the exact public cursor. It neither queues the action nor charges a cost. | Hosted M14 acceptance must exercise dialogue, an NPC response, environmental interaction and recovery through the actual Datapad. |
| Capability manifest | M14 creates the CC-011 v1 manifest from published player context. The Datapad checks the digest, context and mode. Older M13 snapshots without a manifest still load. | The current manifest lists published option IDs. The exact Tactical Composer card grants, action categories and trigger data require the encounter projection. |
| Compound actions and public projection | The signed GM may submit ordered, bounded substep evidence keyed to declared steps. The gateway validates it with CC-011 and feeds it into the action's existing Atomic batch. The public Datapad shows committed public evidence with ledger IDs. | Substep evidence describes execution. It carries no independent authority to change resources, XP or items. |
| Provisional reservations and cost reconciliation | CC-011 implements a throwaway-campaign processor, with explicit hold/release and a basis for settlement. M14 preflight can expose projected costs without spending them. | Hosted combat must settle against the encounter's latest budget inside the action's existing durable transaction. A plan can stop in the middle of a sequence and spend less than the preflight estimate. |
| Hands and equipment | M13 already projects equipment from the ledger when requested by turn context. CC-011 demonstrates structured `hand_state` and CC-010.2 audits stable identities. | A trusted encounter or world-state producer must link held objects to real entities and record transfers. The separately proposed Hask Meadow correction is outside this work. |
| Scene ⇄ Combat and turn continuation | CC-009 and CC-010.2 demonstrate both modes, reauthorization after interruption and an explicit End Turn control. The shared validation module has been integrated selectively. | Oracle needs an encounter controller for mode transitions, initiative, current actor, partial consumption and End Turn. A GM narration cannot establish a mode transition. |
| Tactical Composer and player checkpoints | The combat slice already projects owned cards and filters opponent information. Its sandbox service authenticates player requests and persists roll/reaction checkpoints in its own session journal. | Adapt the existing combat worker to the pilot action/lease identity and accepted receipts. The pilot has no player checkpoint endpoint or durable replay bridge to this session journal. |
| Combo Inspiration and Flow v2 | CC-010 scores structured synergy. CC-011 derives Flow v2 from completed Atomic sandbox events. | The campaign adapter must produce trusted `action_resolved`, `combo_attempted`, `combo_confirmed` and response evidence. Names and Flow scores grant no capability. |
| Progression | Existing names and catalog distinctions are applicable to displayed cards. | Class, species, mastery and Crucible adoption remain outside the integration. |

The CC-011 sandbox's separate reservation and mechanics batches are evidence for the contract, while the hosted path here retains the M13 action batch as the single commit unit. CC-010.2 is the regression baseline, with CC-011 supplying the contract functions. The hosted app does not use the separate sandbox dice journal as campaign authority.

## Reproduction

- Gateway suites: `python3 -B -m unittest discover -s development/gm_provider` and `python3 -B -m unittest discover -s development/gm_provider/conformance`.
- Focused signed path: `python3 -B development/gm_provider/test_mobile_reconciliation.py DiskRecovery.test_player_http_and_signed_gm_share_disposable_git_pilot`. This exercises a disposable Git authority and signed authentication fixtures. It tests access separation, stale context, replay, reserved event kinds, compound step provenance and published receipt evidence.
- Datapad source: `npm run build && npm test`. The adapter reads the pilot's public cursor and projection, keeps the player token server-side, and retains M13's action ID recovery path.
- Claude baselines: run `bash development/run_all_checks.sh` at `40c6c8176570b7be18a1e49523228f217b668682` and `3a0f0ec50250a524d1ade1417b0ade7ab69d4f6c` in isolated worktrees with Playwright Chromium and the suite's Python and Node prerequisites.

## Hosted release boundary

The live private Datapad was verified on version 9 (`a9fc60ff25100e936068ed3f764296a078ccef2e`). Oracle pilot gateway files matched `1838b5cf9d9ce02cfb0c025010131b4c80b34cb8`. Its authenticated player cursor remained revision 40, head `evt_0043`, with no action in flight. The separate Oracle staging application remained `01e7740719090607bd29190ba07049cde620cd83` and its clean authority remained `350c9da29ed2d7d667f147421d9d15b5471cd4d2`. The protected `shared-1` cursor and public digest matched the baseline, with `shared-0002` queued for `gpt-session` and zero accepted rolls.

The release remains gated on the combat authority adapter and a complete hosted acceptance. Restore the app using the Sites version 9 deployment if a future candidate fails. Restore the pilot-only gateway code to the verified `1838b5c` export and restart only `genesis-datapad-pilot.service`; keep the authority, OAuth, environment and storage generation in place. A code rollback must never rewind an accepted receipt or ledger commit.
