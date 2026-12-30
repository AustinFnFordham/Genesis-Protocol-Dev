# Combat Test 06 — Off-Balance, Mechanical Payoffs, Grounded Recovery

**Fixture:** `CW06-OFFBALANCE-PAYOFF`  
**Status:** Completed isolated three-hand conversational playtest; Authority Level 7 candidate mechanics, not production implementation or Registry promotion.  
**Date:** December 28–29, 2026  
**Continuity:** New report appended to `docs/cow-playtest-2026-12-27`; prior state-based trial and accepted [contextual adaptation C](contest-of-wills-state-based-combat-contextual-adaptation-addendum-2026-12-28.md) remain unchanged.

## Executive result

- Fifteen absolute beats completed; normal battlefield initiative returned to Rassira. No ordinary turn action or refresh executed.
- Aero's final Hand 1 balance disruption created Off-Balance; it persisted into Hand 2 and was cleared only after Rhowarr passed a voluntary movement check (16+4=20 vs DC12). The actual additional whip pull was **not** realized because the bind failed.
- Aero's Hand 2 Foot Sweep caused Prone (17 vs 11, margin +6), invalidating Rhowarr's queued movement and standing strike. No Off-Balance payoff was active; the sweep was an ordinary strong success.
- Hand 3 tested two real recovery interruptions: first succeeded (22 vs 11), second failed (12 vs 22), permitting a legal stand without extra movement. Contextual adaptation C converted the final grounded entry to a standing clinch with the same allocated card; the clinch failed, but the legal attempt executed.
- No damage, actual whip bind, pin, paired regional restraint, or downstream physical setup/payoff was successfully realized. Do not treat these unexercised paths as validated. The recovery interruption itself was tested both ways.
- Final Endurance Aero 17/22, Rassira 14/22, Rhowarr 15/24; all HP unchanged. Aero has one Resolve, three Force Points and pending Spark +2, GM Ruin one. No active links or conditions.
- This was controlled fixture testing, not blinded autonomous-agent play, not a statistical power study, and not an implemented runtime regression.

## Test contract

Aero's chosen sequences were locked before pre-generating five independent d20 faces for each hand using Python `secrets.randbelow(20)+1`. Each ticket belonged only to its assigned beat's first eligible Aero d20 check; unused tickets closed without transfer. Other eligible dice were independently drawn with `secrets.randbelow(sides)+1` only after full-hand submission. No rerolls or selective sampling. The records include 15 pre-generated player tickets, 11 used, 4 unused, 60 newly generated dice used in resolution, and 19 resolution receipts. The 71 actual resolution dice uses are distinct from all 75 generated faces (including the 4 unused tickets). Source journals use chronological unique receipt IDs.

All participants have five explicitly allocated slots per hand, revalidated per beat. A real trigger is required for a reserved response. Ordinary initiative and Tempo are not substitutes for Endurance. The separate adaptation C policy retains intention, target legality, acquisition/compatible candidate profile, physical region requirements, and allocated card/resources; does not grant free attacks or movement. Specific numerical profiles and candidate effects were locked before each hand. The reference rules are the raw lock documents below, not new canonical rules.

5-ft public grid (7x5, bottom-left one-based, Chebyshev distance). Slots and timing are candidate procedures. All NPC/ally hands were scripted controlled test commitments; no independent-agent decision claim. Fate and Effort settlements follow the source lock. No actual tie continuation or damage roll was needed in this run.

## Starting and final state by hand

| Checkpoint | Aero | Rassira | Rhowarr | Aero Resolve | GM Ruin | Pending minor |
| --- | --- | --- | --- | --- | --- | --- |
| H1 Start | (4, 3); standing; HP 23; E 22 | (6, 4); standing; HP 20; E 22 | (4, 4); standing; HP 32; E 24 | 0 | 0 | {} |
| H1 End | (4, 3); standing; HP 23; E 17 | (6, 4); standing; HP 20; E 19 | (5, 3); standing; HP 32; E 21 | 1 | 0 | {} |
| H2 Start | (4, 3); standing; HP 23; E 17 | (6, 4); standing; HP 20; E 19 | (5, 3); standing; HP 32; E 21 | 1 | 0 | {} |
| H2 End | (4, 3); standing; HP 23; E 19 | (5, 3); standing; HP 20; E 19 | (4, 4); prone; HP 32; E 21 | 0 | 1 | {} |
| H3 Start | (4, 3); standing; HP 23; E 19 | (5, 3); standing; HP 20; E 19 | (4, 4); prone; HP 32; E 21 | 0 | 1 | {} |
| H3 End | (4, 3); standing; HP 23; E 17 | (5, 3); standing; HP 20; E 14 | (4, 4); standing; HP 32; E 15 | 1 | 1 | {"Aero": 2} |

## Committed hands and actual replay

### Hand 1 — beats 1–5

| Beat | Aero | Rassira | Rhowarr |
| --- | --- | --- | --- |
| 1 | Angle — Disrupt Balance | Whip Bind; on successful bind with live unused Off-Balance, pull Rhowarr to (5,4) if legal; otherwise no pull | Hold Position, no guard modifier or active attack |
| 2 | React — Circular Redirection | Paid Sustain if link exists; otherwise Hold | Voluntary step to (5,3), only if unoccupied and compatible with all active holds; resolve Off-Balance movement check if live |
| 3 | Attack — Clinch Entry | Paid Sustain if link exists; otherwise Hold | Break Whip Control if live; otherwise Hold |
| 4 | React — Duck and Weave (Strikes Only) | Paid Sustain if link exists; otherwise Hold | Controlled Body Strike against adjacent Aero if eligible free limb |
| 5 | Angle — Disrupt Balance | Brace tether if live; otherwise Hold | Hold Position |

**Execution / animation receipt map**

| Beat | Actor | Executed action | Result | Reason / context | Actual animation | Receipt(s) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Aero | Disrupt Balance | strong_failure |  | angle_disruption_resisted_or_no_new_state | CW06-H1-B01-R01 |
| 1 | Rassira | Whip Bind / Conditional Pull | strong_failure |  | whip_bind_missed | CW06-H1-B01-R02 |
| 1 | Rhowarr | Hold Position | held position | scripted hold; no guard modifier or active attack | hold_stance | — |
| 2 | Rassira | Hold Position | held position | controlled sustain fallback: no live whip link | hold_stance | — |
| 2 | Rhowarr | Voluntary step to (5,3) | moved |  | voluntary_step | CW06-H1-B02-R03 |
| 2 | Aero | Circular Redirection | skipped | reserve expired at end of slot2; voluntary movement is not a qualifying attack/control trigger | — | — |
| 3 | Aero | Clinch Entry | strong_failure |  | clinch_denied | CW06-H1-B03-R04 |
| 3 | Rassira | Hold Position | held position | controlled sustain fallback: no live whip link | hold_stance | — |
| 3 | Rhowarr | Hold Position | held position | controlled escape fallback; no live whip link | hold_stance | — |
| 4 | Rassira | Hold Position | held position | controlled sustain fallback: no live whip link | hold_stance | — |
| 4 | Rhowarr | Controlled Body Strike / Aero Duck and Weave | strong_success |  | duck_weave_evade | CW06-H1-B04-R05 |
| 5 | Aero | Disrupt Balance | strong_success |  | angle_disruption_off_balance | CW06-H1-B05-R06 |
| 5 | Rassira | Hold Position | held position | controlled brace fallback; no live whip link | hold_stance | — |
| 5 | Rhowarr | Hold Position | held position | scripted hold position | hold_stance | — |

**Reserved d20s**

| Beat | Ticket ID | Face | Disposition | Resolution receipt / reason |
| --- | --- | --- | --- | --- |
| 1 | CW06-H1-PD20-B01 | 19 | used | CW06-H1-B01-R01 |
| 2 | CW06-H1-PD20-B02 | 19 | unused | no eligible Aero d20 check before beat ended |
| 3 | CW06-H1-PD20-B03 | 5 | used | CW06-H1-B03-R04 |
| 4 | CW06-H1-PD20-B04 | 6 | used | CW06-H1-B04-R05 |
| 5 | CW06-H1-PD20-B05 | 19 | used | CW06-H1-B05-R06 |

**Complete resolution dice and costs**

| Receipt | Action | Raw dice in draw order | Result | Endurance cost |
| --- | --- | --- | --- | --- |
| CW06-H1-B01-R01 | Aero Disrupt Balance | Aero committed d20 d20=19, Rhowarr d20 d20=20, Aero Effort d4=4, Rhowarr Effort d4=1 | 22 vs 25 m-3 strong_failure; Fate none; nudge +0; carried +0 | 1/0 (party/Rhowarr) |
| CW06-H1-B01-R02 | Rassira Whip Bind | Rassira d20 d20=4, Rhowarr d20 d20=13, Rassira Effort d4=4, Rhowarr Effort d4=1 | 8 vs 18 m-10 strong_failure; Fate none; nudge +0; carried +0 | 3/0 (party/Rhowarr) |
| CW06-H1-B02-R03 | Rhowarr voluntary step to (5,3) | Rhowarr movement Effort d4=4 | unopposed execution | 1 |
| CW06-H1-B03-R04 | Aero Clinch Entry | Aero committed d20 d20=5, Rhowarr d20 d20=16, Aero Fate d6=6, Aero Effort d4=4, Rhowarr Effort d4=4 | 9 vs 21 m-12 strong_failure; Fate Resolve; nudge +1; carried +0 | 3/1 (party/Rhowarr) |
| CW06-H1-B04-R05 | Aero Duck and Weave vs Rhowarr Controlled Body Strike | Aero committed d20 d20=6, Rhowarr d20 d20=1, Aero Fate d6=4, Aero Effort d4=2, Rhowarr Effort d4=2 | 10 vs 4 m+6 strong_success; Fate Spark; nudge +1; carried +0 | 0/0 (party/Rhowarr) |
| CW06-H1-B05-R06 | Aero Disrupt Balance | Aero committed d20 d20=19, Rhowarr d20 d20=12, Aero Effort d4=3, Rhowarr Effort d4=4 | 24 vs 17 m+7 strong_success; Fate none; nudge +0; carried +2 | 1/1 (party/Rhowarr) |

### Hand 2 — beats 6–10

| Beat | Aero | Rassira | Rhowarr |
| --- | --- | --- | --- |
| 6 | Move — Breathing Reset | Whip Bind with conditional 5ft pull to (5,4) exploiting still-active Off-Balance | Voluntary step to (4,4) if legal; DC12 Balance check while Off-Balance active |
| 7 | Special — Spend Resolve (reserve 1 for slot3 only) | Paid Sustain if live, otherwise Hold | Hold Position |
| 8 | Angle — Disrupt Balance (Resolve enhancement) | Paid Sustain if live, otherwise Hold (do not consume new balance opening) | Hold Position |
| 9 | Attack — Foot Sweep | Step to (5,3) if legal, else (5,4) if legal, otherwise Hold; preserve live whip geometry | Voluntary step to (5,4) if standing and legal and not already there; check active Off-Balance if present; otherwise Hold |
| 10 | React — Protective Assistance | Paid Sustain if live, otherwise Hold | Controlled strike against Rassira if standing, adjacent and eligible free striking limb; otherwise Hold |

**Execution / animation receipt map**

| Beat | Actor | Executed action | Result | Reason / context | Actual animation | Receipt(s) |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | Aero | Breathing Reset | recovered |  | breathing_reset | CW06-H2-B06-R01 |
| 6 | Rassira | Whip Bind / Conditional Pull | strong_failure |  | whip_bind_missed | CW06-H2-B06-R02 |
| 6 | Rhowarr | Voluntary step to (4,4) | moved |  | voluntary_step | CW06-H2-B06-R03 |
| 7 | Aero | Reserve Resolve for Disrupt Balance | Resolve reserved for beat8 |  | — | — |
| 7 | Rassira | Hold Position | held position | controlled sustain fallback: no live whip link | hold_stance | — |
| 7 | Rhowarr | Hold Position | held position | scripted hold position | hold_stance | — |
| 8 | Aero | Enhanced Disrupt Balance | strong_failure |  | angle_disruption_resisted_or_no_new_state | CW06-H2-B08-R04 |
| 8 | Rassira | Hold Position | held position | controlled sustain fallback: no live whip link | hold_stance | — |
| 8 | Rhowarr | Hold Position | held position | scripted hold position | hold_stance | — |
| 9 | Aero | Foot Sweep | strong_success |  | foot_sweep_prone | CW06-H2-B09-R05 |
| 9 | Rassira | Supporting Step | moved |  | support_step | CW06-H2-B09-R06 |
| 9 | Rhowarr | Hold Position | held position | grounded, already there, or committed step ineligible | hold_stance | — |
| 10 | Rassira | Hold Position | held position | controlled sustain fallback: no live whip link | hold_stance | — |
| 10 | Aero | Protective Assistance | skipped | no eligible strike trigger before reserve expiry | — | — |
| 10 | Rhowarr | Hold Position | held position | no legal committed strike | hold_stance | — |

**Reserved d20s**

| Beat | Ticket ID | Face | Disposition | Resolution receipt / reason |
| --- | --- | --- | --- | --- |
| 6 | CW06-H2-PD20-B01 | 18 | unused | no eligible Aero d20 check before beat ended |
| 7 | CW06-H2-PD20-B02 | 18 | unused | no eligible Aero d20 check before beat ended |
| 8 | CW06-H2-PD20-B03 | 3 | used | CW06-H2-B08-R04 |
| 9 | CW06-H2-PD20-B04 | 14 | used | CW06-H2-B09-R05 |
| 10 | CW06-H2-PD20-B05 | 14 | unused | no eligible Aero d20 check before beat ended |

**Complete resolution dice and costs**

| Receipt | Action | Raw dice in draw order | Result | Endurance cost |
| --- | --- | --- | --- | --- |
| CW06-H2-B06-R01 | Aero Breathing Reset | Aero Effort d4=1 | unopposed execution | 0 |
| CW06-H2-B06-R02 | Rassira Whip Bind | Rassira d20 d20=1, Rhowarr d20 d20=6, Rassira Fate d6=1, Rassira Effort d4=1, Rhowarr Effort d4=2 | 5 vs 11 m-6 strong_failure; Fate Ruin; nudge +0; carried +0 | 0/0 (party/Rhowarr) |
| CW06-H2-B06-R03 | Rhowarr voluntary step to (4, 4) | Rhowarr d20 d20=16, Rhowarr movement Effort d4=2 | Balance 20 vs DC12, passed=True | 0 |
| CW06-H2-B08-R04 | Aero Resolve-enhanced Disrupt Balance | Aero committed d20 d20=3, Rhowarr d20 d20=20, Aero Effort d4=2, Rhowarr Effort d4=2 | 10 vs 25 m-15 strong_failure; Fate none; nudge +0; carried +0 | 0/0 (party/Rhowarr) |
| CW06-H2-B09-R05 | Aero Foot Sweep | Aero committed d20 d20=14, Rhowarr d20 d20=6, Aero Effort d4=1, Rhowarr Effort d4=1 | 17 vs 11 m+6 strong_success; Fate none; nudge +0; carried +0 | 0/0 (party/Rhowarr) |
| CW06-H2-B09-R06 | Rassira supporting step | Rassira Effort d4=2 | unopposed execution | 0 |

### Hand 3 — beats 11–15

| Beat | Aero | Rassira | Rhowarr |
| --- | --- | --- | --- |
| 11 | Attack — Axe Kick (candidate) | Whip Bind on Rhowarr left arm if legal (otherwise hold) | Grounded defensive hold (no bonus, ordinary resistance only) |
| 12 | React — Interrupt Recovery (candidate) | Sustain existing whip link, otherwise hold | Recover footing if prone, escape dominant torso pin instead if one exists, otherwise hold |
| 13 | Attack — Controlled Downward Strike (candidate) | Sustain existing whip link, otherwise retry Whip Bind on Rhowarr left arm if legal | Hold current posture (no bonus, ordinary resistance only) |
| 14 | React — Interrupt Recovery (candidate) | Sustain existing whip link, otherwise hold | Recover footing if prone, escape dominant torso pin instead if one exists, otherwise hold |
| 15 | Attack — Grounded Control Entry (candidate) | Sustain existing whip link, otherwise hold | Recover footing if prone, escape dominant torso pin instead if one exists, otherwise hold |

**Execution / animation receipt map**

| Beat | Actor | Executed action | Result | Reason / context | Actual animation | Receipt(s) |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | Aero | Axe Kick | strong_failure |  | training_strike_resisted | CW06-H3-B11-R01 |
| 11 | Rassira | Whip Bind | strong_failure |  | whip_bind_missed | CW06-H3-B11-R02 |
| 11 | Rhowarr | Hold Position | held | controlled defense, ordinary resistance only | hold_current_posture | — |
| 12 | Rassira | Hold Position | held | no live link | hold_current_posture | — |
| 12 | Aero | Interrupt Recovery | strong_success |  | interrupt_rise | CW06-H3-B12-R03 |
| 12 | Rhowarr | Recover Footing | recovery_interrupted |  | same_resolved_exchange_no_new_action | CW06-H3-B12-R03 |
| 13 | Aero | Controlled Downward Strike | qualified_failure |  | training_strike_resisted | CW06-H3-B13-R04 |
| 13 | Rassira | Whip Bind | qualified_failure |  | whip_bind_missed | CW06-H3-B13-R05 |
| 13 | Rhowarr | Hold Position | held | controlled defense, ordinary resistance only | hold_current_posture | — |
| 14 | Rassira | Hold Position | held | no live link | hold_current_posture | — |
| 14 | Aero | Interrupt Recovery | strong_failure |  | rise_completed | CW06-H3-B14-R06 |
| 14 | Rhowarr | Recover Footing | recovery_completed |  | same_resolved_exchange_no_new_action | CW06-H3-B14-R06 |
| 15 | Aero | Standing Clinch Entry | qualified_failure |  | control_entry_resisted | CW06-H3-B15-R07 |
| 15 | Rassira | Hold Position | held | no live link | hold_current_posture | — |
| 15 | Rhowarr | Hold Position | held | standing already or no eligible recovery | hold_current_posture | — |

**Reserved d20s**

| Beat | Ticket ID | Face | Disposition | Resolution receipt / reason |
| --- | --- | --- | --- | --- |
| 11 | CW06-H3-PD20-B01 | 6 | used | CW06-H3-B11-R01 |
| 12 | CW06-H3-PD20-B02 | 19 | used | CW06-H3-B12-R03 |
| 13 | CW06-H3-PD20-B03 | 19 | used | CW06-H3-B13-R04 |
| 14 | CW06-H3-PD20-B04 | 9 | used | CW06-H3-B14-R06 |
| 15 | CW06-H3-PD20-B05 | 6 | used | CW06-H3-B15-R07 |

**Complete resolution dice and costs**

| Receipt | Action | Raw dice in draw order | Result | Endurance cost |
| --- | --- | --- | --- | --- |
| CW06-H3-B11-R01 | Axe Kick | Aero Contest d20 d20=6, Rhowarr Resistance d20 d20=20, Aero Fate d6=6, Aero Effort d4=1, Rhowarr Effort d4=3 | 10 vs 25 m-15 strong_failure; Fate Resolve; nudge +1; carried +0 | 0/1 (party/Rhowarr) |
| CW06-H3-B11-R02 | Whip Bind | Rassira Contest d20 d20=6, Rhowarr Resistance d20 d20=17, Rassira Fate d6=4, Rassira Effort d4=3, Rhowarr Effort d4=3 | 11 vs 22 m-11 strong_failure; Fate Spark; nudge +1; carried +0 | 2/1 (party/Rhowarr) |
| CW06-H3-B12-R03 | Interrupt Recovery vs Rhowarr Stand | Aero Contest d20 d20=19, Rhowarr Resistance d20 d20=6, Aero Effort d4=2, Rhowarr Effort d4=4 | 22 vs 11 m+11 strong_success; Fate none; nudge +0; carried +0 | 1/1 (party/Rhowarr) |
| CW06-H3-B13-R04 | Controlled Downward Strike | Aero Contest d20 d20=19, Rhowarr Resistance d20 d20=19, Aero Effort d4=2, Rhowarr Effort d4=4 | 22 vs 24 m-2 qualified_failure; Fate none; nudge +0; carried +0 | 0/1 (party/Rhowarr) |
| CW06-H3-B13-R05 | Whip Bind | Rassira Contest d20 d20=8, Rhowarr Resistance d20 d20=10, Rassira Effort d4=4, Rhowarr Effort d4=3 | 14 vs 15 m-1 qualified_failure; Fate none; nudge +0; carried +2 | 3/1 (party/Rhowarr) |
| CW06-H3-B14-R06 | Interrupt Recovery vs Rhowarr Stand | Aero Contest d20 d20=9, Rhowarr Resistance d20 d20=17, Aero Effort d4=2, Rhowarr Effort d4=3 | 12 vs 22 m-10 strong_failure; Fate none; nudge +0; carried +0 | 1/1 (party/Rhowarr) |
| CW06-H3-B15-R07 | Standing Clinch Entry | Aero Contest d20 d20=6, Rhowarr Resistance d20 d20=10, Aero Fate d6=2, Aero Effort d4=1, Rhowarr Effort d4=2 | 10 vs 15 m-5 qualified_failure; Fate Spark; nudge +1; carried +0 | 0/0 (party/Rhowarr) |

## Decision evidence and unresolved design questions

| Question | Result from this fixture | Disposition |
|---|---|---|
| Actual Off-Balance movement restriction | Beat 6: d20=16 +4 vs DC12; successful move clears state | Exercised successful branch; failure branch still untested |
| Off-Balance physical payoff (extra whip pull) | Both early bind opportunities failed; no automatic +2, forced movement or HP damage | Unverified; test with a pre-established state and a controlled successful bind |
| Prone invalidates standing actions | Beat 9 sweep grounded Rho, cancelling committed movement and next standing strike | Exercised |
| Recovery response | Beat 12 prevented rise, beat 14 failed to prevent rise | Both branches exercised |
| Localized restraint + grounded positional pin | No bind succeeded and Rho stood before final attempt | Unverified; test distinct regional links and separate escape/recovery |
| Contextual adaptation C | Beat 15 grounded entry replaced with standing clinch, rolled and failed, no extra slot | Eligibility success, not hit success |
| Resolve enhanced action | Beat 7 reserved 1, beat 8 debited 1 and added +4; without Resolve margin −19, with −15; both strong failure vs natural20 | Resource path exercised, effect size not proven |
| Resolve as per-card enhancement | Austin proposed attaching Resolve to a specific action rather than using a separate slot; this fixture retained the separate slot | Candidate UX/design question; no implementation or canonical rule change |
| Reaction eligibility | H1 circular redirection expired on ordinary movement; duck and weave answered actual strike; H2 protective assistance expired without valid strike | Trigger gating exercised; successful assistance unverified |
| Endurance as attrition | Hand 3 costs Aero 2, Rassira 5, Rhowarr 6. Neither side inflicts HP damage | Observed in one stochastic run; party aggregate spent 7 vs Rho 6, not evidence of automatic 2v1 advantage |
| Ticket batching | 4/5, 2/5, 5/5 d20 tickets consumed | Per-beat reservations, automatic checks and unused closures verified |
| Normal initiative | Hand3 closes window and returns Rassira as next combatant | Handback present; no ordinary follow-up roll |

Aero cards executed: Hand1 4/5 (one untriggered reaction); Hand2 4/5 (one untriggered protective response, includes reset and reservation); Hand3 5/5 (one preauthorized contextual substitution). This metric is card execution, **not** number of d20 rolls, successful outcomes, or physical payoffs. Actual HP damage is zero throughout.

### Next isolated test (recommended only)

1. Start a new fixture with a compatible live whip arm link and explicitly established prone posture; preserve Test 06 as the untouched stochastic control.
2. Force **test conditions**, not live rolls: use an explicitly labeled deterministic supplied-face fixture to exercise qualified and strong success, failure and tie for grounded control entry, then a separate pin escape; verify directed regional occupancy, legal range, correct link release, and resource/animation receipts. Do not attach supplied faces to the actual random-run history.
3. Compare the same baseline successful bind against an eligible Off-Balance target with and without the mechanical pull payoff. Show displacement actually changes legal options; no generic +2 and no double consumption. Separately exercise failed voluntary balance movement.
4. Test compatible simultaneous holds, incompatible same-region link rejection, actual protective assistance trigger, and the failed escape/stand paths.
5. Compare optional per-card Resolve enhancement with the separate-card baseline, preserving natural-result overrides, resource limits and actual action legality. Do not presume a successful check merely because Resolve was spent.
6. Continue to record setup producer, state instance, consumer, actual effect, positions/posture, and animation transitions. Verify multi-agent independent commitments separately; the present fixture was controlled.

## Evidence integrity

Read-only audit before archival: each hand's original lock hash matches its ticket journal header; persisted ticket faces and identities match the result's dispositions; raw and consumed dice journal entries match each receipt's draw list in order; all receipt IDs are unique and all three journal completion markers are present. Hand2 starting state equals Hand1 final state; Hand3 starting state equals Hand2 final state, and stored parent SHA-256 values match the original result files. Receipt and journal verification is not seeded RNG replay or statistical validation. No new dice were rolled during archiving.

The appendix stores exact original source artifacts, including untouched lock/authorization plans, fixed dice tickets, append-only journals, and full results with per-event snapshots. Source hashes are provided so downstream readers can extract each fenced payload (retain the terminal LF only when the manifest says yes) and verify it. These are isolated fixture records, NOT live campaign saves; no changes to previous archives, production code, Registry, Hask Meadow or design promotion.

## Exact source artifact manifest

| Original filename | Bytes | Terminal LF | SHA-256 |
| --- | --- | --- | --- |
| cw06_hand1_lock.json | 5889 | yes | e909b162627c50a36d02d5669ddee23f9cedff241bc2c60c0baa0652abe426a9 |
| cw06_hand1_beat_authorization.json | 1731 | no | af00ae83fc66f210e25c5725df01fb6ecc6d456edd896221b732702cca3e1eec |
| cw06_hand1_batch_authorization.json | 661 | no | 5219ce80e015bbb89e64348869b3433bf5e885a761554cfbc1c6a0ac3606ca50 |
| cw06_h1_player_d20_tickets.jsonl | 982 | yes | fd519f9a14462bc46fcd5b42834f95ba8d9af26fced26e75ec11e1d145a6acd3 |
| cw06_h1_batch_receipts.jsonl | 27946 | yes | 4a076a5a7d6bf15e0a30cc412f1026e8a5848de3b8bd42f2cf45edac1a66bf5b |
| cw06_h1_batch_result.json | 40710 | no | 9c7be0b8c449b4df4eb61f3a6d0b167a2150a636557d6205c3d2ba025948df76 |
| cw06_hand2_lock.json | 9799 | yes | 92475ef2d46b6555415687992f8dec2c15f58393bed60dccec2efe82dcda25a2 |
| cw06_h2_player_d20_tickets.jsonl | 1074 | yes | 0bb42b0bb27feae85b1193705b124a5d955602e53235410783664b644f75dcfb |
| cw06_h2_batch_receipts.jsonl | 37567 | yes | 8f78ee88d00b3493d599588331030a7dce8e7597e921838c13d5bcba6a57b849 |
| cw06_h2_batch_result.json | 55045 | no | 1b0733e238e76032731af6a1b2b049081f78c1b66debd1b03e3ec5fa3c50f07f |
| cw06_hand3_lock.json | 12606 | yes | 3920f4bb4b146c065fd2a59020b836f9a747f874f74fe2b295a6ced8499a99c5 |
| cw06_h3_player_d20_tickets.jsonl | 1076 | yes | 03717aa209e046d6aa0e40c5c13a4d6c49b7639b6bcd206862777961acf822fd |
| cw06_h3_batch_receipts.jsonl | 39904 | yes | aa7f6a265770eec21f6fa69575e6a9a8365eb7fb9f06ef1b1381963c5c392d17 |
| cw06_h3_batch_result.json | 67512 | yes | 011843e54619a083ac286aa0cd1a740056be2091721b74176c0fdfa76182cc10 |

## Exact source artifacts

### cw06_hand1_lock.json

<details>
<summary>Expand cw06_hand1_lock.json</summary>

```json
{
  "id": "CW06-H1-LCK-001",
  "status": "locked_awaiting_player_roll",
  "fixture": "CW06-OFFBALANCE-PAYOFF",
  "scope": "isolated conversational sandbox, no live campaign or archive mutation",
  "hand": 1,
  "beat": 1,
  "coordinate_system": "public bottom-left one-based 7x5 grid, 5ft Chebyshev diagonal",
  "positions": {
    "Aero": [
      4,
      3
    ],
    "Rhowarr": [
      4,
      4
    ],
    "Rassira": [
      6,
      4
    ]
  },
  "blocked": [
    [
      1,
      5
    ],
    [
      2,
      5
    ],
    [
      6,
      2
    ],
    [
      7,
      2
    ],
    [
      3,
      1
    ],
    [
      7,
      5
    ]
  ],
  "postures": {
    "Aero": "standing",
    "Rhowarr": "standing",
    "Rassira": "standing"
  },
  "hp": {
    "Aero": 23,
    "Rhowarr": 32,
    "Rassira": 20
  },
  "endurance": {
    "Aero": 22,
    "Rhowarr": 24,
    "Rassira": 22
  },
  "resolve": {
    "Aero": 0,
    "Rassira": 0
  },
  "gm_ruin": 0,
  "force_points": {
    "Aero": 3
  },
  "links": [],
  "states": [],
  "pending": {},
  "equipment": {
    "Aero": "unarmed, both arms free",
    "Rhowarr": "unarmed sparring, both arms free",
    "Rassira": "single training whip, 10ft reach"
  },
  "cards": {
    "Aero": [
      "Angle — Disrupt Balance",
      "React — Circular Redirection",
      "Attack — Clinch Entry",
      "React — Duck and Weave (Strikes Only)",
      "Angle — Disrupt Balance"
    ],
    "Rassira": [
      "Whip Bind; on successful bind with live unused Off-Balance, pull Rhowarr to (5,4) if legal; otherwise no pull",
      "Paid Sustain if link exists; otherwise Hold",
      "Paid Sustain if link exists; otherwise Hold",
      "Paid Sustain if link exists; otherwise Hold",
      "Brace tether if live; otherwise Hold"
    ],
    "Rhowarr": [
      "Hold Position, no guard modifier or active attack",
      "Voluntary step to (5,3), only if unoccupied and compatible with all active holds; resolve Off-Balance movement check if live",
      "Break Whip Control if live; otherwise Hold",
      "Controlled Body Strike against adjacent Aero if eligible free limb",
      "Hold Position"
    ]
  },
  "intent": "Attack city and off balance",
  "npc_commitment_method": "scripted controlled test fixtures, not blind agents",
  "rules": {
    "disrupt_balance": {
      "actor": "Aero",
      "target": "Rhowarr",
      "party_mod": 3,
      "npc_mod": 5,
      "party_effort_tier": "light",
      "npc_effort_tier": "light",
      "effort_faces": [
        0,
        0,
        1,
        1
      ],
      "eligibility": "standing adjacent, at least one unrestricted limb, no equipment prerequisite",
      "outcomes": {
        "strong_success": "create off_balance; expires end of beat 2 unless legally cleared",
        "qualified_success": "create unstable; expires end of beat 2 unless cleared",
        "tie": "each loses 1 Endurance, continuation requires separate authorized roll, no fresh action Effort",
        "failure": "no setup or automatic damage"
      },
      "margin_bands": "<=-6 strong failure; -5..-1 qualified failure; 0 tie; +1..+4 qualified success; >=+5 strong success; opposed natural 1/20 override; equal naturals tie"
    },
    "fate": {
      "party_only": true,
      "trigger_faces": [
        1,
        5,
        6,
        10,
        11,
        15,
        16,
        20
      ],
      "symbols": [
        "Ruin",
        "Spark",
        "Strain",
        "Spark",
        "Strain",
        "Resolve"
      ],
      "nudge": "non-natural +1 on 2,4,6; -1 on 1,3,5; natural1 positive Spark or negative Ruin; natural20 positive Resolve or negative Strain; natural overrides, no nudge on naturals",
      "settlement": "minor immediately becomes temporary next eligible check +/-2, major bank; no uncommitted GM spend"
    },
    "payoff": "candidate replaces +2 modifier with one legal 5ft forced pull on successful Rassira Bind (+4 vs +5, moderate/light) exploiting live off_balance; no bonus check modifier from state, no automatic bind or HP damage; state payoff opportunity consumed only when success and legal pull actually executed; preserve physical off_balance through forced move and legal hold geometry; no extra attack or card",
    "movement": "Off-Balance voluntary step requires Rhowarr d20+4 vs DC12; success moves and clears state, failure no movement and paid light effort, state expires end of beat2; Unstable instead raises movement effort to moderate and clears on executed voluntary move; forced movement is not voluntary; no reroll to create ideal test",
    "reaction": "Circular Redirection requires actual compatible incoming attack or control declaration, not ordinary movement; may advance once through slot2, expires if no trigger. Duck and Weave actual strikes only; may advance once through slot4. Contextual adaptation C preserves intention, current legal resources, acquisition and card budget, no tactical adaptation spent. No numerical candidate profile introduced without disclosure before its roll.",
    "ordering": "Aero, Rassira, Rhowarr per beat; revalidate every action; actual paid costs; no extra action budget; no ordinary initiative refresh"
  },
  "first_roll_request": {
    "id": "CW06-H1-B01-AERO-01",
    "status": "pending",
    "dice_source": "Python secrets.randbelow(sides)+1; one immutable receipt per request, no random seed or face generated before player authorization",
    "draw_order": [
      "Aero d20",
      "Rhowarr d20",
      "Aero d6 only if retained d20 triggers Fate",
      "Aero light Effort d4",
      "Rhowarr light Effort d4"
    ],
    "pause_after": "Aero Disrupt Balance contest; revalidate and present Rassira controlled Bind next, no further action without appropriate resolution",
    "duplicate_policy": "if receipt already exists show original, never redraw; ties new request continuation"
  },
  "receipts": []
}
```

</details>

### cw06_hand1_beat_authorization.json

<details>
<summary>Expand cw06_hand1_beat_authorization.json</summary>

```json
{
  "lock_id": "CW06-H1-LCK-001",
  "source_lock_sha256": "e909b162627c50a36d02d5669ddee23f9cedff241bc2c60c0baa0652abe426a9",
  "scope": "isolated sandbox only",
  "authorization_mode": "one user press per full beat; no premature dice; supersedes original pause between individual contests only",
  "status": "awaiting_B01",
  "requests": [
    {
      "id": "CW06-H1-B01-FULL",
      "beat": 1,
      "status": "pending",
      "requires_prior_beat": null
    },
    {
      "id": "CW06-H1-B02-FULL",
      "beat": 2,
      "status": "pending",
      "requires_prior_beat": 1
    },
    {
      "id": "CW06-H1-B03-FULL",
      "beat": 3,
      "status": "pending",
      "requires_prior_beat": 2
    },
    {
      "id": "CW06-H1-B04-FULL",
      "beat": 4,
      "status": "pending",
      "requires_prior_beat": 3
    },
    {
      "id": "CW06-H1-B05-FULL",
      "beat": 5,
      "status": "pending",
      "requires_prior_beat": 4
    }
  ],
  "resolution": "Each press authorizes all and only valid rolls for all committed actions and actual triggered responses within that beat. Revalidate after each action; resolve with Python secrets.randbelow(sides)+1, record face sequence before narration and settle Fate/Effort. Conditional actions get no roll on failed prerequisites. Forced tie continuations of same commitments are covered by this beat authorization, bilateral cost, no extra action; stop if new player decision is actually required, exhausted or safety limit. Return results, checkpoint, next enabled beat button. No repeat rolling: existing request receipt must be returned, not regenerated. Never execute later beats before authorized, no fake d20 on reaction or automatic actions. No archive or live edits."
}
```

</details>

### cw06_hand1_batch_authorization.json

<details>
<summary>Expand cw06_hand1_batch_authorization.json</summary>

```json
{
  "lock_id": "CW06-H1-LCK-001",
  "previous_full_beat_authorization_sha256": "af00ae83fc66f210e25c5725df01fb6ecc6d456edd896221b732702cca3e1eec",
  "status": "awaiting_explicit_batch_submit",
  "mode": "stage five beat authorizations in chat, submit once, execute sequentially",
  "initial_staged_beats": [
    1
  ],
  "prior_B01_request": "superseded before any dice generation by user clarification; staged only",
  "on_submit": "authorize full beats 1 through 5 in order, valid dice per action only, record each receipt exactly once; do not roll before submit; no seed/face drawn before batch; preserve fixture and archive",
  "scope": "isolated sandbox"
}
```

</details>

### cw06_h1_player_d20_tickets.jsonl

<details>
<summary>Expand cw06_h1_player_d20_tickets.jsonl</summary>

```jsonl
{"lock_id":"CW06-H1-LCK-001","sha256_locked_checkpoint":"e909b162627c50a36d02d5669ddee23f9cedff241bc2c60c0baa0652abe426a9","purpose":"five player-visible reserved d20 tickets, no adjudication","generator":"Python secrets.randbelow(20)+1","status":"generation_started","scope":"isolated sandbox"}
{"ticket_id":"CW06-H1-PD20-B01","beat":1,"face":19,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H1-PD20-B02","beat":2,"face":19,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H1-PD20-B03","beat":3,"face":5,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H1-PD20-B04","beat":4,"face":6,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H1-PD20-B05","beat":5,"face":19,"status":"reserved","ownership":"Aero","transferable":false}
{"status":"complete","sha256":"a020d26cb86dc5cb9f0feb53c5fe9ce75725e166d49aaa87a5b28bb261bd8ca6","count":5,"adjudicated":false}
```

</details>

### cw06_h1_batch_receipts.jsonl

<details>
<summary>Expand cw06_h1_batch_receipts.jsonl</summary>

```jsonl
{"kind":"authorized_batch","lock_id":"CW06-H1-LCK-001","requests":["CW06-H1-B01-FULL","CW06-H1-B02-FULL","CW06-H1-B03-FULL","CW06-H1-B04-FULL","CW06-H1-B05-FULL"],"ticket_commitment":"a020d26cb86dc5cb9f0feb53c5fe9ce75725e166d49aaa87a5b28bb261bd8ca6","method":"Python secrets.randbelow(sides)+1, tickets fixed by beat, append raw faces once","profiles":{"clinch":"Previously tested H3 profile: Aero Acrobatics +3 vs Rhowarr Athletics +5; moderate/light; needs one free arm and adjacent standing target. Compatible live allied held-arm link +2 once on this particular clinch attempt (not the Off-Balance whip-pull payoff); consumes opportunity, not hold. Success establishes torso link, no whole-body pin, HP damage or forced motion.","escape":"Previously tested H2 profile: party Rassira whip +4, Rhowarr Athletics +5; light/moderate. NPC win removes only selected whip link. No automatic pull or damage.","strike":"Previously tested H3 controlled strike +3 vs Aero Acrobatics +3; light/light; Duck and Weave replaces ordinary defense on real trigger; no extra dodge movement or counter; NPC win d4+3 training damage (natural20 two d4+3).","sustain":"Paid sustain light effort, automatic if live valid whip link; brace light effort and candidate braced_tether one-use defensive +2 on escape next beat; Hold no roll. No new generic payoff. Off-Balance/Unstable expires after next beat (beat5 setup persists through beat6)."}}
{"kind":"receipt_started","id":"CW06-H1-B01-R01","beat":1,"action":"Aero Disrupt Balance"}
{"kind":"ticket_consumed","receipt":"CW06-H1-B01-R01","sides":20,"face":19,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B01"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R01","sides":20,"face":20,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R01","sides":4,"face":4,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R01","sides":4,"face":1,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H1-B01-R01","beat":1,"action":"Aero Disrupt Balance","draws":[{"sides":20,"face":19,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B01"},{"sides":20,"face":20,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":4,"face":4,"actor":"Aero","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":1,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Aero","party_d20":[19],"npc_d20":[20],"p":19,"n":20,"party_mod":3,"npc_mod":5,"minor":0,"bonus":0,"fate":null,"nudge":0,"symbol":null,"party_total":22,"npc_total":25,"margin":-3,"band":"strong_failure","party_effort":4,"npc_effort":1,"party_effort_cost":1,"npc_effort_cost":0,"party_tier":"light","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":1,"actor":"Aero","action":"Disrupt Balance","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":22,"Rhowarr":24,"Rassira":22},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":22},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":["CW06-H1-B01-R01"],"outcome":"strong_failure","created_state":null,"animation":"angle_disruption_resisted_or_no_new_state"}}
{"kind":"receipt_started","id":"CW06-H1-B01-R02","beat":1,"action":"Rassira Whip Bind"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R02","sides":20,"face":4,"actor":"Rassira","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R02","sides":20,"face":13,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R02","sides":4,"face":4,"actor":"Rassira","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B01-R02","sides":4,"face":1,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H1-B01-R02","beat":1,"action":"Rassira Whip Bind","draws":[{"sides":20,"face":4,"actor":"Rassira","label":"d20","source":"secrets.randbelow"},{"sides":20,"face":13,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":4,"face":4,"actor":"Rassira","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":1,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Rassira","party_d20":[4],"npc_d20":[13],"p":4,"n":13,"party_mod":4,"npc_mod":5,"minor":0,"bonus":0,"fate":null,"nudge":0,"symbol":null,"party_total":8,"npc_total":18,"margin":-10,"band":"strong_failure","party_effort":4,"npc_effort":1,"party_effort_cost":3,"npc_effort_cost":0,"party_tier":"moderate","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":1,"actor":"Rassira","action":"Whip Bind / Conditional Pull","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":22},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":["CW06-H1-B01-R02"],"outcome":"strong_failure","created_link":null,"payoff":null,"animation":"whip_bind_missed"}}
{"kind":"event","event":{"beat":1,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":[],"outcome":"held position","reason":"scripted hold; no guard modifier or active attack","animation":"hold_stance","effort":0}}
{"kind":"beat_complete","beat":1,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"ticket":{"ticket_id":"CW06-H1-PD20-B01","beat":1,"face":19,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B01-R01"}}
{"kind":"event","event":{"beat":2,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled sustain fallback: no live whip link","animation":"hold_stance","effort":0}}
{"kind":"receipt_started","id":"CW06-H1-B02-R03","beat":2,"action":"Rhowarr voluntary step to (5,3)"}
{"kind":"raw_face","receipt":"CW06-H1-B02-R03","sides":4,"face":4,"actor":"Rhowarr","label":"movement Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H1-B02-R03","beat":2,"action":"Rhowarr voluntary step to (5,3)","draws":[{"sides":4,"face":4,"actor":"Rhowarr","label":"movement Effort","source":"secrets.randbelow"}],"actor":"Rhowarr","base_destination":[5,3],"from_pos":[4,4],"to_pos":[5,3],"tier":"light","effort":4,"cost":1,"balance":null,"passed":true}}
{"kind":"event","event":{"beat":2,"actor":"Rhowarr","action":"Voluntary step to (5,3)","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":24,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":23,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":["CW06-H1-B02-R03"],"outcome":"moved","balance_test":null,"cleared_states":[],"animation":"voluntary_step"}}
{"kind":"event","event":{"beat":2,"actor":"Aero","action":"Circular Redirection","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":23,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":23,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":[],"outcome":"skipped","reason":"reserve expired at end of slot2; voluntary movement is not a qualifying attack/control trigger","animation":null,"effort":0,"diceAuthorized":false}}
{"kind":"ticket_unused","ticket":{"ticket_id":"CW06-H1-PD20-B02","beat":2,"face":19,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"beat_complete","beat":2,"state":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":23,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"ticket":{"ticket_id":"CW06-H1-PD20-B02","beat":2,"face":19,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"receipt_started","id":"CW06-H1-B03-R04","beat":3,"action":"Aero Clinch Entry"}
{"kind":"ticket_consumed","receipt":"CW06-H1-B03-R04","sides":20,"face":5,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B03"}
{"kind":"raw_face","receipt":"CW06-H1-B03-R04","sides":20,"face":16,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B03-R04","sides":6,"face":6,"actor":"Aero","label":"Fate","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B03-R04","sides":4,"face":4,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B03-R04","sides":4,"face":4,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H1-B03-R04","beat":3,"action":"Aero Clinch Entry","draws":[{"sides":20,"face":5,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B03"},{"sides":20,"face":16,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":6,"face":6,"actor":"Aero","label":"Fate","source":"secrets.randbelow"},{"sides":4,"face":4,"actor":"Aero","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":4,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Aero","party_d20":[5],"npc_d20":[16],"p":5,"n":16,"party_mod":3,"npc_mod":5,"minor":0,"bonus":0,"fate":6,"nudge":1,"symbol":"Resolve","party_total":9,"npc_total":21,"margin":-12,"band":"strong_failure","party_effort":4,"npc_effort":4,"party_effort_cost":3,"npc_effort_cost":1,"party_tier":"moderate","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":3,"actor":"Aero","action":"Clinch Entry","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":21,"Rhowarr":23,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":["CW06-H1-B03-R04"],"outcome":"strong_failure","created_link":null,"payoff":null,"animation":"clinch_denied"}}
{"kind":"event","event":{"beat":3,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled sustain fallback: no live whip link","animation":"hold_stance","effort":0}}
{"kind":"event","event":{"beat":3,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled escape fallback; no live whip link","animation":"hold_stance","effort":0}}
{"kind":"beat_complete","beat":3,"state":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"ticket":{"ticket_id":"CW06-H1-PD20-B03","beat":3,"face":5,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B03-R04"}}
{"kind":"event","event":{"beat":4,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled sustain fallback: no live whip link","animation":"hold_stance","effort":0}}
{"kind":"receipt_started","id":"CW06-H1-B04-R05","beat":4,"action":"Aero Duck and Weave vs Rhowarr Controlled Body Strike"}
{"kind":"ticket_consumed","receipt":"CW06-H1-B04-R05","sides":20,"face":6,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B04"}
{"kind":"raw_face","receipt":"CW06-H1-B04-R05","sides":20,"face":1,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B04-R05","sides":6,"face":4,"actor":"Aero","label":"Fate","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B04-R05","sides":4,"face":2,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B04-R05","sides":4,"face":2,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H1-B04-R05","beat":4,"action":"Aero Duck and Weave vs Rhowarr Controlled Body Strike","draws":[{"sides":20,"face":6,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B04"},{"sides":20,"face":1,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":6,"face":4,"actor":"Aero","label":"Fate","source":"secrets.randbelow"},{"sides":4,"face":2,"actor":"Aero","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":2,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Aero","party_d20":[6],"npc_d20":[1],"p":6,"n":1,"party_mod":3,"npc_mod":3,"minor":0,"bonus":0,"fate":4,"nudge":1,"symbol":"Spark","party_total":10,"npc_total":4,"margin":6,"band":"strong_success","party_effort":2,"npc_effort":2,"party_effort_cost":0,"npc_effort_cost":0,"party_tier":"light","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":4,"actor":"Rhowarr","action":"Controlled Body Strike / Aero Duck and Weave","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{"Aero":2}},"receipts":["CW06-H1-B04-R05"],"outcome_from_party":"strong_success","triggered":"Aero Duck and Weave replacing ordinary defense","damage":0,"animation":"duck_weave_evade"}}
{"kind":"beat_complete","beat":4,"state":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{"Aero":2}},"ticket":{"ticket_id":"CW06-H1-PD20-B04","beat":4,"face":6,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B04-R05"}}
{"kind":"receipt_started","id":"CW06-H1-B05-R06","beat":5,"action":"Aero Disrupt Balance"}
{"kind":"ticket_consumed","receipt":"CW06-H1-B05-R06","sides":20,"face":19,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B05"}
{"kind":"raw_face","receipt":"CW06-H1-B05-R06","sides":20,"face":12,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B05-R06","sides":4,"face":3,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H1-B05-R06","sides":4,"face":4,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H1-B05-R06","beat":5,"action":"Aero Disrupt Balance","draws":[{"sides":20,"face":19,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H1-PD20-B05"},{"sides":20,"face":12,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":4,"face":3,"actor":"Aero","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":4,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Aero","party_d20":[19],"npc_d20":[12],"p":19,"n":12,"party_mod":3,"npc_mod":5,"minor":2,"bonus":0,"fate":null,"nudge":0,"symbol":null,"party_total":24,"npc_total":17,"margin":7,"band":"strong_success","party_effort":3,"npc_effort":4,"party_effort_cost":1,"npc_effort_cost":1,"party_tier":"light","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":5,"actor":"Aero","action":"Disrupt Balance","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":22,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[],"pending":{"Aero":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"receipts":["CW06-H1-B05-R06"],"outcome":"strong_success","created_state":{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false},"animation":"angle_disruption_off_balance"}}
{"kind":"event","event":{"beat":5,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled brace fallback; no live whip link","animation":"hold_stance","effort":0}}
{"kind":"event","event":{"beat":5,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"receipts":[],"outcome":"held position","reason":"scripted hold position","animation":"hold_stance","effort":0}}
{"kind":"beat_complete","beat":5,"state":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"ticket":{"ticket_id":"CW06-H1-PD20-B05","beat":5,"face":19,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B05-R06"}}
{"kind":"batch_complete","final":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"receipts":6,"tickets":[{"ticket_id":"CW06-H1-PD20-B01","beat":1,"face":19,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B01-R01"},{"ticket_id":"CW06-H1-PD20-B02","beat":2,"face":19,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"},{"ticket_id":"CW06-H1-PD20-B03","beat":3,"face":5,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B03-R04"},{"ticket_id":"CW06-H1-PD20-B04","beat":4,"face":6,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B04-R05"},{"ticket_id":"CW06-H1-PD20-B05","beat":5,"face":19,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H1-B05-R06"}]}
```

</details>

### cw06_h1_batch_result.json

<details>
<summary>Expand cw06_h1_batch_result.json</summary>

```json
{
  "lock_id": "CW06-H1-LCK-001",
  "ticket_commitment": "a020d26cb86dc5cb9f0feb53c5fe9ce75725e166d49aaa87a5b28bb261bd8ca6",
  "requests": [
    "CW06-H1-B01-FULL",
    "CW06-H1-B02-FULL",
    "CW06-H1-B03-FULL",
    "CW06-H1-B04-FULL",
    "CW06-H1-B05-FULL"
  ],
  "batch_status": "complete",
  "hand": 1,
  "method": "Aero precommitted tickets; all additional eligible dice Python secrets.randbelow(sides)+1; journal append + fsync; no rerolls on duplicate",
  "profiles": {
    "clinch": "Previously tested H3 profile: Aero Acrobatics +3 vs Rhowarr Athletics +5; moderate/light; needs one free arm and adjacent standing target. Compatible live allied held-arm link +2 once on this particular clinch attempt (not the Off-Balance whip-pull payoff); consumes opportunity, not hold. Success establishes torso link, no whole-body pin, HP damage or forced motion.",
    "escape": "Previously tested H2 profile: party Rassira whip +4, Rhowarr Athletics +5; light/moderate. NPC win removes only selected whip link. No automatic pull or damage.",
    "strike": "Previously tested H3 controlled strike +3 vs Aero Acrobatics +3; light/light; Duck and Weave replaces ordinary defense on real trigger; no extra dodge movement or counter; NPC win d4+3 training damage (natural20 two d4+3).",
    "sustain": "Paid sustain light effort, automatic if live valid whip link; brace light effort and candidate braced_tether one-use defensive +2 on escape next beat; Hold no roll. No new generic payoff. Off-Balance/Unstable expires after next beat (beat5 setup persists through beat6)."
  },
  "starting_state": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        4,
        4
      ],
      "Rassira": [
        6,
        4
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "standing",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 22,
      "Rhowarr": 24,
      "Rassira": 22
    },
    "resolve": {
      "Aero": 0,
      "Rassira": 0
    },
    "gm_ruin": 0,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [],
    "pending": {}
  },
  "tickets": [
    {
      "ticket_id": "CW06-H1-PD20-B01",
      "beat": 1,
      "face": 19,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H1-B01-R01"
    },
    {
      "ticket_id": "CW06-H1-PD20-B02",
      "beat": 2,
      "face": 19,
      "status": "unused",
      "ownership": "Aero",
      "transferable": false,
      "receipt": null,
      "reason": "no eligible Aero d20 check before beat ended"
    },
    {
      "ticket_id": "CW06-H1-PD20-B03",
      "beat": 3,
      "face": 5,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H1-B03-R04"
    },
    {
      "ticket_id": "CW06-H1-PD20-B04",
      "beat": 4,
      "face": 6,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H1-B04-R05"
    },
    {
      "ticket_id": "CW06-H1-PD20-B05",
      "beat": 5,
      "face": 19,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H1-B05-R06"
    }
  ],
  "receipts": [
    {
      "id": "CW06-H1-B01-R01",
      "beat": 1,
      "action": "Aero Disrupt Balance",
      "draws": [
        {
          "sides": 20,
          "face": 19,
          "actor": "Aero",
          "label": "committed d20",
          "source": "reserved_ticket",
          "ticket_id": "CW06-H1-PD20-B01"
        },
        {
          "sides": 20,
          "face": 20,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 4,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 1,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Aero",
      "party_d20": [
        19
      ],
      "npc_d20": [
        20
      ],
      "p": 19,
      "n": 20,
      "party_mod": 3,
      "npc_mod": 5,
      "minor": 0,
      "bonus": 0,
      "fate": null,
      "nudge": 0,
      "symbol": null,
      "party_total": 22,
      "npc_total": 25,
      "margin": -3,
      "band": "strong_failure",
      "party_effort": 4,
      "npc_effort": 1,
      "party_effort_cost": 1,
      "npc_effort_cost": 0,
      "party_tier": "light",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    },
    {
      "id": "CW06-H1-B01-R02",
      "beat": 1,
      "action": "Rassira Whip Bind",
      "draws": [
        {
          "sides": 20,
          "face": 4,
          "actor": "Rassira",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 20,
          "face": 13,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 4,
          "actor": "Rassira",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 1,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Rassira",
      "party_d20": [
        4
      ],
      "npc_d20": [
        13
      ],
      "p": 4,
      "n": 13,
      "party_mod": 4,
      "npc_mod": 5,
      "minor": 0,
      "bonus": 0,
      "fate": null,
      "nudge": 0,
      "symbol": null,
      "party_total": 8,
      "npc_total": 18,
      "margin": -10,
      "band": "strong_failure",
      "party_effort": 4,
      "npc_effort": 1,
      "party_effort_cost": 3,
      "npc_effort_cost": 0,
      "party_tier": "moderate",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    },
    {
      "id": "CW06-H1-B02-R03",
      "beat": 2,
      "action": "Rhowarr voluntary step to (5,3)",
      "draws": [
        {
          "sides": 4,
          "face": 4,
          "actor": "Rhowarr",
          "label": "movement Effort",
          "source": "secrets.randbelow"
        }
      ],
      "actor": "Rhowarr",
      "base_destination": [
        5,
        3
      ],
      "from_pos": [
        4,
        4
      ],
      "to_pos": [
        5,
        3
      ],
      "tier": "light",
      "effort": 4,
      "cost": 1,
      "balance": null,
      "passed": true
    },
    {
      "id": "CW06-H1-B03-R04",
      "beat": 3,
      "action": "Aero Clinch Entry",
      "draws": [
        {
          "sides": 20,
          "face": 5,
          "actor": "Aero",
          "label": "committed d20",
          "source": "reserved_ticket",
          "ticket_id": "CW06-H1-PD20-B03"
        },
        {
          "sides": 20,
          "face": 16,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 6,
          "face": 6,
          "actor": "Aero",
          "label": "Fate",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 4,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 4,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Aero",
      "party_d20": [
        5
      ],
      "npc_d20": [
        16
      ],
      "p": 5,
      "n": 16,
      "party_mod": 3,
      "npc_mod": 5,
      "minor": 0,
      "bonus": 0,
      "fate": 6,
      "nudge": 1,
      "symbol": "Resolve",
      "party_total": 9,
      "npc_total": 21,
      "margin": -12,
      "band": "strong_failure",
      "party_effort": 4,
      "npc_effort": 4,
      "party_effort_cost": 3,
      "npc_effort_cost": 1,
      "party_tier": "moderate",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    },
    {
      "id": "CW06-H1-B04-R05",
      "beat": 4,
      "action": "Aero Duck and Weave vs Rhowarr Controlled Body Strike",
      "draws": [
        {
          "sides": 20,
          "face": 6,
          "actor": "Aero",
          "label": "committed d20",
          "source": "reserved_ticket",
          "ticket_id": "CW06-H1-PD20-B04"
        },
        {
          "sides": 20,
          "face": 1,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 6,
          "face": 4,
          "actor": "Aero",
          "label": "Fate",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 2,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 2,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Aero",
      "party_d20": [
        6
      ],
      "npc_d20": [
        1
      ],
      "p": 6,
      "n": 1,
      "party_mod": 3,
      "npc_mod": 3,
      "minor": 0,
      "bonus": 0,
      "fate": 4,
      "nudge": 1,
      "symbol": "Spark",
      "party_total": 10,
      "npc_total": 4,
      "margin": 6,
      "band": "strong_success",
      "party_effort": 2,
      "npc_effort": 2,
      "party_effort_cost": 0,
      "npc_effort_cost": 0,
      "party_tier": "light",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    },
    {
      "id": "CW06-H1-B05-R06",
      "beat": 5,
      "action": "Aero Disrupt Balance",
      "draws": [
        {
          "sides": 20,
          "face": 19,
          "actor": "Aero",
          "label": "committed d20",
          "source": "reserved_ticket",
          "ticket_id": "CW06-H1-PD20-B05"
        },
        {
          "sides": 20,
          "face": 12,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 3,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 4,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Aero",
      "party_d20": [
        19
      ],
      "npc_d20": [
        12
      ],
      "p": 19,
      "n": 12,
      "party_mod": 3,
      "npc_mod": 5,
      "minor": 2,
      "bonus": 0,
      "fate": null,
      "nudge": 0,
      "symbol": null,
      "party_total": 24,
      "npc_total": 17,
      "margin": 7,
      "band": "strong_success",
      "party_effort": 3,
      "npc_effort": 4,
      "party_effort_cost": 1,
      "npc_effort_cost": 1,
      "party_tier": "light",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    }
  ],
  "events": [
    {
      "beat": 1,
      "actor": "Aero",
      "action": "Disrupt Balance",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 22,
          "Rhowarr": 24,
          "Rassira": 22
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 22
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [
        "CW06-H1-B01-R01"
      ],
      "outcome": "strong_failure",
      "created_state": null,
      "animation": "angle_disruption_resisted_or_no_new_state"
    },
    {
      "beat": 1,
      "actor": "Rassira",
      "action": "Whip Bind / Conditional Pull",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 22
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [
        "CW06-H1-B01-R02"
      ],
      "outcome": "strong_failure",
      "created_link": null,
      "payoff": null,
      "animation": "whip_bind_missed"
    },
    {
      "beat": 1,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "scripted hold; no guard modifier or active attack",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 2,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled sustain fallback: no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 2,
      "actor": "Rhowarr",
      "action": "Voluntary step to (5,3)",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 24,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 23,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [
        "CW06-H1-B02-R03"
      ],
      "outcome": "moved",
      "balance_test": null,
      "cleared_states": [],
      "animation": "voluntary_step"
    },
    {
      "beat": 2,
      "actor": "Aero",
      "action": "Circular Redirection",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 23,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 23,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [],
      "outcome": "skipped",
      "reason": "reserve expired at end of slot2; voluntary movement is not a qualifying attack/control trigger",
      "animation": null,
      "effort": 0,
      "diceAuthorized": false
    },
    {
      "beat": 3,
      "actor": "Aero",
      "action": "Clinch Entry",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 21,
          "Rhowarr": 23,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [
        "CW06-H1-B03-R04"
      ],
      "outcome": "strong_failure",
      "created_link": null,
      "payoff": null,
      "animation": "clinch_denied"
    },
    {
      "beat": 3,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled sustain fallback: no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 3,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled escape fallback; no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 4,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled sustain fallback: no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 4,
      "actor": "Rhowarr",
      "action": "Controlled Body Strike / Aero Duck and Weave",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {
          "Aero": 2
        }
      },
      "receipts": [
        "CW06-H1-B04-R05"
      ],
      "outcome_from_party": "strong_success",
      "triggered": "Aero Duck and Weave replacing ordinary defense",
      "damage": 0,
      "animation": "duck_weave_evade"
    },
    {
      "beat": 5,
      "actor": "Aero",
      "action": "Disrupt Balance",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 22,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [],
        "pending": {
          "Aero": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H1-B05-R06"
      ],
      "outcome": "strong_success",
      "created_state": {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": true,
        "payoffUsed": false
      },
      "animation": "angle_disruption_off_balance"
    },
    {
      "beat": 5,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled brace fallback; no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 5,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "scripted hold position",
      "animation": "hold_stance",
      "effort": 0
    }
  ],
  "off_balance_movement_checks": [],
  "payoffs": [],
  "completed_beats": [
    1,
    2,
    3,
    4,
    5
  ],
  "next_hand": 2,
  "window_active": true,
  "final": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        5,
        3
      ],
      "Rassira": [
        6,
        4
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "standing",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 17,
      "Rhowarr": 21,
      "Rassira": 19
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gm_ruin": 0,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": true,
        "payoffUsed": false
      }
    ],
    "pending": {}
  },
  "live_gameplay_changed": false,
  "original_lock_unchanged": true,
  "original_tickets_unchanged": true,
  "batch_authorization_unchanged": true
}
```

</details>

### cw06_hand2_lock.json

<details>
<summary>Expand cw06_hand2_lock.json</summary>

```json
{
  "id": "CW06-H2-LCK-001",
  "status": "locked_awaiting_batch_submission",
  "fixture": "CW06-OFFBALANCE-PAYOFF",
  "parent_checkpoint": "cw06_h1_batch_result.json",
  "parent_sha256": "9c7be0b8c449b4df4eb61f3a6d0b167a2150a636557d6205c3d2ba025948df76",
  "scope": "isolated conversational sandbox; no live campaign nor prior archive changes",
  "hand": 2,
  "absolute_beats": [
    6,
    7,
    8,
    9,
    10
  ],
  "coordinate_system": "public bottom-left one-based 7x5 grid, 5ft Chebyshev diagonal",
  "blocked": [
    [
      1,
      5
    ],
    [
      2,
      5
    ],
    [
      6,
      2
    ],
    [
      7,
      2
    ],
    [
      3,
      1
    ],
    [
      7,
      5
    ]
  ],
  "equipment": {
    "Aero": "unarmed, both arms free",
    "Rhowarr": "unarmed sparring, both arms free",
    "Rassira": "single training whip, 10ft reach"
  },
  "starting_state": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        5,
        3
      ],
      "Rassira": [
        6,
        4
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "standing",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 17,
      "Rhowarr": 21,
      "Rassira": 19
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gm_ruin": 0,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": true,
        "payoffUsed": false
      }
    ],
    "pending": {}
  },
  "cards": {
    "Aero": [
      "Move — Breathing Reset",
      "Special — Spend Resolve (reserve 1 for slot3 only)",
      "Angle — Disrupt Balance (Resolve enhancement)",
      "Attack — Foot Sweep",
      "React — Protective Assistance"
    ],
    "Rassira": [
      "Whip Bind with conditional 5ft pull to (5,4) exploiting still-active Off-Balance",
      "Paid Sustain if live, otherwise Hold",
      "Paid Sustain if live, otherwise Hold (do not consume new balance opening)",
      "Step to (5,3) if legal, else (5,4) if legal, otherwise Hold; preserve live whip geometry",
      "Paid Sustain if live, otherwise Hold"
    ],
    "Rhowarr": [
      "Voluntary step to (4,4) if legal; DC12 Balance check while Off-Balance active",
      "Hold Position",
      "Hold Position",
      "Voluntary step to (5,4) if standing and legal and not already there; check active Off-Balance if present; otherwise Hold",
      "Controlled strike against Rassira if standing, adjacent and eligible free striking limb; otherwise Hold"
    ]
  },
  "intent": "Spend Resolve to enhance Disrupt Balance then Foot Sweep; explore Resolve as attached optional resource like Force Points; protect ally if triggered",
  "npc_commitment_method": "scripted controlled test commitments, not blind agents",
  "inherited_rules": {
    "disrupt_balance": {
      "actor": "Aero",
      "target": "Rhowarr",
      "party_mod": 3,
      "npc_mod": 5,
      "party_effort_tier": "light",
      "npc_effort_tier": "light",
      "effort_faces": [
        0,
        0,
        1,
        1
      ],
      "eligibility": "standing adjacent, at least one unrestricted limb, no equipment prerequisite",
      "outcomes": {
        "strong_success": "create off_balance; expires end of beat 2 unless legally cleared",
        "qualified_success": "create unstable; expires end of beat 2 unless cleared",
        "tie": "each loses 1 Endurance, continuation requires separate authorized roll, no fresh action Effort",
        "failure": "no setup or automatic damage"
      },
      "margin_bands": "<=-6 strong failure; -5..-1 qualified failure; 0 tie; +1..+4 qualified success; >=+5 strong success; opposed natural 1/20 override; equal naturals tie"
    },
    "fate": {
      "party_only": true,
      "trigger_faces": [
        1,
        5,
        6,
        10,
        11,
        15,
        16,
        20
      ],
      "symbols": [
        "Ruin",
        "Spark",
        "Strain",
        "Spark",
        "Strain",
        "Resolve"
      ],
      "nudge": "non-natural +1 on 2,4,6; -1 on 1,3,5; natural1 positive Spark or negative Ruin; natural20 positive Resolve or negative Strain; natural overrides, no nudge on naturals",
      "settlement": "minor immediately becomes temporary next eligible check +/-2, major bank; no uncommitted GM spend"
    },
    "payoff": "candidate replaces +2 modifier with one legal 5ft forced pull on successful Rassira Bind (+4 vs +5, moderate/light) exploiting live off_balance; no bonus check modifier from state, no automatic bind or HP damage; state payoff opportunity consumed only when success and legal pull actually executed; preserve physical off_balance through forced move and legal hold geometry; no extra attack or card",
    "movement": "Off-Balance voluntary step requires Rhowarr d20+4 vs DC12; success moves and clears state, failure no movement and paid light effort, state expires end of beat2; Unstable instead raises movement effort to moderate and clears on executed voluntary move; forced movement is not voluntary; no reroll to create ideal test",
    "reaction": "Circular Redirection requires actual compatible incoming attack or control declaration, not ordinary movement; may advance once through slot2, expires if no trigger. Duck and Weave actual strikes only; may advance once through slot4. Contextual adaptation C preserves intention, current legal resources, acquisition and card budget, no tactical adaptation spent. No numerical candidate profile introduced without disclosure before its roll.",
    "ordering": "Aero, Rassira, Rhowarr per beat; revalidate every action; actual paid costs; no extra action budget; no ordinary initiative refresh"
  },
  "candidate_rules": {
    "breathing_reset": "Slot1: conservation d4 [0,0,0,1] cost, then restore2 Endurance capped22 if not directly interrupted or pressured by actual incoming attack. No d20 when automatic. Rho slot1 movement, not attack. No removal of target conditions.",
    "resolve": "Slot2 earmarks 1 existing Resolve for the same hand slot3, no d20 or Effort; no debit until slot3 is legal and executed; +4 objective check modifier, as earlier proposed major candidate (not advantage or automatic success); natural overrides remain, no free attack. Consumed once on first contest, not repeated on a tie continuation; if slot3 invalid preserve bank. Future attached-resource UX candidate only; this hand retains user-committed separate card, no refunded slot.",
    "disrupt_balance": "Standing adjacent one free limb; Aero Acrobatics+3 vs Rho Athletics+5 light/light; strong creates off_balance, qualified unstable; next beat expiry; 1/20 natural overrides; apply predeclared Resolve +4 if eligible. Repeated same severity cannot duplicate state or payoff.",
    "whip_pull": "Beat6 Rassira +4 vs +5 moderate/light, no +2 payoff accuracy; on qualified/strong success establish whip hold, and if original off_balance active unused, displace Rho exactly 5ft from (5,3) to (5,4) toward Rassira (Chebyshev range remains 5ft but diagonal-to-axis displacement, not into occupied ally tile). Must be unoccupied/unblocked and all live links valid; no direct damage, no separate roll; consume payoff only if effect actually executes, do not clear physical off_balance.",
    "movement": "Rho beat6 step (4,4) legal from either (5,3) or (5,4), remains within 10ft of Rassira if grip live. If off_balance, d20+4 vs DC12, light effort; success moves and clears; failure no movement, pays effort, state expires at end beat6. Unstable changes movement Effort to moderate; legal movement clears. Beat9 step same rules; deliberate forced movement / voluntary movement separated.",
    "foot_sweep": "Slot4: standing adjacent target and one unrestricted lower limb, Aero Acrobatics+3 vs Rho Athletics+5, moderate/light. Qualified success without unused live Off-Balance creates Unstable; strong success grounds target (prone) without training HP damage; on qualified or strong success with compatible unused Off-Balance, consume that opportunity and ground target (prone), no numeric state bonus and no free attack. Clear standing-specific balance states on successful posture transition; preserve compatible existing hold. No guaranteed trip on failure.",
    "protective_assistance": "Slot5 candidate close-coverage assist, not full shield-wall interpose. Actual eligible controlled melee attack on Rassira and Aero adjacent to both, standing and available limb, before attack resolves. Consumes one reserve; Aero Acrobatics+3 vs Rho Striking+3 moderate/light replaces ordinary defense, no new move. Qualified/strong success cancels impact, failure hits Rassira with one normal controlled training damage packet d4+3 (nat20 two d4+3); ties same contest continuation bilateral cost. If not eligible, no attempt/no roll, normal Rassira defense if attack legal (Acro+2 vs +3, light/light). No auto free counter.",
    "sustain_and_step": "Sustain automatic light Effort if valid whip link; no extra check. Rassira step light, legal 5ft unoccupied, preserve whip geometry; no free drag. Hold no dice.",
    "tickets": "Five independent reserved player d20 faces attached to local beats1..5 (absolute6..10). Use only first eligible Aero d20 per owning beat, including actual protective response. No transfer or reroll. Fate only applicable triggers, later tie continuations direct independent secure draws. Each actual draw journaled. Batch gated on explicit submit."
  },
  "receipts": []
}
```

</details>

### cw06_h2_player_d20_tickets.jsonl

<details>
<summary>Expand cw06_h2_player_d20_tickets.jsonl</summary>

```jsonl
{"lock_id":"CW06-H2-LCK-001","sha256_locked_checkpoint":"92475ef2d46b6555415687992f8dec2c15f58393bed60dccec2efe82dcda25a2","purpose":"five player-visible reserved d20 tickets; no adjudication","generator":"Python secrets.randbelow(20)+1","status":"generation_started","scope":"isolated sandbox"}
{"ticket_id":"CW06-H2-PD20-B01","beat":1,"absolute_beat":6,"face":18,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H2-PD20-B02","beat":2,"absolute_beat":7,"face":18,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H2-PD20-B03","beat":3,"absolute_beat":8,"face":3,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H2-PD20-B04","beat":4,"absolute_beat":9,"face":14,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H2-PD20-B05","beat":5,"absolute_beat":10,"face":14,"status":"reserved","ownership":"Aero","transferable":false}
{"status":"complete","sha256":"c7aa4df7d20ec8144de2ec8e3e4cb7b0458812e1759d895981febc57cf570e6f","count":5,"adjudicated":false}
```

</details>

### cw06_h2_batch_receipts.jsonl

<details>
<summary>Expand cw06_h2_batch_receipts.jsonl</summary>

```jsonl
{"kind":"authorized_batch","lock_id":"CW06-H2-LCK-001","ticket_commitment":"c7aa4df7d20ec8144de2ec8e3e4cb7b0458812e1759d895981febc57cf570e6f","absolute_beats":[6,7,8,9,10],"method":"Python secrets.randbelow(sides)+1; only applicable draw; ticket reuse prohibited","parent_sha256":"9c7be0b8c449b4df4eb61f3a6d0b167a2150a636557d6205c3d2ba025948df76","locked_candidate_rules":{"breathing_reset":"Slot1: conservation d4 [0,0,0,1] cost, then restore2 Endurance capped22 if not directly interrupted or pressured by actual incoming attack. No d20 when automatic. Rho slot1 movement, not attack. No removal of target conditions.","resolve":"Slot2 earmarks 1 existing Resolve for the same hand slot3, no d20 or Effort; no debit until slot3 is legal and executed; +4 objective check modifier, as earlier proposed major candidate (not advantage or automatic success); natural overrides remain, no free attack. Consumed once on first contest, not repeated on a tie continuation; if slot3 invalid preserve bank. Future attached-resource UX candidate only; this hand retains user-committed separate card, no refunded slot.","disrupt_balance":"Standing adjacent one free limb; Aero Acrobatics+3 vs Rho Athletics+5 light/light; strong creates off_balance, qualified unstable; next beat expiry; 1/20 natural overrides; apply predeclared Resolve +4 if eligible. Repeated same severity cannot duplicate state or payoff.","whip_pull":"Beat6 Rassira +4 vs +5 moderate/light, no +2 payoff accuracy; on qualified/strong success establish whip hold, and if original off_balance active unused, displace Rho exactly 5ft from (5,3) to (5,4) toward Rassira (Chebyshev range remains 5ft but diagonal-to-axis displacement, not into occupied ally tile). Must be unoccupied/unblocked and all live links valid; no direct damage, no separate roll; consume payoff only if effect actually executes, do not clear physical off_balance.","movement":"Rho beat6 step (4,4) legal from either (5,3) or (5,4), remains within 10ft of Rassira if grip live. If off_balance, d20+4 vs DC12, light effort; success moves and clears; failure no movement, pays effort, state expires at end beat6. Unstable changes movement Effort to moderate; legal movement clears. Beat9 step same rules; deliberate forced movement / voluntary movement separated.","foot_sweep":"Slot4: standing adjacent target and one unrestricted lower limb, Aero Acrobatics+3 vs Rho Athletics+5, moderate/light. Qualified success without unused live Off-Balance creates Unstable; strong success grounds target (prone) without training HP damage; on qualified or strong success with compatible unused Off-Balance, consume that opportunity and ground target (prone), no numeric state bonus and no free attack. Clear standing-specific balance states on successful posture transition; preserve compatible existing hold. No guaranteed trip on failure.","protective_assistance":"Slot5 candidate close-coverage assist, not full shield-wall interpose. Actual eligible controlled melee attack on Rassira and Aero adjacent to both, standing and available limb, before attack resolves. Consumes one reserve; Aero Acrobatics+3 vs Rho Striking+3 moderate/light replaces ordinary defense, no new move. Qualified/strong success cancels impact, failure hits Rassira with one normal controlled training damage packet d4+3 (nat20 two d4+3); ties same contest continuation bilateral cost. If not eligible, no attempt/no roll, normal Rassira defense if attack legal (Acro+2 vs +3, light/light). No auto free counter.","sustain_and_step":"Sustain automatic light Effort if valid whip link; no extra check. Rassira step light, legal 5ft unoccupied, preserve whip geometry; no free drag. Hold no dice.","tickets":"Five independent reserved player d20 faces attached to local beats1..5 (absolute6..10). Use only first eligible Aero d20 per owning beat, including actual protective response. No transfer or reroll. Fate only applicable triggers, later tie continuations direct independent secure draws. Each actual draw journaled. Batch gated on explicit submit."}}
{"kind":"receipt_started","id":"CW06-H2-B06-R01","beat":6,"action":"Aero Breathing Reset"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R01","sides":4,"face":1,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H2-B06-R01","beat":6,"action":"Aero Breathing Reset","draws":[{"sides":4,"face":1,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}],"actor":"Aero","tier":"conservation","effort":1,"cost":0}}
{"kind":"event","event":{"beat":6,"actor":"Aero","action":"Breathing Reset","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"receipts":["CW06-H2-B06-R01"],"outcome":"recovered","restored":2,"cost":0,"animation":"breathing_reset"}}
{"kind":"receipt_started","id":"CW06-H2-B06-R02","beat":6,"action":"Rassira Whip Bind"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R02","sides":20,"face":1,"actor":"Rassira","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R02","sides":20,"face":6,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R02","sides":6,"face":1,"actor":"Rassira","label":"Fate","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R02","sides":4,"face":1,"actor":"Rassira","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R02","sides":4,"face":2,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H2-B06-R02","beat":6,"action":"Rassira Whip Bind","draws":[{"sides":20,"face":1,"actor":"Rassira","label":"d20","source":"secrets.randbelow"},{"sides":20,"face":6,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":6,"face":1,"actor":"Rassira","label":"Fate","source":"secrets.randbelow"},{"sides":4,"face":1,"actor":"Rassira","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":2,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Rassira","party_d20":[1],"npc_d20":[6],"p":1,"n":6,"party_mod":4,"npc_mod":5,"minor":0,"resolve_bonus":0,"fate":1,"nudge":0,"symbol":"Ruin","party_total":5,"npc_total":11,"margin":-6,"band":"strong_failure","party_effort":1,"npc_effort":2,"party_effort_cost":0,"npc_effort_cost":0,"party_tier":"moderate","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":6,"actor":"Rassira","action":"Whip Bind / Conditional Pull","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":0,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"receipts":["CW06-H2-B06-R02"],"outcome":"strong_failure","created_link":null,"payoff":null,"animation":"whip_bind_missed"}}
{"kind":"receipt_started","id":"CW06-H2-B06-R03","beat":6,"action":"Rhowarr voluntary step to (4, 4)"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R03","sides":20,"face":16,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B06-R03","sides":4,"face":2,"actor":"Rhowarr","label":"movement Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H2-B06-R03","beat":6,"action":"Rhowarr voluntary step to (4, 4)","draws":[{"sides":20,"face":16,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":4,"face":2,"actor":"Rhowarr","label":"movement Effort","source":"secrets.randbelow"}],"actor":"Rhowarr","base_destination":[4,4],"from_pos":[5,3],"to_pos":[4,4],"tier":"light","effort":2,"cost":0,"balance":{"state_id":"CW06-state-01","raw":16,"dice":[16],"modifier":4,"total":20,"dc":12,"passed":true,"payoff_already_used":false,"receipt":"CW06-H2-B06-R03","beat":6},"passed":true}}
{"kind":"event","event":{"beat":6,"actor":"Rhowarr","action":"Voluntary step to (4,4)","before":{"positions":{"Aero":[4,3],"Rhowarr":[5,3],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":true,"payoffUsed":false}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H2-B06-R03"],"outcome":"moved","balance_test":{"state_id":"CW06-state-01","raw":16,"dice":[16],"modifier":4,"total":20,"dc":12,"passed":true,"payoff_already_used":false,"receipt":"CW06-H2-B06-R03","beat":6},"cleared_states":["CW06-state-01"],"animation":"voluntary_step"}}
{"kind":"ticket_unused","ticket":{"ticket_id":"CW06-H2-PD20-B01","beat":1,"absolute_beat":6,"face":18,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"beat_complete","beat":6,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"ticket":{"ticket_id":"CW06-H2-PD20-B01","beat":1,"absolute_beat":6,"face":18,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"event","event":{"beat":7,"actor":"Aero","action":"Reserve Resolve for Disrupt Balance","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"Resolve reserved for beat8","resolve":{"beat":7,"action":"earmark","bank":1,"reserved":true,"debit":0},"animation":null}}
{"kind":"event","event":{"beat":7,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled sustain fallback: no live whip link","animation":"hold_stance","effort":0}}
{"kind":"event","event":{"beat":7,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"scripted hold position","animation":"hold_stance","effort":0}}
{"kind":"ticket_unused","ticket":{"ticket_id":"CW06-H2-PD20-B02","beat":2,"absolute_beat":7,"face":18,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"beat_complete","beat":7,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"ticket":{"ticket_id":"CW06-H2-PD20-B02","beat":2,"absolute_beat":7,"face":18,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"resolve_expenditure","beat":8,"action":"spend","amount":1,"bank_before":1,"bank_after":0,"modifier":4}
{"kind":"receipt_started","id":"CW06-H2-B08-R04","beat":8,"action":"Aero Resolve-enhanced Disrupt Balance"}
{"kind":"ticket_consumed","receipt":"CW06-H2-B08-R04","sides":20,"face":3,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H2-PD20-B03"}
{"kind":"raw_face","receipt":"CW06-H2-B08-R04","sides":20,"face":20,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B08-R04","sides":4,"face":2,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B08-R04","sides":4,"face":2,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H2-B08-R04","beat":8,"action":"Aero Resolve-enhanced Disrupt Balance","draws":[{"sides":20,"face":3,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H2-PD20-B03"},{"sides":20,"face":20,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":4,"face":2,"actor":"Aero","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":2,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Aero","party_d20":[3],"npc_d20":[20],"p":3,"n":20,"party_mod":3,"npc_mod":5,"minor":0,"resolve_bonus":4,"fate":null,"nudge":0,"symbol":null,"party_total":10,"npc_total":25,"margin":-15,"band":"strong_failure","party_effort":2,"npc_effort":2,"party_effort_cost":0,"npc_effort_cost":0,"party_tier":"light","npc_tier":"light","bilateral_tie_cost":0,"counterfactual_margin_without_resolve":-19,"counterfactual_band_without_resolve":"strong_failure"}}
{"kind":"event","event":{"beat":8,"actor":"Aero","action":"Enhanced Disrupt Balance","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H2-B08-R04"],"outcome":"strong_failure","resolve":{"beat":8,"action":"spend","amount":1,"bank_before":1,"bank_after":0,"modifier":4},"created_state":null,"animation":"angle_disruption_resisted_or_no_new_state"}}
{"kind":"event","event":{"beat":8,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled sustain fallback: no live whip link","animation":"hold_stance","effort":0}}
{"kind":"event","event":{"beat":8,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"scripted hold position","animation":"hold_stance","effort":0}}
{"kind":"beat_complete","beat":8,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"ticket":{"ticket_id":"CW06-H2-PD20-B03","beat":3,"absolute_beat":8,"face":3,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H2-B08-R04"}}
{"kind":"receipt_started","id":"CW06-H2-B09-R05","beat":9,"action":"Aero Foot Sweep"}
{"kind":"ticket_consumed","receipt":"CW06-H2-B09-R05","sides":20,"face":14,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H2-PD20-B04"}
{"kind":"raw_face","receipt":"CW06-H2-B09-R05","sides":20,"face":6,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B09-R05","sides":4,"face":1,"actor":"Aero","label":"Effort","source":"secrets.randbelow"}
{"kind":"raw_face","receipt":"CW06-H2-B09-R05","sides":4,"face":1,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H2-B09-R05","beat":9,"action":"Aero Foot Sweep","draws":[{"sides":20,"face":14,"actor":"Aero","label":"committed d20","source":"reserved_ticket","ticket_id":"CW06-H2-PD20-B04"},{"sides":20,"face":6,"actor":"Rhowarr","label":"d20","source":"secrets.randbelow"},{"sides":4,"face":1,"actor":"Aero","label":"Effort","source":"secrets.randbelow"},{"sides":4,"face":1,"actor":"Rhowarr","label":"Effort","source":"secrets.randbelow"}],"party":"Aero","party_d20":[14],"npc_d20":[6],"p":14,"n":6,"party_mod":3,"npc_mod":5,"minor":0,"resolve_bonus":0,"fate":null,"nudge":0,"symbol":null,"party_total":17,"npc_total":11,"margin":6,"band":"strong_success","party_effort":1,"npc_effort":1,"party_effort_cost":0,"npc_effort_cost":0,"party_tier":"moderate","npc_tier":"light","bilateral_tie_cost":0}}
{"kind":"event","event":{"beat":9,"actor":"Aero","action":"Foot Sweep","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H2-B09-R05"],"outcome":"strong_success","payoff":null,"created_state":null,"cleared_states":[],"became_prone":true,"animation":"foot_sweep_prone"}}
{"kind":"receipt_started","id":"CW06-H2-B09-R06","beat":9,"action":"Rassira supporting step"}
{"kind":"raw_face","receipt":"CW06-H2-B09-R06","sides":4,"face":2,"actor":"Rassira","label":"Effort","source":"secrets.randbelow"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H2-B09-R06","beat":9,"action":"Rassira supporting step","draws":[{"sides":4,"face":2,"actor":"Rassira","label":"Effort","source":"secrets.randbelow"}],"actor":"Rassira","tier":"light","effort":2,"cost":0}}
{"kind":"event","event":{"beat":9,"actor":"Rassira","action":"Supporting Step","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[6,4]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H2-B09-R06"],"outcome":"moved","from":[6,4],"to":[5,3],"animation":"support_step","effort_receipt":"CW06-H2-B09-R06"}}
{"kind":"event","event":{"beat":9,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"grounded, already there, or committed step ineligible","animation":"hold_stance","effort":0}}
{"kind":"beat_complete","beat":9,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"ticket":{"ticket_id":"CW06-H2-PD20-B04","beat":4,"absolute_beat":9,"face":14,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H2-B09-R05"}}
{"kind":"event","event":{"beat":10,"actor":"Rassira","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"controlled sustain fallback: no live whip link","animation":"hold_stance","effort":0}}
{"kind":"event","event":{"beat":10,"actor":"Aero","action":"Protective Assistance","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"skipped","reason":"no eligible strike trigger before reserve expiry","animation":null,"effort":0,"diceAuthorized":false}}
{"kind":"event","event":{"beat":10,"actor":"Rhowarr","action":"Hold Position","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"outcome":"held position","reason":"no legal committed strike","animation":"hold_stance","effort":0}}
{"kind":"ticket_unused","ticket":{"ticket_id":"CW06-H2-PD20-B05","beat":5,"absolute_beat":10,"face":14,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"beat_complete","beat":10,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"ticket":{"ticket_id":"CW06-H2-PD20-B05","beat":5,"absolute_beat":10,"face":14,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}}
{"kind":"batch_complete","final":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":6,"tickets":[{"ticket_id":"CW06-H2-PD20-B01","beat":1,"absolute_beat":6,"face":18,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"},{"ticket_id":"CW06-H2-PD20-B02","beat":2,"absolute_beat":7,"face":18,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"},{"ticket_id":"CW06-H2-PD20-B03","beat":3,"absolute_beat":8,"face":3,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H2-B08-R04"},{"ticket_id":"CW06-H2-PD20-B04","beat":4,"absolute_beat":9,"face":14,"status":"used","ownership":"Aero","transferable":false,"receipt":"CW06-H2-B09-R05"},{"ticket_id":"CW06-H2-PD20-B05","beat":5,"absolute_beat":10,"face":14,"status":"unused","ownership":"Aero","transferable":false,"receipt":null,"reason":"no eligible Aero d20 check before beat ended"}]}
```

</details>

### cw06_h2_batch_result.json

<details>
<summary>Expand cw06_h2_batch_result.json</summary>

```json
{
  "lock_id": "CW06-H2-LCK-001",
  "ticket_commitment": "c7aa4df7d20ec8144de2ec8e3e4cb7b0458812e1759d895981febc57cf570e6f",
  "batch_status": "complete",
  "hand": 2,
  "parent_sha256": "9c7be0b8c449b4df4eb61f3a6d0b167a2150a636557d6205c3d2ba025948df76",
  "method": "Aero precommitted tickets; all additional eligible dice Python secrets.randbelow(sides)+1; journal append+fsync; no rerolls on duplicate",
  "candidate_rules": {
    "breathing_reset": "Slot1: conservation d4 [0,0,0,1] cost, then restore2 Endurance capped22 if not directly interrupted or pressured by actual incoming attack. No d20 when automatic. Rho slot1 movement, not attack. No removal of target conditions.",
    "resolve": "Slot2 earmarks 1 existing Resolve for the same hand slot3, no d20 or Effort; no debit until slot3 is legal and executed; +4 objective check modifier, as earlier proposed major candidate (not advantage or automatic success); natural overrides remain, no free attack. Consumed once on first contest, not repeated on a tie continuation; if slot3 invalid preserve bank. Future attached-resource UX candidate only; this hand retains user-committed separate card, no refunded slot.",
    "disrupt_balance": "Standing adjacent one free limb; Aero Acrobatics+3 vs Rho Athletics+5 light/light; strong creates off_balance, qualified unstable; next beat expiry; 1/20 natural overrides; apply predeclared Resolve +4 if eligible. Repeated same severity cannot duplicate state or payoff.",
    "whip_pull": "Beat6 Rassira +4 vs +5 moderate/light, no +2 payoff accuracy; on qualified/strong success establish whip hold, and if original off_balance active unused, displace Rho exactly 5ft from (5,3) to (5,4) toward Rassira (Chebyshev range remains 5ft but diagonal-to-axis displacement, not into occupied ally tile). Must be unoccupied/unblocked and all live links valid; no direct damage, no separate roll; consume payoff only if effect actually executes, do not clear physical off_balance.",
    "movement": "Rho beat6 step (4,4) legal from either (5,3) or (5,4), remains within 10ft of Rassira if grip live. If off_balance, d20+4 vs DC12, light effort; success moves and clears; failure no movement, pays effort, state expires at end beat6. Unstable changes movement Effort to moderate; legal movement clears. Beat9 step same rules; deliberate forced movement / voluntary movement separated.",
    "foot_sweep": "Slot4: standing adjacent target and one unrestricted lower limb, Aero Acrobatics+3 vs Rho Athletics+5, moderate/light. Qualified success without unused live Off-Balance creates Unstable; strong success grounds target (prone) without training HP damage; on qualified or strong success with compatible unused Off-Balance, consume that opportunity and ground target (prone), no numeric state bonus and no free attack. Clear standing-specific balance states on successful posture transition; preserve compatible existing hold. No guaranteed trip on failure.",
    "protective_assistance": "Slot5 candidate close-coverage assist, not full shield-wall interpose. Actual eligible controlled melee attack on Rassira and Aero adjacent to both, standing and available limb, before attack resolves. Consumes one reserve; Aero Acrobatics+3 vs Rho Striking+3 moderate/light replaces ordinary defense, no new move. Qualified/strong success cancels impact, failure hits Rassira with one normal controlled training damage packet d4+3 (nat20 two d4+3); ties same contest continuation bilateral cost. If not eligible, no attempt/no roll, normal Rassira defense if attack legal (Acro+2 vs +3, light/light). No auto free counter.",
    "sustain_and_step": "Sustain automatic light Effort if valid whip link; no extra check. Rassira step light, legal 5ft unoccupied, preserve whip geometry; no free drag. Hold no dice.",
    "tickets": "Five independent reserved player d20 faces attached to local beats1..5 (absolute6..10). Use only first eligible Aero d20 per owning beat, including actual protective response. No transfer or reroll. Fate only applicable triggers, later tie continuations direct independent secure draws. Each actual draw journaled. Batch gated on explicit submit."
  },
  "starting_state": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        5,
        3
      ],
      "Rassira": [
        6,
        4
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "standing",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 17,
      "Rhowarr": 21,
      "Rassira": 19
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gm_ruin": 0,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": true,
        "payoffUsed": false
      }
    ],
    "pending": {}
  },
  "tickets": [
    {
      "ticket_id": "CW06-H2-PD20-B01",
      "beat": 1,
      "absolute_beat": 6,
      "face": 18,
      "status": "unused",
      "ownership": "Aero",
      "transferable": false,
      "receipt": null,
      "reason": "no eligible Aero d20 check before beat ended"
    },
    {
      "ticket_id": "CW06-H2-PD20-B02",
      "beat": 2,
      "absolute_beat": 7,
      "face": 18,
      "status": "unused",
      "ownership": "Aero",
      "transferable": false,
      "receipt": null,
      "reason": "no eligible Aero d20 check before beat ended"
    },
    {
      "ticket_id": "CW06-H2-PD20-B03",
      "beat": 3,
      "absolute_beat": 8,
      "face": 3,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H2-B08-R04"
    },
    {
      "ticket_id": "CW06-H2-PD20-B04",
      "beat": 4,
      "absolute_beat": 9,
      "face": 14,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H2-B09-R05"
    },
    {
      "ticket_id": "CW06-H2-PD20-B05",
      "beat": 5,
      "absolute_beat": 10,
      "face": 14,
      "status": "unused",
      "ownership": "Aero",
      "transferable": false,
      "receipt": null,
      "reason": "no eligible Aero d20 check before beat ended"
    }
  ],
  "receipts": [
    {
      "id": "CW06-H2-B06-R01",
      "beat": 6,
      "action": "Aero Breathing Reset",
      "draws": [
        {
          "sides": 4,
          "face": 1,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "actor": "Aero",
      "tier": "conservation",
      "effort": 1,
      "cost": 0
    },
    {
      "id": "CW06-H2-B06-R02",
      "beat": 6,
      "action": "Rassira Whip Bind",
      "draws": [
        {
          "sides": 20,
          "face": 1,
          "actor": "Rassira",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 20,
          "face": 6,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 6,
          "face": 1,
          "actor": "Rassira",
          "label": "Fate",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 1,
          "actor": "Rassira",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 2,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Rassira",
      "party_d20": [
        1
      ],
      "npc_d20": [
        6
      ],
      "p": 1,
      "n": 6,
      "party_mod": 4,
      "npc_mod": 5,
      "minor": 0,
      "resolve_bonus": 0,
      "fate": 1,
      "nudge": 0,
      "symbol": "Ruin",
      "party_total": 5,
      "npc_total": 11,
      "margin": -6,
      "band": "strong_failure",
      "party_effort": 1,
      "npc_effort": 2,
      "party_effort_cost": 0,
      "npc_effort_cost": 0,
      "party_tier": "moderate",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    },
    {
      "id": "CW06-H2-B06-R03",
      "beat": 6,
      "action": "Rhowarr voluntary step to (4, 4)",
      "draws": [
        {
          "sides": 20,
          "face": 16,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 2,
          "actor": "Rhowarr",
          "label": "movement Effort",
          "source": "secrets.randbelow"
        }
      ],
      "actor": "Rhowarr",
      "base_destination": [
        4,
        4
      ],
      "from_pos": [
        5,
        3
      ],
      "to_pos": [
        4,
        4
      ],
      "tier": "light",
      "effort": 2,
      "cost": 0,
      "balance": {
        "state_id": "CW06-state-01",
        "raw": 16,
        "dice": [
          16
        ],
        "modifier": 4,
        "total": 20,
        "dc": 12,
        "passed": true,
        "payoff_already_used": false,
        "receipt": "CW06-H2-B06-R03",
        "beat": 6
      },
      "passed": true
    },
    {
      "id": "CW06-H2-B08-R04",
      "beat": 8,
      "action": "Aero Resolve-enhanced Disrupt Balance",
      "draws": [
        {
          "sides": 20,
          "face": 3,
          "actor": "Aero",
          "label": "committed d20",
          "source": "reserved_ticket",
          "ticket_id": "CW06-H2-PD20-B03"
        },
        {
          "sides": 20,
          "face": 20,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 2,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 2,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Aero",
      "party_d20": [
        3
      ],
      "npc_d20": [
        20
      ],
      "p": 3,
      "n": 20,
      "party_mod": 3,
      "npc_mod": 5,
      "minor": 0,
      "resolve_bonus": 4,
      "fate": null,
      "nudge": 0,
      "symbol": null,
      "party_total": 10,
      "npc_total": 25,
      "margin": -15,
      "band": "strong_failure",
      "party_effort": 2,
      "npc_effort": 2,
      "party_effort_cost": 0,
      "npc_effort_cost": 0,
      "party_tier": "light",
      "npc_tier": "light",
      "bilateral_tie_cost": 0,
      "counterfactual_margin_without_resolve": -19,
      "counterfactual_band_without_resolve": "strong_failure"
    },
    {
      "id": "CW06-H2-B09-R05",
      "beat": 9,
      "action": "Aero Foot Sweep",
      "draws": [
        {
          "sides": 20,
          "face": 14,
          "actor": "Aero",
          "label": "committed d20",
          "source": "reserved_ticket",
          "ticket_id": "CW06-H2-PD20-B04"
        },
        {
          "sides": 20,
          "face": 6,
          "actor": "Rhowarr",
          "label": "d20",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 1,
          "actor": "Aero",
          "label": "Effort",
          "source": "secrets.randbelow"
        },
        {
          "sides": 4,
          "face": 1,
          "actor": "Rhowarr",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "party": "Aero",
      "party_d20": [
        14
      ],
      "npc_d20": [
        6
      ],
      "p": 14,
      "n": 6,
      "party_mod": 3,
      "npc_mod": 5,
      "minor": 0,
      "resolve_bonus": 0,
      "fate": null,
      "nudge": 0,
      "symbol": null,
      "party_total": 17,
      "npc_total": 11,
      "margin": 6,
      "band": "strong_success",
      "party_effort": 1,
      "npc_effort": 1,
      "party_effort_cost": 0,
      "npc_effort_cost": 0,
      "party_tier": "moderate",
      "npc_tier": "light",
      "bilateral_tie_cost": 0
    },
    {
      "id": "CW06-H2-B09-R06",
      "beat": 9,
      "action": "Rassira supporting step",
      "draws": [
        {
          "sides": 4,
          "face": 2,
          "actor": "Rassira",
          "label": "Effort",
          "source": "secrets.randbelow"
        }
      ],
      "actor": "Rassira",
      "tier": "light",
      "effort": 2,
      "cost": 0
    }
  ],
  "events": [
    {
      "beat": 6,
      "actor": "Aero",
      "action": "Breathing Reset",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H2-B06-R01"
      ],
      "outcome": "recovered",
      "restored": 2,
      "cost": 0,
      "animation": "breathing_reset"
    },
    {
      "beat": 6,
      "actor": "Rassira",
      "action": "Whip Bind / Conditional Pull",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 0,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H2-B06-R02"
      ],
      "outcome": "strong_failure",
      "created_link": null,
      "payoff": null,
      "animation": "whip_bind_missed"
    },
    {
      "beat": 6,
      "actor": "Rhowarr",
      "action": "Voluntary step to (4,4)",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            5,
            3
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": true,
            "payoffUsed": false
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H2-B06-R03"
      ],
      "outcome": "moved",
      "balance_test": {
        "state_id": "CW06-state-01",
        "raw": 16,
        "dice": [
          16
        ],
        "modifier": 4,
        "total": 20,
        "dc": 12,
        "passed": true,
        "payoff_already_used": false,
        "receipt": "CW06-H2-B06-R03",
        "beat": 6
      },
      "cleared_states": [
        "CW06-state-01"
      ],
      "animation": "voluntary_step"
    },
    {
      "beat": 7,
      "actor": "Aero",
      "action": "Reserve Resolve for Disrupt Balance",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "Resolve reserved for beat8",
      "resolve": {
        "beat": 7,
        "action": "earmark",
        "bank": 1,
        "reserved": true,
        "debit": 0
      },
      "animation": null
    },
    {
      "beat": 7,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled sustain fallback: no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 7,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "scripted hold position",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 8,
      "actor": "Aero",
      "action": "Enhanced Disrupt Balance",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H2-B08-R04"
      ],
      "outcome": "strong_failure",
      "resolve": {
        "beat": 8,
        "action": "spend",
        "amount": 1,
        "bank_before": 1,
        "bank_after": 0,
        "modifier": 4
      },
      "created_state": null,
      "animation": "angle_disruption_resisted_or_no_new_state"
    },
    {
      "beat": 8,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled sustain fallback: no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 8,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "scripted hold position",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 9,
      "actor": "Aero",
      "action": "Foot Sweep",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H2-B09-R05"
      ],
      "outcome": "strong_success",
      "payoff": null,
      "created_state": null,
      "cleared_states": [],
      "became_prone": true,
      "animation": "foot_sweep_prone"
    },
    {
      "beat": 9,
      "actor": "Rassira",
      "action": "Supporting Step",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            6,
            4
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H2-B09-R06"
      ],
      "outcome": "moved",
      "from": [
        6,
        4
      ],
      "to": [
        5,
        3
      ],
      "animation": "support_step",
      "effort_receipt": "CW06-H2-B09-R06"
    },
    {
      "beat": 9,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "grounded, already there, or committed step ineligible",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 10,
      "actor": "Rassira",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "controlled sustain fallback: no live whip link",
      "animation": "hold_stance",
      "effort": 0
    },
    {
      "beat": 10,
      "actor": "Aero",
      "action": "Protective Assistance",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "skipped",
      "reason": "no eligible strike trigger before reserve expiry",
      "animation": null,
      "effort": 0,
      "diceAuthorized": false
    },
    {
      "beat": 10,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "outcome": "held position",
      "reason": "no legal committed strike",
      "animation": "hold_stance",
      "effort": 0
    }
  ],
  "off_balance_movement_checks": [
    {
      "state_id": "CW06-state-01",
      "raw": 16,
      "dice": [
        16
      ],
      "modifier": 4,
      "total": 20,
      "dc": 12,
      "passed": true,
      "payoff_already_used": false,
      "receipt": "CW06-H2-B06-R03",
      "beat": 6
    }
  ],
  "payoffs": [],
  "resolve_events": [
    {
      "beat": 7,
      "action": "earmark",
      "bank": 1,
      "reserved": true,
      "debit": 0
    },
    {
      "beat": 8,
      "action": "spend",
      "amount": 1,
      "bank_before": 1,
      "bank_after": 0,
      "modifier": 4
    }
  ],
  "completed_beats": [
    6,
    7,
    8,
    9,
    10
  ],
  "next_hand": 3,
  "window_active": true,
  "final": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        4,
        4
      ],
      "Rassira": [
        5,
        3
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "prone",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 19,
      "Rhowarr": 21,
      "Rassira": 19
    },
    "resolve": {
      "Aero": 0,
      "Rassira": 0
    },
    "gm_ruin": 1,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": false,
        "payoffUsed": false,
        "removed": "cleared by successful voluntary movement"
      }
    ],
    "pending": {}
  },
  "live_gameplay_changed": false,
  "original_lock_unchanged": true,
  "original_tickets_unchanged": true,
  "parent_checkpoint_unchanged": true
}
```

</details>

### cw06_hand3_lock.json

<details>
<summary>Expand cw06_hand3_lock.json</summary>

```json
{
  "id": "CW06-H3-LCK-001",
  "status": "locked_awaiting_player_d20_submission",
  "fixture": "CW06-OFFBALANCE-PAYOFF",
  "parent_checkpoint": "cw06_h2_batch_result.json",
  "parent_sha256": "1b0733e238e76032731af6a1b2b049081f78c1b66debd1b03e3ec5fa3c50f07f",
  "scope": "isolated conversational sandbox; no live campaign nor prior archive changes",
  "hand": 3,
  "absolute_beats": [
    11,
    12,
    13,
    14,
    15
  ],
  "coordinate_system": "public bottom-left one-based 7x5 grid, 5ft Chebyshev diagonal",
  "blocked": [
    [
      1,
      5
    ],
    [
      2,
      5
    ],
    [
      6,
      2
    ],
    [
      7,
      2
    ],
    [
      3,
      1
    ],
    [
      7,
      5
    ]
  ],
  "equipment": {
    "Aero": "unarmed, both arms free",
    "Rhowarr": "unarmed sparring, both arms free",
    "Rassira": "single training whip, 10ft reach"
  },
  "starting_state": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        4,
        4
      ],
      "Rassira": [
        5,
        3
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "prone",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 19,
      "Rhowarr": 21,
      "Rassira": 19
    },
    "resolve": {
      "Aero": 0,
      "Rassira": 0
    },
    "gm_ruin": 1,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": false,
        "payoffUsed": false,
        "removed": "cleared by successful voluntary movement"
      }
    ],
    "pending": {}
  },
  "cards": {
    "Aero": [
      "Attack — Axe Kick (candidate)",
      "React — Interrupt Recovery (candidate)",
      "Attack — Controlled Downward Strike (candidate)",
      "React — Interrupt Recovery (candidate)",
      "Attack — Grounded Control Entry (candidate)"
    ],
    "Rassira": [
      "Whip Bind on Rhowarr left arm if legal (otherwise hold)",
      "Sustain existing whip link, otherwise hold",
      "Sustain existing whip link, otherwise retry Whip Bind on Rhowarr left arm if legal",
      "Sustain existing whip link, otherwise hold",
      "Sustain existing whip link, otherwise hold"
    ],
    "Rhowarr": [
      "Grounded defensive hold (no bonus, ordinary resistance only)",
      "Recover footing if prone, escape dominant torso pin instead if one exists, otherwise hold",
      "Hold current posture (no bonus, ordinary resistance only)",
      "Recover footing if prone, escape dominant torso pin instead if one exists, otherwise hold",
      "Recover footing if prone, escape dominant torso pin instead if one exists, otherwise hold"
    ]
  },
  "intent": "None specified; committed attack/control/interrupt intent preserved under contextual adaptation C; no extra attack, movement or resource expenditure inferred.",
  "npc_commitment_method": "Controlled fixture commitments, explicitly not independent autonomous agent hands. Locked before all new player tickets. No later choice based on rolled faces.",
  "inherited_rules": {
    "disrupt_balance": "Not selected in Hand 3; standing balance states from Hand 2 cleared. Prior natural/margin bands: <=-6 strong failure; -5..-1 qualified failure; 0 tie; +1..+4 qualified success; >=+5 strong success. Opposed natural 1/20 override; equal natural extremes tie.",
    "fate": {
      "party_only": true,
      "trigger_faces": [
        1,
        5,
        6,
        10,
        11,
        15,
        16,
        20
      ],
      "symbols": [
        "Ruin",
        "Spark",
        "Strain",
        "Spark",
        "Strain",
        "Resolve"
      ],
      "nudge": "non-natural +1 on 2,4,6; -1 on 1,3,5; natural1 positive Spark or negative Ruin; natural20 positive Resolve or negative Strain; natural overrides, no nudge on naturals",
      "settlement": "minor immediately becomes temporary next eligible check +/-2, major bank; no uncommitted GM spend"
    },
    "payoff": "Prior Off-Balance whip pull requires an actual live unused Off-Balance state and legal displacement. None exists in Hand 3; no +2 or free pull. New prone-to-pin payoff defined separately.",
    "movement": "No voluntary grid movement committed in Hand 3; prone recovery is posture transition and uses Hand 3 recovery rule. Preserve legal link geometry."
  },
  "candidate_rules": {
    "scope": "All new profiles are Authority Level 7 candidate-only test conventions, not Registry or canon promotion. Use prior training modifiers and action budget. 5 cards/participant; each on the owning beat; no resource/initiative refresh within the hand. No free actions from payoff.",
    "order": "Aero, Rassira, Rhowarr each absolute beat; an Aero reaction waits for actual Rhowarr declaration in the same beat and resolves inside that action, replacing its normal check. Revalidate before each action, including living/training-capable status, posture, range, equipment, regional occupancy, links, action resource. Hold no dice; no extra roll for narration. If training HP reaches 0, stop action by/against that participant and record unused cards/tickets; end engagement early if no valid opponent remains.",
    "effort": "d4 conservation [0,0,0,1], light [0,0,1,1], moderate [0,1,2,3], heavy [1,2,3,4]; cost on eligible attempt even on failure; no costs for invalid/unused actions. Endurance floor 0; if cost exceeds pool, exhaust to 0 and do not invent extra effects; no further paid physical action at 0 pending new adjudication. No resource restoration in this hand.",
    "resolution": "Opposed party d20+listed mod+applicable minor Fate and nudge versus Rhowarr d20+listed mod. Margin bands and natural overrides inherited unchanged, including equal natural extremes tie. Tie: both pay 1 Endurance, continue the same still-eligible contest with independent d20s/applicable Fate; do not spend a new card or repeat base Effort, no player ticket reuse. If exhaustion/invalid state prevents continuation stop without successful effect. Party Fate as inherited.",
    "axe_kick": {
      "eligibility": "Aero standing adjacent to prone Rhowarr, one unrestricted lower limb, no obstruction",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; moderate/light Effort",
      "outcomes": "Qualified/strong success applies one controlled training impact d6+3 HP; natural20 doubles base dice (2d6+3) only; no additional automatic restraint, movement or posture effect. Failure causes no HP loss. No bonus for prone.",
      "adaptation": "If target standing when checked, same-intent single controlled strike profile (see downward strike); no free second attack. If range/limb invalid and no specified legal fallback, skip."
    },
    "interrupt_recovery": {
      "eligibility": "Aero standing or crouched adjacent, at least one unrestricted arm or leg; actual Rhowarr declared prone-to-standing recovery on same beat (slot2/beat12 or slot4/beat14 only). Not a strike response, not applicable to hold, standing posture, or an escape attempt; no advance to another beat.",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; moderate/light Effort, Rho Effort includes attempted stand",
      "outcomes": "Party qualified/strong success interrupts the stand-up, leaves Rho prone and costs both applicable Effort; no added damage or control. Party failure permits legal stand-up in the same square; no second roll. Tie rules inherited. If no standing trigger, reserve expires without dice or cost.",
      "animation": "grounded recovery attempt -> controlled interruption or completed rise"
    },
    "downward_strike": {
      "eligibility": "Aero standing or crouched adjacent to prone Rhowarr, one unrestricted striking limb",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; light/light Effort",
      "outcomes": "Qualified/strong success one training impact d4+3 HP; natural20 doubles base dice (2d4+3). Failure no damage; no added automatic condition.",
      "adaptation": "If target standing, substitute single controlled strike with same dice/cost and one free arm, preserves strike intent; no free follow-up. If incompatible grip/range, skip."
    },
    "grounded_control_entry": {
      "eligibility": "Aero standing or crouched adjacent to prone Rhowarr, two unrestricted hands, torso not controlled by another actor, enough space to crouch on own tile. Rassira arm link on distinct region may coexist.",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; moderate/light Effort",
      "outcomes": "On qualified/strong success establish one directed Aero->Rhowarr torso positional_pin maxRange5ft, preserves compatible unrelated links. Aero becomes crouched in own square, Rho stays prone. No HP damage, no free displacement, no numeric +2. On failure no new link or posture. Record prone setup source CW06-H2-B09-R05, consumer and actual pin payoff (one per live prone episode, do not duplicate payoff or pin).",
      "adaptation": "If Rho standing, use standing Clinch Entry (same mods, same moderate/light costs, two free hands, torso region free). Qualified/strong success establishes ordinary torso clinch maxRange5ft; both standing or Aero crouched as legally applicable. No dominant pin or prone payoff, no extra action."
    },
    "recovery": {
      "eligibility": "Rhowarr prone, legal square, no incompatible restraint; arm-only whip hold does not prevent vertical transition if reach and region remain valid",
      "outcomes": "Without actual eligible interrupt or torso pin, automatic rise to standing in own square for light Effort, no d20. With interrupt use its contest; with dominant torso pin use escape instead. If already standing hold, no Effort. Rho cannot stand automatically through dominant pin.",
      "pin_escape": "Rho spends this one recovery card to escape selected pin. Opposed Aero Acrobatics+3 (maintain) vs Rho Athletics+5 (escape), light/moderate Effort, party perspective. Aero qualified/strong success keeps link; Aero failure breaks only this pin and Rho remains prone, requires later legal recovery card to stand. Tie inherited. If slot5 already used player ticket, this later Aero check uses newly authorized independent secure d20 on same beat. No automatic stand or free attack on escape; compatible whip link remains.",
      "link_recovery": "Standing ends current prone episode and clears matching posture constraint; any subsequent prone episode requires actual new mechanical cause. No forced repositioning. Crouched Aero after broken pin remains crouched unless actual move."
    },
    "whip_bind": {
      "eligibility": "Rassira standing within10ft of Rho standing/prone with line of reach, single training whip ready, selected left arm not already restrained",
      "contest": "Rassira skill+4 vs Rhowarr Athletics+5; moderate/light Effort",
      "outcomes": "On qualified/strong success establish directed Rassira->Rho left_arm whip_control maxRange10ft; no HP damage, no free pull and no whole-body immobility. Failure no link. No off_balance state active initially. Existing link sustains automatically with light Effort and no d20. Preserve compatible torso pin; target standing is allowed with regional arm control.",
      "animation": "whip bind, sustain, miss or release only as actual state authorizes"
    },
    "adaptation_C": "Only the explicitly listed same-intent alternatives on revalidation, same card/resource budget and legal target, no reflexive replacement of an untriggered recovery reaction with a strike, no new target or move selected. If invalid otherwise, skip and record reason. No automatic +2, no new tactic/proficiency unlock.",
    "tickets": "Five pre-generated Aero d20 tickets one per beat11..15. Use once only on own beat first eligible Aero d20 check. If unused by end of beat record unused, never move or regenerate. Later eligible checks/tie continuations use fresh Python secrets.randbelow(sides)+1 only after full submission. All dice used must be journaled exactly once, no resolving on reveal.",
    "handback": "After beat15 or valid early separation/training stop, return to Rassira normal battlefield initiative per prior three-hand pilot; no next ordinary action, roll, refresh or live gameplay mutation. Preserve actual conditions, locations, links, resources and receipt history."
  },
  "receipts": []
}
```

</details>

### cw06_h3_player_d20_tickets.jsonl

<details>
<summary>Expand cw06_h3_player_d20_tickets.jsonl</summary>

```jsonl
{"lock_id":"CW06-H3-LCK-001","sha256_locked_checkpoint":"3920f4bb4b146c065fd2a59020b836f9a747f874f74fe2b295a6ced8499a99c5","purpose":"five player-visible reserved d20 tickets; no adjudication","generator":"Python secrets.randbelow(20)+1","status":"generation_started","scope":"isolated sandbox"}
{"ticket_id":"CW06-H3-PD20-B01","beat":1,"absolute_beat":11,"face":6,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H3-PD20-B02","beat":2,"absolute_beat":12,"face":19,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H3-PD20-B03","beat":3,"absolute_beat":13,"face":19,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H3-PD20-B04","beat":4,"absolute_beat":14,"face":9,"status":"reserved","ownership":"Aero","transferable":false}
{"ticket_id":"CW06-H3-PD20-B05","beat":5,"absolute_beat":15,"face":6,"status":"reserved","ownership":"Aero","transferable":false}
{"status":"complete","sha256":"6df08ab2db407a32964e4473f5691938b95b3105aa2a549bb03afcb5588d36ee","count":5,"adjudicated":false}
```

</details>

### cw06_h3_batch_receipts.jsonl

<details>
<summary>Expand cw06_h3_batch_receipts.jsonl</summary>

```jsonl
{"kind":"batch_authorized","lock_id":"CW06-H3-LCK-001","lock_sha256":"3920f4bb4b146c065fd2a59020b836f9a747f874f74fe2b295a6ced8499a99c5","parent_sha256":"1b0733e238e76032731af6a1b2b049081f78c1b66debd1b03e3ec5fa3c50f07f","ticket_commitment":"6df08ab2db407a32964e4473f5691938b95b3105aa2a549bb03afcb5588d36ee","scope":"isolated conversational sandbox; no live campaign nor prior archive changes"}
{"kind":"beat_begin","beat":11,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}}}
{"kind":"ticket_consumed","receipt":"CW06-H3-B11-R01","actor":"Aero","sides":20,"face":6,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B01"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R01","actor":"Rhowarr","sides":20,"face":20,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R01","actor":"Aero","sides":6,"face":6,"label":"Fate","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R01","actor":"Aero","sides":4,"face":1,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R01","actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B11-R01","beat":11,"action":"Axe Kick","draws":[{"actor":"Aero","sides":20,"face":6,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B01"},{"actor":"Rhowarr","sides":20,"face":20,"label":"Resistance d20","source":"python_secrets"},{"actor":"Aero","sides":6,"face":6,"label":"Fate","source":"python_secrets"},{"actor":"Aero","sides":4,"face":1,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}],"party":"Aero","party_mod":3,"npc_mod":5,"exchanges":[{"number":1,"party_d20":6,"npc_d20":20,"minor":0,"fate":6,"nudge":1,"symbol":"Resolve","party_total":10,"npc_total":25,"margin":-15,"band":"strong_failure"}],"party_effort":{"face":1,"tier":"moderate","cost":0,"nominal_cost":0,"before":19,"after":19,"overdraw":false},"npc_effort":{"face":3,"tier":"light","cost":1,"nominal_cost":1,"before":21,"after":20,"overdraw":false},"band":"strong_failure","final_exchange":{"number":1,"party_d20":6,"npc_d20":20,"minor":0,"fate":6,"nudge":1,"symbol":"Resolve","party_total":10,"npc_total":25,"margin":-15,"band":"strong_failure"}}}
{"kind":"event_complete","event":{"beat":11,"actor":"Aero","action":"Axe Kick","outcome":"strong_failure","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":21,"Rassira":19},"resolve":{"Aero":0,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":20,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H3-B11-R01"],"adaptation":null,"animation":"training_strike_resisted"}}
{"kind":"raw_face","receipt":"CW06-H3-B11-R02","actor":"Rassira","sides":20,"face":6,"label":"Contest d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R02","actor":"Rhowarr","sides":20,"face":17,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R02","actor":"Rassira","sides":6,"face":4,"label":"Fate","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R02","actor":"Rassira","sides":4,"face":3,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B11-R02","actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B11-R02","beat":11,"action":"Whip Bind","draws":[{"actor":"Rassira","sides":20,"face":6,"label":"Contest d20","source":"python_secrets"},{"actor":"Rhowarr","sides":20,"face":17,"label":"Resistance d20","source":"python_secrets"},{"actor":"Rassira","sides":6,"face":4,"label":"Fate","source":"python_secrets"},{"actor":"Rassira","sides":4,"face":3,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}],"party":"Rassira","party_mod":4,"npc_mod":5,"exchanges":[{"number":1,"party_d20":6,"npc_d20":17,"minor":0,"fate":4,"nudge":1,"symbol":"Spark","party_total":11,"npc_total":22,"margin":-11,"band":"strong_failure"}],"party_effort":{"face":3,"tier":"moderate","cost":2,"nominal_cost":2,"before":19,"after":17,"overdraw":false},"npc_effort":{"face":3,"tier":"light","cost":1,"nominal_cost":1,"before":20,"after":19,"overdraw":false},"band":"strong_failure","final_exchange":{"number":1,"party_d20":6,"npc_d20":17,"minor":0,"fate":4,"nudge":1,"symbol":"Spark","party_total":11,"npc_total":22,"margin":-11,"band":"strong_failure"}}}
{"kind":"event_complete","event":{"beat":11,"actor":"Rassira","action":"Whip Bind","outcome":"strong_failure","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":20,"Rassira":19},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"receipts":["CW06-H3-B11-R02"],"animation":"whip_bind_missed"}}
{"kind":"event_complete","event":{"beat":11,"actor":"Rhowarr","action":"Hold Position","outcome":"held","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"reason":"controlled defense, ordinary resistance only","animation":"hold_current_posture"}}
{"kind":"beat_complete","beat":11,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}}}
{"kind":"beat_begin","beat":12,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}}}
{"kind":"event_complete","event":{"beat":12,"actor":"Rassira","action":"Hold Position","outcome":"held","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"reason":"no live link","animation":"hold_current_posture"}}
{"kind":"ticket_consumed","receipt":"CW06-H3-B12-R03","actor":"Aero","sides":20,"face":19,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B02"}
{"kind":"raw_face","receipt":"CW06-H3-B12-R03","actor":"Rhowarr","sides":20,"face":6,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B12-R03","actor":"Aero","sides":4,"face":2,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B12-R03","actor":"Rhowarr","sides":4,"face":4,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B12-R03","beat":12,"action":"Interrupt Recovery vs Rhowarr Stand","draws":[{"actor":"Aero","sides":20,"face":19,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B02"},{"actor":"Rhowarr","sides":20,"face":6,"label":"Resistance d20","source":"python_secrets"},{"actor":"Aero","sides":4,"face":2,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":4,"label":"Effort","source":"python_secrets"}],"party":"Aero","party_mod":3,"npc_mod":5,"exchanges":[{"number":1,"party_d20":19,"npc_d20":6,"minor":0,"fate":null,"nudge":0,"symbol":null,"party_total":22,"npc_total":11,"margin":11,"band":"strong_success"}],"party_effort":{"face":2,"tier":"moderate","cost":1,"nominal_cost":1,"before":19,"after":18,"overdraw":false},"npc_effort":{"face":4,"tier":"light","cost":1,"nominal_cost":1,"before":19,"after":18,"overdraw":false},"band":"strong_success","final_exchange":{"number":1,"party_d20":19,"npc_d20":6,"minor":0,"fate":null,"nudge":0,"symbol":null,"party_total":22,"npc_total":11,"margin":11,"band":"strong_success"}}}
{"kind":"event_complete","event":{"beat":12,"actor":"Aero","action":"Interrupt Recovery","outcome":"strong_success","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":19,"Rhowarr":19,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":18,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"receipts":["CW06-H3-B12-R03"],"animation":"interrupt_rise","recovery":{"beat":12,"type":"contested_recovery","outcome":"recovery_interrupted","receipt":"CW06-H3-B12-R03","prone":true,"arm_hold_preserved":false}}}
{"kind":"event_complete","event":{"beat":12,"actor":"Rhowarr","action":"Recover Footing","outcome":"recovery_interrupted","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":18,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":18,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"receipts":[],"resolved_by":"CW06-H3-B12-R03","animation":"same_resolved_exchange_no_new_action"}}
{"kind":"beat_complete","beat":12,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":18,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}}}
{"kind":"beat_begin","beat":13,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":18,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}}}
{"kind":"ticket_consumed","receipt":"CW06-H3-B13-R04","actor":"Aero","sides":20,"face":19,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B03"}
{"kind":"raw_face","receipt":"CW06-H3-B13-R04","actor":"Rhowarr","sides":20,"face":19,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B13-R04","actor":"Aero","sides":4,"face":2,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B13-R04","actor":"Rhowarr","sides":4,"face":4,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B13-R04","beat":13,"action":"Controlled Downward Strike","draws":[{"actor":"Aero","sides":20,"face":19,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B03"},{"actor":"Rhowarr","sides":20,"face":19,"label":"Resistance d20","source":"python_secrets"},{"actor":"Aero","sides":4,"face":2,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":4,"label":"Effort","source":"python_secrets"}],"party":"Aero","party_mod":3,"npc_mod":5,"exchanges":[{"number":1,"party_d20":19,"npc_d20":19,"minor":0,"fate":null,"nudge":0,"symbol":null,"party_total":22,"npc_total":24,"margin":-2,"band":"qualified_failure"}],"party_effort":{"face":2,"tier":"light","cost":0,"nominal_cost":0,"before":18,"after":18,"overdraw":false},"npc_effort":{"face":4,"tier":"light","cost":1,"nominal_cost":1,"before":18,"after":17,"overdraw":false},"band":"qualified_failure","final_exchange":{"number":1,"party_d20":19,"npc_d20":19,"minor":0,"fate":null,"nudge":0,"symbol":null,"party_total":22,"npc_total":24,"margin":-2,"band":"qualified_failure"}}}
{"kind":"event_complete","event":{"beat":13,"actor":"Aero","action":"Controlled Downward Strike","outcome":"qualified_failure","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":18,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":17,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"receipts":["CW06-H3-B13-R04"],"adaptation":null,"animation":"training_strike_resisted"}}
{"kind":"raw_face","receipt":"CW06-H3-B13-R05","actor":"Rassira","sides":20,"face":8,"label":"Contest d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B13-R05","actor":"Rhowarr","sides":20,"face":10,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B13-R05","actor":"Rassira","sides":4,"face":4,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B13-R05","actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B13-R05","beat":13,"action":"Whip Bind","draws":[{"actor":"Rassira","sides":20,"face":8,"label":"Contest d20","source":"python_secrets"},{"actor":"Rhowarr","sides":20,"face":10,"label":"Resistance d20","source":"python_secrets"},{"actor":"Rassira","sides":4,"face":4,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}],"party":"Rassira","party_mod":4,"npc_mod":5,"exchanges":[{"number":1,"party_d20":8,"npc_d20":10,"minor":2,"fate":null,"nudge":0,"symbol":null,"party_total":14,"npc_total":15,"margin":-1,"band":"qualified_failure"}],"party_effort":{"face":4,"tier":"moderate","cost":3,"nominal_cost":3,"before":17,"after":14,"overdraw":false},"npc_effort":{"face":3,"tier":"light","cost":1,"nominal_cost":1,"before":17,"after":16,"overdraw":false},"band":"qualified_failure","final_exchange":{"number":1,"party_d20":8,"npc_d20":10,"minor":2,"fate":null,"nudge":0,"symbol":null,"party_total":14,"npc_total":15,"margin":-1,"band":"qualified_failure"}}}
{"kind":"event_complete","event":{"beat":13,"actor":"Rassira","action":"Whip Bind","outcome":"qualified_failure","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":17,"Rassira":17},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Rassira":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H3-B13-R05"],"animation":"whip_bind_missed"}}
{"kind":"event_complete","event":{"beat":13,"actor":"Rhowarr","action":"Hold Position","outcome":"held","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"reason":"controlled defense, ordinary resistance only","animation":"hold_current_posture"}}
{"kind":"beat_complete","beat":13,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}}}
{"kind":"beat_begin","beat":14,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}}}
{"kind":"event_complete","event":{"beat":14,"actor":"Rassira","action":"Hold Position","outcome":"held","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"reason":"no live link","animation":"hold_current_posture"}}
{"kind":"ticket_consumed","receipt":"CW06-H3-B14-R06","actor":"Aero","sides":20,"face":9,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B04"}
{"kind":"raw_face","receipt":"CW06-H3-B14-R06","actor":"Rhowarr","sides":20,"face":17,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B14-R06","actor":"Aero","sides":4,"face":2,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B14-R06","actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B14-R06","beat":14,"action":"Interrupt Recovery vs Rhowarr Stand","draws":[{"actor":"Aero","sides":20,"face":9,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B04"},{"actor":"Rhowarr","sides":20,"face":17,"label":"Resistance d20","source":"python_secrets"},{"actor":"Aero","sides":4,"face":2,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":3,"label":"Effort","source":"python_secrets"}],"party":"Aero","party_mod":3,"npc_mod":5,"exchanges":[{"number":1,"party_d20":9,"npc_d20":17,"minor":0,"fate":null,"nudge":0,"symbol":null,"party_total":12,"npc_total":22,"margin":-10,"band":"strong_failure"}],"party_effort":{"face":2,"tier":"moderate","cost":1,"nominal_cost":1,"before":18,"after":17,"overdraw":false},"npc_effort":{"face":3,"tier":"light","cost":1,"nominal_cost":1,"before":16,"after":15,"overdraw":false},"band":"strong_failure","final_exchange":{"number":1,"party_d20":9,"npc_d20":17,"minor":0,"fate":null,"nudge":0,"symbol":null,"party_total":12,"npc_total":22,"margin":-10,"band":"strong_failure"}}}
{"kind":"event_complete","event":{"beat":14,"actor":"Aero","action":"Interrupt Recovery","outcome":"strong_failure","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"prone","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":18,"Rhowarr":16,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":["CW06-H3-B14-R06"],"animation":"rise_completed","recovery":{"beat":14,"type":"contested_recovery","outcome":"recovery_completed","receipt":"CW06-H3-B14-R06","prone":false,"arm_hold_preserved":false}}}
{"kind":"event_complete","event":{"beat":14,"actor":"Rhowarr","action":"Recover Footing","outcome":"recovery_completed","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"receipts":[],"resolved_by":"CW06-H3-B14-R06","animation":"same_resolved_exchange_no_new_action"}}
{"kind":"beat_complete","beat":14,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}}}
{"kind":"beat_begin","beat":15,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}}}
{"kind":"adaptation","adaptation":{"beat":15,"actor":"Aero","original":"Grounded Control Entry","substitute":"Standing Clinch Entry","reason":"target already standing","extra_card":false}}
{"kind":"ticket_consumed","receipt":"CW06-H3-B15-R07","actor":"Aero","sides":20,"face":6,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B05"}
{"kind":"raw_face","receipt":"CW06-H3-B15-R07","actor":"Rhowarr","sides":20,"face":10,"label":"Resistance d20","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B15-R07","actor":"Aero","sides":6,"face":2,"label":"Fate","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B15-R07","actor":"Aero","sides":4,"face":1,"label":"Effort","source":"python_secrets"}
{"kind":"raw_face","receipt":"CW06-H3-B15-R07","actor":"Rhowarr","sides":4,"face":2,"label":"Effort","source":"python_secrets"}
{"kind":"receipt_complete","receipt":{"id":"CW06-H3-B15-R07","beat":15,"action":"Standing Clinch Entry","draws":[{"actor":"Aero","sides":20,"face":6,"label":"Contest d20","source":"persisted_ticket","ticket_id":"CW06-H3-PD20-B05"},{"actor":"Rhowarr","sides":20,"face":10,"label":"Resistance d20","source":"python_secrets"},{"actor":"Aero","sides":6,"face":2,"label":"Fate","source":"python_secrets"},{"actor":"Aero","sides":4,"face":1,"label":"Effort","source":"python_secrets"},{"actor":"Rhowarr","sides":4,"face":2,"label":"Effort","source":"python_secrets"}],"party":"Aero","party_mod":3,"npc_mod":5,"exchanges":[{"number":1,"party_d20":6,"npc_d20":10,"minor":0,"fate":2,"nudge":1,"symbol":"Spark","party_total":10,"npc_total":15,"margin":-5,"band":"qualified_failure"}],"party_effort":{"face":1,"tier":"moderate","cost":0,"nominal_cost":0,"before":17,"after":17,"overdraw":false},"npc_effort":{"face":2,"tier":"light","cost":0,"nominal_cost":0,"before":15,"after":15,"overdraw":false},"band":"qualified_failure","final_exchange":{"number":1,"party_d20":6,"npc_d20":10,"minor":0,"fate":2,"nudge":1,"symbol":"Spark","party_total":10,"npc_total":15,"margin":-5,"band":"qualified_failure"}}}
{"kind":"event_complete","event":{"beat":15,"actor":"Aero","action":"Standing Clinch Entry","outcome":"qualified_failure","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Aero":2}},"receipts":["CW06-H3-B15-R07"],"adaptation":{"beat":15,"actor":"Aero","original":"Grounded Control Entry","substitute":"Standing Clinch Entry","reason":"target already standing","extra_card":false},"animation":"control_entry_resisted"}}
{"kind":"event_complete","event":{"beat":15,"actor":"Rassira","action":"Hold Position","outcome":"held","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Aero":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Aero":2}},"reason":"no live link","animation":"hold_current_posture"}}
{"kind":"event_complete","event":{"beat":15,"actor":"Rhowarr","action":"Hold Position","outcome":"held","before":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Aero":2}},"after":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Aero":2}},"reason":"standing already or no eligible recovery","animation":"hold_current_posture"}}
{"kind":"beat_complete","beat":15,"state":{"positions":{"Aero":[4,3],"Rhowarr":[4,4],"Rassira":[5,3]},"postures":{"Aero":"standing","Rhowarr":"standing","Rassira":"standing"},"hp":{"Aero":23,"Rhowarr":32,"Rassira":20},"endurance":{"Aero":17,"Rhowarr":15,"Rassira":14},"resolve":{"Aero":1,"Rassira":0},"gm_ruin":1,"force_points":{"Aero":3},"links":[],"states":[{"id":"CW06-state-01","target":"Rhowarr","type":"off_balance","source":"Aero","sourceReceipt":"CW06-H1-B05-R06","createdBeat":5,"expiresAfterBeat":6,"active":false,"payoffUsed":false,"removed":"cleared by successful voluntary movement"}],"pending":{"Aero":2}}}
{"kind":"batch_complete","result_sha256":"011843e54619a083ac286aa0cd1a740056be2091721b74176c0fdfa76182cc10","receipt_count":7,"ticket_statuses":["used","used","used","used","used"],"nextCombatant":"Rassira"}
```

</details>

### cw06_h3_batch_result.json

<details>
<summary>Expand cw06_h3_batch_result.json</summary>

```json
{
  "lock_id": "CW06-H3-LCK-001",
  "ticket_commitment": "6df08ab2db407a32964e4473f5691938b95b3105aa2a549bb03afcb5588d36ee",
  "batch_status": "complete",
  "hand": 3,
  "parent_sha256": "1b0733e238e76032731af6a1b2b049081f78c1b66debd1b03e3ec5fa3c50f07f",
  "method": "Python secrets.randbelow(sides)+1; precommitted Aero tickets",
  "starting_state": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        4,
        4
      ],
      "Rassira": [
        5,
        3
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "prone",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 19,
      "Rhowarr": 21,
      "Rassira": 19
    },
    "resolve": {
      "Aero": 0,
      "Rassira": 0
    },
    "gm_ruin": 1,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": false,
        "payoffUsed": false,
        "removed": "cleared by successful voluntary movement"
      }
    ],
    "pending": {}
  },
  "candidate_rules": {
    "scope": "All new profiles are Authority Level 7 candidate-only test conventions, not Registry or canon promotion. Use prior training modifiers and action budget. 5 cards/participant; each on the owning beat; no resource/initiative refresh within the hand. No free actions from payoff.",
    "order": "Aero, Rassira, Rhowarr each absolute beat; an Aero reaction waits for actual Rhowarr declaration in the same beat and resolves inside that action, replacing its normal check. Revalidate before each action, including living/training-capable status, posture, range, equipment, regional occupancy, links, action resource. Hold no dice; no extra roll for narration. If training HP reaches 0, stop action by/against that participant and record unused cards/tickets; end engagement early if no valid opponent remains.",
    "effort": "d4 conservation [0,0,0,1], light [0,0,1,1], moderate [0,1,2,3], heavy [1,2,3,4]; cost on eligible attempt even on failure; no costs for invalid/unused actions. Endurance floor 0; if cost exceeds pool, exhaust to 0 and do not invent extra effects; no further paid physical action at 0 pending new adjudication. No resource restoration in this hand.",
    "resolution": "Opposed party d20+listed mod+applicable minor Fate and nudge versus Rhowarr d20+listed mod. Margin bands and natural overrides inherited unchanged, including equal natural extremes tie. Tie: both pay 1 Endurance, continue the same still-eligible contest with independent d20s/applicable Fate; do not spend a new card or repeat base Effort, no player ticket reuse. If exhaustion/invalid state prevents continuation stop without successful effect. Party Fate as inherited.",
    "axe_kick": {
      "eligibility": "Aero standing adjacent to prone Rhowarr, one unrestricted lower limb, no obstruction",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; moderate/light Effort",
      "outcomes": "Qualified/strong success applies one controlled training impact d6+3 HP; natural20 doubles base dice (2d6+3) only; no additional automatic restraint, movement or posture effect. Failure causes no HP loss. No bonus for prone.",
      "adaptation": "If target standing when checked, same-intent single controlled strike profile (see downward strike); no free second attack. If range/limb invalid and no specified legal fallback, skip."
    },
    "interrupt_recovery": {
      "eligibility": "Aero standing or crouched adjacent, at least one unrestricted arm or leg; actual Rhowarr declared prone-to-standing recovery on same beat (slot2/beat12 or slot4/beat14 only). Not a strike response, not applicable to hold, standing posture, or an escape attempt; no advance to another beat.",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; moderate/light Effort, Rho Effort includes attempted stand",
      "outcomes": "Party qualified/strong success interrupts the stand-up, leaves Rho prone and costs both applicable Effort; no added damage or control. Party failure permits legal stand-up in the same square; no second roll. Tie rules inherited. If no standing trigger, reserve expires without dice or cost.",
      "animation": "grounded recovery attempt -> controlled interruption or completed rise"
    },
    "downward_strike": {
      "eligibility": "Aero standing or crouched adjacent to prone Rhowarr, one unrestricted striking limb",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; light/light Effort",
      "outcomes": "Qualified/strong success one training impact d4+3 HP; natural20 doubles base dice (2d4+3). Failure no damage; no added automatic condition.",
      "adaptation": "If target standing, substitute single controlled strike with same dice/cost and one free arm, preserves strike intent; no free follow-up. If incompatible grip/range, skip."
    },
    "grounded_control_entry": {
      "eligibility": "Aero standing or crouched adjacent to prone Rhowarr, two unrestricted hands, torso not controlled by another actor, enough space to crouch on own tile. Rassira arm link on distinct region may coexist.",
      "contest": "Aero Acrobatics+3 vs Rhowarr Athletics+5; moderate/light Effort",
      "outcomes": "On qualified/strong success establish one directed Aero->Rhowarr torso positional_pin maxRange5ft, preserves compatible unrelated links. Aero becomes crouched in own square, Rho stays prone. No HP damage, no free displacement, no numeric +2. On failure no new link or posture. Record prone setup source CW06-H2-B09-R05, consumer and actual pin payoff (one per live prone episode, do not duplicate payoff or pin).",
      "adaptation": "If Rho standing, use standing Clinch Entry (same mods, same moderate/light costs, two free hands, torso region free). Qualified/strong success establishes ordinary torso clinch maxRange5ft; both standing or Aero crouched as legally applicable. No dominant pin or prone payoff, no extra action."
    },
    "recovery": {
      "eligibility": "Rhowarr prone, legal square, no incompatible restraint; arm-only whip hold does not prevent vertical transition if reach and region remain valid",
      "outcomes": "Without actual eligible interrupt or torso pin, automatic rise to standing in own square for light Effort, no d20. With interrupt use its contest; with dominant torso pin use escape instead. If already standing hold, no Effort. Rho cannot stand automatically through dominant pin.",
      "pin_escape": "Rho spends this one recovery card to escape selected pin. Opposed Aero Acrobatics+3 (maintain) vs Rho Athletics+5 (escape), light/moderate Effort, party perspective. Aero qualified/strong success keeps link; Aero failure breaks only this pin and Rho remains prone, requires later legal recovery card to stand. Tie inherited. If slot5 already used player ticket, this later Aero check uses newly authorized independent secure d20 on same beat. No automatic stand or free attack on escape; compatible whip link remains.",
      "link_recovery": "Standing ends current prone episode and clears matching posture constraint; any subsequent prone episode requires actual new mechanical cause. No forced repositioning. Crouched Aero after broken pin remains crouched unless actual move."
    },
    "whip_bind": {
      "eligibility": "Rassira standing within10ft of Rho standing/prone with line of reach, single training whip ready, selected left arm not already restrained",
      "contest": "Rassira skill+4 vs Rhowarr Athletics+5; moderate/light Effort",
      "outcomes": "On qualified/strong success establish directed Rassira->Rho left_arm whip_control maxRange10ft; no HP damage, no free pull and no whole-body immobility. Failure no link. No off_balance state active initially. Existing link sustains automatically with light Effort and no d20. Preserve compatible torso pin; target standing is allowed with regional arm control.",
      "animation": "whip bind, sustain, miss or release only as actual state authorizes"
    },
    "adaptation_C": "Only the explicitly listed same-intent alternatives on revalidation, same card/resource budget and legal target, no reflexive replacement of an untriggered recovery reaction with a strike, no new target or move selected. If invalid otherwise, skip and record reason. No automatic +2, no new tactic/proficiency unlock.",
    "tickets": "Five pre-generated Aero d20 tickets one per beat11..15. Use once only on own beat first eligible Aero d20 check. If unused by end of beat record unused, never move or regenerate. Later eligible checks/tie continuations use fresh Python secrets.randbelow(sides)+1 only after full submission. All dice used must be journaled exactly once, no resolving on reveal.",
    "handback": "After beat15 or valid early separation/training stop, return to Rassira normal battlefield initiative per prior three-hand pilot; no next ordinary action, roll, refresh or live gameplay mutation. Preserve actual conditions, locations, links, resources and receipt history."
  },
  "tickets": [
    {
      "ticket_id": "CW06-H3-PD20-B01",
      "beat": 1,
      "absolute_beat": 11,
      "face": 6,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H3-B11-R01"
    },
    {
      "ticket_id": "CW06-H3-PD20-B02",
      "beat": 2,
      "absolute_beat": 12,
      "face": 19,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H3-B12-R03"
    },
    {
      "ticket_id": "CW06-H3-PD20-B03",
      "beat": 3,
      "absolute_beat": 13,
      "face": 19,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H3-B13-R04"
    },
    {
      "ticket_id": "CW06-H3-PD20-B04",
      "beat": 4,
      "absolute_beat": 14,
      "face": 9,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H3-B14-R06"
    },
    {
      "ticket_id": "CW06-H3-PD20-B05",
      "beat": 5,
      "absolute_beat": 15,
      "face": 6,
      "status": "used",
      "ownership": "Aero",
      "transferable": false,
      "receipt": "CW06-H3-B15-R07"
    }
  ],
  "receipts": [
    {
      "id": "CW06-H3-B11-R01",
      "beat": 11,
      "action": "Axe Kick",
      "draws": [
        {
          "actor": "Aero",
          "sides": 20,
          "face": 6,
          "label": "Contest d20",
          "source": "persisted_ticket",
          "ticket_id": "CW06-H3-PD20-B01"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 20,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 6,
          "face": 6,
          "label": "Fate",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 4,
          "face": 1,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 3,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Aero",
      "party_mod": 3,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 6,
          "npc_d20": 20,
          "minor": 0,
          "fate": 6,
          "nudge": 1,
          "symbol": "Resolve",
          "party_total": 10,
          "npc_total": 25,
          "margin": -15,
          "band": "strong_failure"
        }
      ],
      "party_effort": {
        "face": 1,
        "tier": "moderate",
        "cost": 0,
        "nominal_cost": 0,
        "before": 19,
        "after": 19,
        "overdraw": false
      },
      "npc_effort": {
        "face": 3,
        "tier": "light",
        "cost": 1,
        "nominal_cost": 1,
        "before": 21,
        "after": 20,
        "overdraw": false
      },
      "band": "strong_failure",
      "final_exchange": {
        "number": 1,
        "party_d20": 6,
        "npc_d20": 20,
        "minor": 0,
        "fate": 6,
        "nudge": 1,
        "symbol": "Resolve",
        "party_total": 10,
        "npc_total": 25,
        "margin": -15,
        "band": "strong_failure"
      }
    },
    {
      "id": "CW06-H3-B11-R02",
      "beat": 11,
      "action": "Whip Bind",
      "draws": [
        {
          "actor": "Rassira",
          "sides": 20,
          "face": 6,
          "label": "Contest d20",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 17,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Rassira",
          "sides": 6,
          "face": 4,
          "label": "Fate",
          "source": "python_secrets"
        },
        {
          "actor": "Rassira",
          "sides": 4,
          "face": 3,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 3,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Rassira",
      "party_mod": 4,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 6,
          "npc_d20": 17,
          "minor": 0,
          "fate": 4,
          "nudge": 1,
          "symbol": "Spark",
          "party_total": 11,
          "npc_total": 22,
          "margin": -11,
          "band": "strong_failure"
        }
      ],
      "party_effort": {
        "face": 3,
        "tier": "moderate",
        "cost": 2,
        "nominal_cost": 2,
        "before": 19,
        "after": 17,
        "overdraw": false
      },
      "npc_effort": {
        "face": 3,
        "tier": "light",
        "cost": 1,
        "nominal_cost": 1,
        "before": 20,
        "after": 19,
        "overdraw": false
      },
      "band": "strong_failure",
      "final_exchange": {
        "number": 1,
        "party_d20": 6,
        "npc_d20": 17,
        "minor": 0,
        "fate": 4,
        "nudge": 1,
        "symbol": "Spark",
        "party_total": 11,
        "npc_total": 22,
        "margin": -11,
        "band": "strong_failure"
      }
    },
    {
      "id": "CW06-H3-B12-R03",
      "beat": 12,
      "action": "Interrupt Recovery vs Rhowarr Stand",
      "draws": [
        {
          "actor": "Aero",
          "sides": 20,
          "face": 19,
          "label": "Contest d20",
          "source": "persisted_ticket",
          "ticket_id": "CW06-H3-PD20-B02"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 6,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 4,
          "face": 2,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 4,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Aero",
      "party_mod": 3,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 19,
          "npc_d20": 6,
          "minor": 0,
          "fate": null,
          "nudge": 0,
          "symbol": null,
          "party_total": 22,
          "npc_total": 11,
          "margin": 11,
          "band": "strong_success"
        }
      ],
      "party_effort": {
        "face": 2,
        "tier": "moderate",
        "cost": 1,
        "nominal_cost": 1,
        "before": 19,
        "after": 18,
        "overdraw": false
      },
      "npc_effort": {
        "face": 4,
        "tier": "light",
        "cost": 1,
        "nominal_cost": 1,
        "before": 19,
        "after": 18,
        "overdraw": false
      },
      "band": "strong_success",
      "final_exchange": {
        "number": 1,
        "party_d20": 19,
        "npc_d20": 6,
        "minor": 0,
        "fate": null,
        "nudge": 0,
        "symbol": null,
        "party_total": 22,
        "npc_total": 11,
        "margin": 11,
        "band": "strong_success"
      }
    },
    {
      "id": "CW06-H3-B13-R04",
      "beat": 13,
      "action": "Controlled Downward Strike",
      "draws": [
        {
          "actor": "Aero",
          "sides": 20,
          "face": 19,
          "label": "Contest d20",
          "source": "persisted_ticket",
          "ticket_id": "CW06-H3-PD20-B03"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 19,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 4,
          "face": 2,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 4,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Aero",
      "party_mod": 3,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 19,
          "npc_d20": 19,
          "minor": 0,
          "fate": null,
          "nudge": 0,
          "symbol": null,
          "party_total": 22,
          "npc_total": 24,
          "margin": -2,
          "band": "qualified_failure"
        }
      ],
      "party_effort": {
        "face": 2,
        "tier": "light",
        "cost": 0,
        "nominal_cost": 0,
        "before": 18,
        "after": 18,
        "overdraw": false
      },
      "npc_effort": {
        "face": 4,
        "tier": "light",
        "cost": 1,
        "nominal_cost": 1,
        "before": 18,
        "after": 17,
        "overdraw": false
      },
      "band": "qualified_failure",
      "final_exchange": {
        "number": 1,
        "party_d20": 19,
        "npc_d20": 19,
        "minor": 0,
        "fate": null,
        "nudge": 0,
        "symbol": null,
        "party_total": 22,
        "npc_total": 24,
        "margin": -2,
        "band": "qualified_failure"
      }
    },
    {
      "id": "CW06-H3-B13-R05",
      "beat": 13,
      "action": "Whip Bind",
      "draws": [
        {
          "actor": "Rassira",
          "sides": 20,
          "face": 8,
          "label": "Contest d20",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 10,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Rassira",
          "sides": 4,
          "face": 4,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 3,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Rassira",
      "party_mod": 4,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 8,
          "npc_d20": 10,
          "minor": 2,
          "fate": null,
          "nudge": 0,
          "symbol": null,
          "party_total": 14,
          "npc_total": 15,
          "margin": -1,
          "band": "qualified_failure"
        }
      ],
      "party_effort": {
        "face": 4,
        "tier": "moderate",
        "cost": 3,
        "nominal_cost": 3,
        "before": 17,
        "after": 14,
        "overdraw": false
      },
      "npc_effort": {
        "face": 3,
        "tier": "light",
        "cost": 1,
        "nominal_cost": 1,
        "before": 17,
        "after": 16,
        "overdraw": false
      },
      "band": "qualified_failure",
      "final_exchange": {
        "number": 1,
        "party_d20": 8,
        "npc_d20": 10,
        "minor": 2,
        "fate": null,
        "nudge": 0,
        "symbol": null,
        "party_total": 14,
        "npc_total": 15,
        "margin": -1,
        "band": "qualified_failure"
      }
    },
    {
      "id": "CW06-H3-B14-R06",
      "beat": 14,
      "action": "Interrupt Recovery vs Rhowarr Stand",
      "draws": [
        {
          "actor": "Aero",
          "sides": 20,
          "face": 9,
          "label": "Contest d20",
          "source": "persisted_ticket",
          "ticket_id": "CW06-H3-PD20-B04"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 17,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 4,
          "face": 2,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 3,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Aero",
      "party_mod": 3,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 9,
          "npc_d20": 17,
          "minor": 0,
          "fate": null,
          "nudge": 0,
          "symbol": null,
          "party_total": 12,
          "npc_total": 22,
          "margin": -10,
          "band": "strong_failure"
        }
      ],
      "party_effort": {
        "face": 2,
        "tier": "moderate",
        "cost": 1,
        "nominal_cost": 1,
        "before": 18,
        "after": 17,
        "overdraw": false
      },
      "npc_effort": {
        "face": 3,
        "tier": "light",
        "cost": 1,
        "nominal_cost": 1,
        "before": 16,
        "after": 15,
        "overdraw": false
      },
      "band": "strong_failure",
      "final_exchange": {
        "number": 1,
        "party_d20": 9,
        "npc_d20": 17,
        "minor": 0,
        "fate": null,
        "nudge": 0,
        "symbol": null,
        "party_total": 12,
        "npc_total": 22,
        "margin": -10,
        "band": "strong_failure"
      }
    },
    {
      "id": "CW06-H3-B15-R07",
      "beat": 15,
      "action": "Standing Clinch Entry",
      "draws": [
        {
          "actor": "Aero",
          "sides": 20,
          "face": 6,
          "label": "Contest d20",
          "source": "persisted_ticket",
          "ticket_id": "CW06-H3-PD20-B05"
        },
        {
          "actor": "Rhowarr",
          "sides": 20,
          "face": 10,
          "label": "Resistance d20",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 6,
          "face": 2,
          "label": "Fate",
          "source": "python_secrets"
        },
        {
          "actor": "Aero",
          "sides": 4,
          "face": 1,
          "label": "Effort",
          "source": "python_secrets"
        },
        {
          "actor": "Rhowarr",
          "sides": 4,
          "face": 2,
          "label": "Effort",
          "source": "python_secrets"
        }
      ],
      "party": "Aero",
      "party_mod": 3,
      "npc_mod": 5,
      "exchanges": [
        {
          "number": 1,
          "party_d20": 6,
          "npc_d20": 10,
          "minor": 0,
          "fate": 2,
          "nudge": 1,
          "symbol": "Spark",
          "party_total": 10,
          "npc_total": 15,
          "margin": -5,
          "band": "qualified_failure"
        }
      ],
      "party_effort": {
        "face": 1,
        "tier": "moderate",
        "cost": 0,
        "nominal_cost": 0,
        "before": 17,
        "after": 17,
        "overdraw": false
      },
      "npc_effort": {
        "face": 2,
        "tier": "light",
        "cost": 0,
        "nominal_cost": 0,
        "before": 15,
        "after": 15,
        "overdraw": false
      },
      "band": "qualified_failure",
      "final_exchange": {
        "number": 1,
        "party_d20": 6,
        "npc_d20": 10,
        "minor": 0,
        "fate": 2,
        "nudge": 1,
        "symbol": "Spark",
        "party_total": 10,
        "npc_total": 15,
        "margin": -5,
        "band": "qualified_failure"
      }
    }
  ],
  "events": [
    {
      "beat": 11,
      "actor": "Aero",
      "action": "Axe Kick",
      "outcome": "strong_failure",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 21,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 0,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 20,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H3-B11-R01"
      ],
      "adaptation": null,
      "animation": "training_strike_resisted"
    },
    {
      "beat": 11,
      "actor": "Rassira",
      "action": "Whip Bind",
      "outcome": "strong_failure",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 20,
          "Rassira": 19
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 19,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "receipts": [
        "CW06-H3-B11-R02"
      ],
      "animation": "whip_bind_missed"
    },
    {
      "beat": 11,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "outcome": "held",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 19,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 19,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "reason": "controlled defense, ordinary resistance only",
      "animation": "hold_current_posture"
    },
    {
      "beat": 12,
      "actor": "Rassira",
      "action": "Hold Position",
      "outcome": "held",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 19,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 19,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "reason": "no live link",
      "animation": "hold_current_posture"
    },
    {
      "beat": 12,
      "actor": "Aero",
      "action": "Interrupt Recovery",
      "outcome": "strong_success",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 19,
          "Rhowarr": 19,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 18,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "receipts": [
        "CW06-H3-B12-R03"
      ],
      "animation": "interrupt_rise",
      "recovery": {
        "beat": 12,
        "type": "contested_recovery",
        "outcome": "recovery_interrupted",
        "receipt": "CW06-H3-B12-R03",
        "prone": true,
        "arm_hold_preserved": false
      }
    },
    {
      "beat": 12,
      "actor": "Rhowarr",
      "action": "Recover Footing",
      "outcome": "recovery_interrupted",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 18,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 18,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "receipts": [],
      "resolved_by": "CW06-H3-B12-R03",
      "animation": "same_resolved_exchange_no_new_action"
    },
    {
      "beat": 13,
      "actor": "Aero",
      "action": "Controlled Downward Strike",
      "outcome": "qualified_failure",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 18,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 17,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "receipts": [
        "CW06-H3-B13-R04"
      ],
      "adaptation": null,
      "animation": "training_strike_resisted"
    },
    {
      "beat": 13,
      "actor": "Rassira",
      "action": "Whip Bind",
      "outcome": "qualified_failure",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 17,
          "Rassira": 17
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Rassira": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 16,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H3-B13-R05"
      ],
      "animation": "whip_bind_missed"
    },
    {
      "beat": 13,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "outcome": "held",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 16,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 16,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "reason": "controlled defense, ordinary resistance only",
      "animation": "hold_current_posture"
    },
    {
      "beat": 14,
      "actor": "Rassira",
      "action": "Hold Position",
      "outcome": "held",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 16,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 16,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "reason": "no live link",
      "animation": "hold_current_posture"
    },
    {
      "beat": 14,
      "actor": "Aero",
      "action": "Interrupt Recovery",
      "outcome": "strong_failure",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "prone",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 18,
          "Rhowarr": 16,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [
        "CW06-H3-B14-R06"
      ],
      "animation": "rise_completed",
      "recovery": {
        "beat": 14,
        "type": "contested_recovery",
        "outcome": "recovery_completed",
        "receipt": "CW06-H3-B14-R06",
        "prone": false,
        "arm_hold_preserved": false
      }
    },
    {
      "beat": 14,
      "actor": "Rhowarr",
      "action": "Recover Footing",
      "outcome": "recovery_completed",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "receipts": [],
      "resolved_by": "CW06-H3-B14-R06",
      "animation": "same_resolved_exchange_no_new_action"
    },
    {
      "beat": 15,
      "actor": "Aero",
      "action": "Standing Clinch Entry",
      "outcome": "qualified_failure",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {}
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Aero": 2
        }
      },
      "receipts": [
        "CW06-H3-B15-R07"
      ],
      "adaptation": {
        "beat": 15,
        "actor": "Aero",
        "original": "Grounded Control Entry",
        "substitute": "Standing Clinch Entry",
        "reason": "target already standing",
        "extra_card": false
      },
      "animation": "control_entry_resisted"
    },
    {
      "beat": 15,
      "actor": "Rassira",
      "action": "Hold Position",
      "outcome": "held",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Aero": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Aero": 2
        }
      },
      "reason": "no live link",
      "animation": "hold_current_posture"
    },
    {
      "beat": 15,
      "actor": "Rhowarr",
      "action": "Hold Position",
      "outcome": "held",
      "before": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Aero": 2
        }
      },
      "after": {
        "positions": {
          "Aero": [
            4,
            3
          ],
          "Rhowarr": [
            4,
            4
          ],
          "Rassira": [
            5,
            3
          ]
        },
        "postures": {
          "Aero": "standing",
          "Rhowarr": "standing",
          "Rassira": "standing"
        },
        "hp": {
          "Aero": 23,
          "Rhowarr": 32,
          "Rassira": 20
        },
        "endurance": {
          "Aero": 17,
          "Rhowarr": 15,
          "Rassira": 14
        },
        "resolve": {
          "Aero": 1,
          "Rassira": 0
        },
        "gm_ruin": 1,
        "force_points": {
          "Aero": 3
        },
        "links": [],
        "states": [
          {
            "id": "CW06-state-01",
            "target": "Rhowarr",
            "type": "off_balance",
            "source": "Aero",
            "sourceReceipt": "CW06-H1-B05-R06",
            "createdBeat": 5,
            "expiresAfterBeat": 6,
            "active": false,
            "payoffUsed": false,
            "removed": "cleared by successful voluntary movement"
          }
        ],
        "pending": {
          "Aero": 2
        }
      },
      "reason": "standing already or no eligible recovery",
      "animation": "hold_current_posture"
    }
  ],
  "payoffs": [],
  "recovery_checks": [
    {
      "beat": 12,
      "type": "contested_recovery",
      "outcome": "recovery_interrupted",
      "receipt": "CW06-H3-B12-R03",
      "prone": true,
      "arm_hold_preserved": false
    },
    {
      "beat": 14,
      "type": "contested_recovery",
      "outcome": "recovery_completed",
      "receipt": "CW06-H3-B14-R06",
      "prone": false,
      "arm_hold_preserved": false
    }
  ],
  "adaptations": [
    {
      "beat": 15,
      "actor": "Aero",
      "original": "Grounded Control Entry",
      "substitute": "Standing Clinch Entry",
      "reason": "target already standing",
      "extra_card": false
    }
  ],
  "posture_transitions": [
    {
      "beat": 14,
      "actor": "Rhowarr",
      "from": "prone",
      "to": "standing",
      "source": "CW06-H3-B14-R06"
    }
  ],
  "completed_beats": [
    11,
    12,
    13,
    14,
    15
  ],
  "window_active": false,
  "next_hand": null,
  "ordinaryInitiativeReturned": true,
  "nextCombatant": "Rassira",
  "ordinaryInitiativeRefreshed": false,
  "handbackReason": "three-hand pilot cap",
  "final": {
    "positions": {
      "Aero": [
        4,
        3
      ],
      "Rhowarr": [
        4,
        4
      ],
      "Rassira": [
        5,
        3
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rhowarr": "standing",
      "Rassira": "standing"
    },
    "hp": {
      "Aero": 23,
      "Rhowarr": 32,
      "Rassira": 20
    },
    "endurance": {
      "Aero": 17,
      "Rhowarr": 15,
      "Rassira": 14
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gm_ruin": 1,
    "force_points": {
      "Aero": 3
    },
    "links": [],
    "states": [
      {
        "id": "CW06-state-01",
        "target": "Rhowarr",
        "type": "off_balance",
        "source": "Aero",
        "sourceReceipt": "CW06-H1-B05-R06",
        "createdBeat": 5,
        "expiresAfterBeat": 6,
        "active": false,
        "payoffUsed": false,
        "removed": "cleared by successful voluntary movement"
      }
    ],
    "pending": {
      "Aero": 2
    }
  },
  "live_gameplay_changed": false,
  "original_lock_unchanged": true,
  "original_tickets_unchanged": true,
  "parent_checkpoint_unchanged": true
}
```

</details>

