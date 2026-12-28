# Genesis Protocol — Pairwise Combat Synergy playtest (three-hand two-on-one)
 
**Date:** 2026-12-27 (America/New_York)  
**Authority:** Level 7 / CANDIDATE / isolated conversational sandbox; docs-only.  
**Workstream:** `docs/cow-playtest-2026-12-27` (existing branch; no new branch, merge, deployment, registry or runtime change).  
**Predecessor:** [Battlefield intervention and two-on-one baseline, c22fb34](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/c22fb3477b2c0108cfe5604535c459d4fe960dd7/docs/design-proposals/contest-of-wills-intervention-two-on-one-playtest-2026-12-27.md).  
**Earlier baseline:** [Five-card solo playtest, e29f3c7](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/e29f3c777b90ab3c3658cd35a7375f337ef17b6b/docs/design-proposals/contest-of-wills-aero-rhowarr-playtest-2026-12-27.md).

## 1. Scope and authority

Owner confirmed normal battlefield initiative resumes when the CoW window ends; it can end early on meaningful separation or at the experimental three-hand maximum, even if a control link survives. Do not require three hands after separation, reset ordinary initiative, remove surviving statuses automatically, or grant extra actions. User requested a persistent testing branch for close-quarters exercise documentation and specifically requested this commit on the same previous branch.

The supplied project source `relationship_maneuvers_framework.yml` (document id `genesis_relationship_maneuvers_framework`) is the adopted **framework**: team maneuvers emerge from shared experience, relationships, and play; potential grants no mechanics; build synergy alone never grants a maneuver; costs/range/prerequisites/results must be defined; progression is separate. The new numerical effects below were tested as candidate profiles only. The pilot used independent blind context-isolated agent commitments for each of Rhowarr and Rassira across all three hands, obtained before showing the agents the owner hand or the other agent commitment. Agents saw public state, not exact partner hand. GM adjudicated and used recorded local RNG. No claim of production Atomic engine execution or verified secrecy outside this limited context-isolation method.

No change to live Hask Meadow, permanent character unlocks, equipment, species, production rules, or canonical relationship records. Rhowarr is Trandoshan. The original close-quarters test was a control scenario, but here the actual choices and random faces differ; do not attribute cross-encounter differences causally to synergy.

## 2. Candidate paired profile and controlled check

Aero↔Rassira temporarily assigned **Practiced Partners** (fixture label, not a canonical rank or progression threshold). Relationship, pair-specific Combat Synergy, individual technique Mastery, and individual sequence Tactics are separate dimensions. Distinct character pairings do not share the same mastery or unlocks. No automatic bonus to all party allies or summed Strength.

| Candidate | Eligibility and cost | Benefit and limitations |
|---|---|---|
| Linked Footwork | Both pay compatible Move cards in same beat; aware of each other, within 15 ft at start; distinct legal destinations, preserve control links; expressly coordinated intent | The following character's Effort tier -1. No extra movement or card. A matching ordinary partner-directed Move may qualify when intention and independently chosen partner action genuinely match; no retroactive match. |
| Opening Handoff | Genuine successful paid Attack/Angle setup; compatible paid ally follow-up by next beat; current geometry/required effect still valid | +2 to actual eligible check; no duplicate equivalent bonus. A tether-dependent opportunity ceases if tether is broken. |
| Protective Handoff | Actual eligible attack/response window during paid partner transition/recovery, eligible protective response and legal geometry | Protective actor's Effort tier -1, no free Reaction. Ordinary intervention can still be legal without special benefit. |

Shared limit **one special benefit per hand** (test assumption). First valid activation consumes allowance even if same d4 face produces no numeric saving. Ordinary cooperation unlimited within paid legal cards. Future compare cap per hand vs per maneuver vs meaningful numeric effect, without allowing retries to fish for favorable dice.

Before interactive play, fixed replay of baseline Hand2: partner movement Effort d4=3, Light cost1 -> Conservation cost0, bind still 8 vs11 (margin -3), Ra final E13 ->14, same handback. Exact enumeration of 2,400 weighted d20/d20/d6 outcomes using stipulated natural overrides, nonnatural Fate nudge and identical opposing +4: no bonus win 47.5%; +1 win 52%; +2 win 56.25%; +3 win 60.25%. Ties respectively 5%, 4.75%, 4.5%, 4.125%. These are conditional probabilities of winning when modifier eligible, not campaign simulation or statistical proof of balance. Seven narrow eligibility predicate assertions passed (eligible, locked, unmatched, illegal, no actual setup, used cap, duplicated bonus); not end-to-end runtime tests.

## 3. Fixture and adjudication contract

7×5 grid, 5-ft squares, diagonal 5 ft. Coordinates below zero-based top-left, obstacles (0,0),(1,0),(5,3),(6,3),(2,4),(6,0). Player's later bottom-left one-based coordinates (5,4) and (6,3) map to (4,1) and (5,2), respectively. Start Aero (3,2), Rhowarr (4,2), Rassira (6,2), all standing unrestrained, no droids. Aero HP23 E22 FP3 Resolve0, strike+5, Acrobatics+3, Will+2, Athletics−1 from action register; Rassira HP20 E22 whip+4, Acrobatics+2, one training whip reach10ft, Resolve0; Rho HP32 E24 Athletics+5, strike+3, defense+4. GM Ruin0 for fresh sandbox.

Five unrestricted slots per hand, no category quotas; reserved Response needs real eligible trigger and may advance once consuming original slot. One predeclared adaptation after beat1. For simultaneous competing active actions pilot order A→Ra→Rho, triggers may advance. Movement-first order is provisional, not settled simultaneity rule. On legal check errors no phantom rolls or costs. Individual control links isolate region, don't automatically immobilize other limbs. No extra auto-grapple, free drag or free attack. Physical positioning +2 complementary control and learned pair synergy are separate; no automatic bonus. We did not charge a periodic control-maintenance tax; this is not a final upkeep decision.

Fate: party d20 triggers 1,5,6,10,11,15,16,20; d6 1 Ruin, 2 Spark, 3 Strain, 4 Spark, 5 Strain, 6 Resolve; positive +1 and negative -1 objective nudge on nonnatural results; natural 1/20 override. Nat1 positive Spark, negative Ruin; nat20 positive Resolve, negative Strain. NPC no Fate in this fixture (matched baseline), not universal approval. Spark/Strain settle in adjudication as bounded Set Up +2 or Telegraphed -2 next eligible check; no unspent minor bank. Major bank persists. No GM Ruin spent. Ties bilateral 1 E and continuation of original committed contest; no free card or fresh base Effort, separate Fate as applicable, no tie reroll of existing receipt; potential reaction reprioritization only when an actual reserved response is legal. Tier arrays Conservation [0,0,0,1], Light [0,0,1,1], Moderate [0,1,2,3], Heavy [1,2,3,4], Explosive [2,3,4,5]. At 0 E subsequent physical checks have Disadvantage; no underflow (not reached). Controlled unarmed hit d4+3, whip d4+2, controlled non-damaging throws as candidate; no serious injury. Outcome bands from initiator/party perspective: <=−6 strong failure, −5..−1 qualified failure, 0 tie, +1..+4 qualified success, >=+5 strong success, natural override. Avoid conflating tempo and Crucible.

Resolve-assisted paid ordinary shove (H2) and conditional paid active throw (H3) were test-only self-Advantage extensions, not established Registry effects. User authorized conditional spend. Shove used raw Athletics−1 from `recovered_refs/Aero_Combat_Action_Register_v0.1.md`; standard shove formula/distance/DEX substitution remains unresolved; success moves 5ft into clear closer cell only, no automatic displacement/link break. Active throw would use prepared legal leverage/appropriate grip or actual complementary ally control and Acrobatics+3 vs Athletics+5; Heavy effort, light defense; no automatic slam, damage amplification, second whip or extra card. Candidate interpretation of Slot5 as paid active throw alternative if reactive trigger fails was predeclared; no roll occurred for it. Second whip not provided in fixture. No permanent mechanic adopted by this report.

## 4. Interactive commitments and results

### Hand 1 — Support first, then constrained reversal

| Slot | Aero | Rassira independent | Rhowarr independent |
|---|---|---|---|
| 1 | Linked Footwork | Whip Bind | Angle step outside whip reach |
| 2 | Step toward Rassira | Matching Linked Footwork if possible | Grapple Aero if adjacent |
| 3 | Opening Handoff Angle | Pull if linked/clear, else guard | Reserved first incoming defense |
| 4 | Reactive Throw requires Angle | Protective Handoff on actual eligible threat during partner transition/recovery | Shove held Aero else strike/close |
| 5 | Protective Assistance | Disengage preserving tether | Reset if safe else nearby strike |

Owner: all synergy attempted. Rho adaptation would retarget grapple to Ra if Aero escaped reach and Ra adjacent; did not trigger. Ra adaptation changes movement destination if initial bind fails/range lost; not needed. A first step from (3,2) to (4,1) unmatched. Ra bind 14 vs9 strong, Ruin banked; Rho reserved defense consumed and his escape geometry blocked by tether, guard. Beat2 A→(5,1), Ra→(5,2) fallback from occupied preferred square; paired move valid, Light→Conservation face1 cost0 under either. Rho one-arm torso hold wins 13 vs10 despite controlled arm. Aero Spark +2 on next Angle, succeeds 10 vs9, Strain -2 on following throw. Ra pull invalid (nearest legal closer square occupied); guard. Throw vs shove 19–19, bilateral E1, continuation 10 vs15 Rho wins, Aero Resolve1, Rho moves Aero to (4,1) retaining hold; Ra moves to (6,1) preserving tether. Rho tags Aero unsuccessfully 15 vs20, Aero Resolve+1. Protective Assistance untriggered, Ra reactive protection not legal on completed movement/no viable interception geometry. Both controls active and no injury.

### Hand 2 — Break grip and push toward partner

| Slot | Aero | Rassira independent | Rhowarr independent |
|---|---|---|---|
| 1 | Grappling Reversal | Whip leverage Angle | Break hostile tether |
| 2 | Present Opening | Pull; adaptive reacquisition if tether lost | Brace; guard if no trigger by slot2 |
| 3 | Break Grip | Protection during eligible transition/recovery | Controlled throw if holding Aero |
| 4 | Acrobatic Escape | Move toward (5,0), alternate (6,2)/(5,1) | Move if free, otherwise escape whip link |
| 5 | Spend Resolve for push | Maintain whip pressure, else whip strike | Strike Ra if reachable else Aero |

Owner: reversal and opening, break grip/escape to help Ra, conditional Resolve to push Rho toward her. Ra adaptation to regain whip link triggered; Rho swap slots3/4 if still bound at beat1 close did not (arm freed then recaptured beat2). Reversal 15 vs17 failed, A Spark +2. Ra angle 20 vs11 strong but independent Rho escape succeeds 12 vs10, invalidates line; Ra gains two Resolve. A opening 12 vs20 fails, Ra reacquires 13 vs9 without bonus. Beat3 Aero Break Grip 22 vs7 strong, removes only torso link and cancels Rho throw (guard fallback). Beat4 A legal step to (3,2), Ra to (5,0) coordinated, Light→Conservation face2 cost0 either way; Rho tries to escape but Ra natural20 (Strain next check), tether holds. Beat5 A paid Resolve1 for Advantage, d20 [10,3] kept10 −1 Athletics +1 Fate =10 vs7, push (5,1) achieved. Advantage did not change success if first d20 retained and opponent/Fate held fixed; no free motion. Spark settled to temporary +2 next eligible check, expired at Hand3 beat1 if unused. Ra whip pressure 19 vs13 strong, Resolve+1, Rho now adjacent to Ra, strikes her per independent preference. 7–7 tie, bilateral E1 and Ra Strain, continuation natural1 negative Fate Ruin, Rho19; training damage d4=2+3=5. Rho's free arm can attack despite held other arm; no new hold. Protective response untriggered on earlier canceled throw.

### Hand 3 — Planned coordinated throw; successful setup, independently denied reach

| Slot | Aero | Rassira independent | Rhowarr independent |
|---|---|---|---|
| 1 | Advance to player (5,4) / grid (4,1) | Whip leverage Angle | Break whip control |
| 2 | Establish Flank | Move, adaptive rebind if link lost | Strike Ra if adjacent, else legal close |
| 3 | Opening Handoff | Protective response on real attack against Aero during transition/recovery | Reserved defense, guard if unused |
| 4 | Reactive Throw | Controlled-arm balance disruption or rebind | Free-arm control Ra, adaptive separation if freed after beat1 |
| 5 | Resolve-assisted active throw alternative if valid | Guard, preserve tether | Separation toward (6,2) zero-based else guard |

Owner requested approach on left flank at bottom-left one-based (5,4), aim throw to (6,3), ideally combine maintained whip control and mid-throw slam if legal. Single training whip only; no grant of second whip or unilateral slam. Beat1 A legally reaches (4,1), Effort1, unused carried +2 expires because not a check. Ra leverage 7 vs8 fails; Rho escape wins 23 vs8, Ruin banked; both precommitted adaptations trigger (Ra rebind, Rho slot4 step toward grid (6,2)). Beat2 A Angle 22 vs9 strong, paid throw preparation; Ra rebind 22 vs15 strong, then evades Rho strike 15 vs12. Beat3 A Opening Handoff Angle 20 vs6 strong with Spark settled +2 next check. Rho guard fallback, no attack against Aero; no Ra protective trigger. Beat4 Ra paid controlled-arm balance disruption receives **+2 from Opening Handoff**, 18 vs12 margin+6 strong. With same exact dice/Fate/conditions without pair benefit, 16 vs12 margin+4 qualified. This is the first interactive paired effect that changed outcome band; target off-balance qualitatively but not universally immobilized, no unapproved mechanical penalty. Rho executes independent adapted 5-ft step (5,1)→(6,2), remains 10ft from Ra so preserves whip tether. A now 10ft from Rho; no incoming attack at A, no valid Reactive Throw; previously paid Angle no longer grants reach. Slot5 paid active throw only if current requirements, invalid; no Resolve spend or roll, no combined slam, no invented movement/interrupt. Ra guard, Rho guard because no further legal step increased separation without violating tether. Cap maximum three hands; hand back once to Rassira, do not roll or choose her ordinary initiative action. The battlefield and whip link survive. A's unused Set Up check modifier expires at close. No unsupported new stance, extra control, or auto strike.

## 5. Results and conclusions

| Actor | Start HP → final | Start E → final | Hand1 E cost | Hand2 E cost | Hand3 E cost | Final bank |
|---|---|---|---:|---:|---:|---:|
| Aero | 23→23 | 22→7 | 7 | 5 | 3 | Resolve1, FP3 |
| Rassira | 20→15 | 22→9 | 2 | 6 | 5 | Resolve3 |
| Rhowarr | 32→32 | 24→5 | 7 | 8 | 4 | GM Ruin3 |

40 unique actual RNG receipts (12+16+12); all 40 reproduced die faces using the stored seed, Mulberry32 and receipt-specific draw order. Separate from production RNG, no statistical quality guarantee, no server runtime execution. Control replay and 2,400-case enumeration are separate fixed/analytic checks, not counted in 40. Final coordinates A(4,1), Ra(5,0), H(6,2); all standing, no torso hold, one Ra→Rho arm tether at 10ft, active ordinary initiative **Rassira**, no ordinary action/refresh taken by GM. No zero-Endurance case occurred.

- Linked Footwork valid twice but no realized saving (faces1 and2); controlled replay with face3 would save 1. Shared budget may feel overly punitive if it fires with no realized numeric change. Compare cap/selection rules without leaking future RNG.
- Opening Handoff actual grade increase is a useful causal matched result **for that individual check**, not proof of global balance or automatic advantage to all attacks. The authored strong band needs tangible, bounded, explicit consequences; qualitative balance tag did not prohibit movement. Design question: whether strong balance disruption penalizes movement, affects its Effort, or creates a specific interruption opportunity; do not retroactively stop Rho's committed retreat.
- Rhowarr's independent adaptations and movement denied planned throw despite the pair's success. A paid angle is not a guarantee of future reach. Second active throw should be displayed distinctly from reactive; list trigger/reach/dependencies for cards and provide valid conditional alternatives at composition, not after fact. No free action for selecting unavailable card.
- Rho could strike while arm-bound; Aero pushed Rho into Rassira's melee envelope, giving Rho an actual counterattack. That is positioning and opponent agency, not a scripted punishment. Region-specific links matter. Test multiple simultaneous links and allowed counter-control, body sizes, leverage, item occupancy, two-whip equipment in future explicitly provisioned fixture.
- Three hands may close a window with existing active control; ordinary initiative and battlefield links survive. Reinforces owner-confirmed early termination rule. Need explicit production accounting for group entry, participant budgets, hand refresh, ongoing links/maintenance, reaction triggers such as reach exit, and outside interruption.
- Endurance consumption: A15, Ra13, H19; one HP hit (5 to Ra). Compared with prior two-on-one baseline, this fight involved different decisions and rolls and lasted longer; no causal comparison from final totals. Use paired fixed-face scenarios or common random streams for quantifying true pairwise benefits; random independent games for realism.
- Next architecture questions: unlock requirements and pair evidence separate from masteries/Tactics; compound cooperative technique contracts (initiator, receiver, timing, required links, geometry, movement/hazard, effort for both, check and band results, prevention/counter, control persistence, no free turns); reaction on reach exit and actual surprise; mandatory vs voluntary tie continuation; effect of exhaustion.
- Do not invent permanent unearned unlock or active throw when not legally feasible. All remaining candidate rules retain Authority 7.

## 6. Complete sandbox checkpoint and receipt appendix

The following is a machine-readable fixture transcript. Hand1/2 field names preserve original checkpoint conventions; Hand3 uses explicit dice arrays so exhaustion/Advantage can be represented. Some compact fields in Hand1 have actor order reversed for NPC-initiated contests; human-readable labels identify them. Each receipt contains actual seed and faces; no reconstructed missing random results. Skipped actions explicitly identified; state transitions summarized in preceding sections. The replay check validates only reproduced faces, not comprehensive rules or production crash recovery.

```json
{
  "hand1": {
    "fixture": "CW-SYNERGY-01",
    "hand": 1,
    "positions": {
      "Aero": [
        4,
        1
      ],
      "Rassira": [
        6,
        1
      ],
      "Rhowarr": [
        4,
        2
      ]
    },
    "hp": {
      "Aero": 23,
      "Rassira": 20,
      "Rhowarr": 32
    },
    "endurance": {
      "Aero": 15,
      "Rassira": 20,
      "Rhowarr": 17
    },
    "resolve": {
      "Aero": 2,
      "Rassira": 0
    },
    "gmRuin": 1,
    "links": [
      {
        "owner": "Rassira",
        "target": "Rhowarr",
        "type": "whip_control",
        "region": "selected_arm",
        "maxRange": 10
      },
      {
        "owner": "Rhowarr",
        "target": "Aero",
        "type": "one_arm_torso_hold",
        "region": "torso",
        "holdingRegion": "unbound_arm"
      }
    ],
    "synergyUsed": {
      "card": "Linked Footwork",
      "beat": 2,
      "receiver": "Rassira",
      "saved": 0
    },
    "receipts": [
      {
        "id": "CWS-H1-01-A-MOVE",
        "seed": 418918430,
        "action": "Aero attempted Linked Footwork without simultaneous partner Move; ordinary step",
        "from": [
          3,
          2
        ],
        "to": [
          4,
          1
        ],
        "effort": 4,
        "tier": "light",
        "cost": 1
      },
      {
        "id": "CWS-H1-02-RA-BIND",
        "seed": 1163020099,
        "action": "Rassira Whip Bind vs Rhowarr advanced Slot 3 Evasive Defense",
        "a": 11,
        "b": 5,
        "f": 1,
        "n": -1,
        "at": 14,
        "bt": 9,
        "margin": 5,
        "band": "strong_success",
        "ae": 2,
        "be": 2,
        "raCost": 1,
        "rhoCost": 0,
        "symbol": "Ruin"
      },
      {
        "id": "CWS-H1-03-RHO-GUARD",
        "seed": 2931471292,
        "action": "hold position, guard fallback",
        "tier": "conservation",
        "effort": 4,
        "cost": 1
      },
      {
        "id": "CWS-H1-04-A-MOVE",
        "seed": 1258291388,
        "action": "Step toward Rassira, explicitly coordinated intent",
        "from": [
          4,
          1
        ],
        "to": [
          5,
          1
        ],
        "effort": 3,
        "tier": "light",
        "cost": 1
      },
      {
        "id": "CWS-H1-05-RA-LINKED-MOVE",
        "seed": 2180437213,
        "action": "Matching Linked Footwork; preferred(5,1) occupied, precommitted fallback (5,2); tether remains in reach",
        "from": [
          6,
          2
        ],
        "to": [
          5,
          2
        ],
        "effort": 1,
        "baseTier": "light",
        "tier": "conservation",
        "baseCost": 0,
        "cost": 0
      },
      {
        "id": "CWS-H1-06-RHO-GRAPPLE",
        "seed": 3701637470,
        "action": "Rhowarr one-free-arm grapple opposed by Aero Acrobatics",
        "a": 8,
        "b": 6,
        "f": 4,
        "n": 1,
        "at": 13,
        "bt": 10,
        "margin": 3,
        "band": "qualified_success",
        "ae": 1,
        "be": 1,
        "rhoCost": 0,
        "aeroCost": 0,
        "symbol": "Spark"
      },
      {
        "id": "CWS-H1-07-A-ANGLE",
        "seed": 1417215068,
        "action": "Aero Angle: establish leverage within existing one-arm torso hold; Opening Handoff attempted but shared benefit already used",
        "a": 6,
        "b": 4,
        "f": 3,
        "n": -1,
        "at": 10,
        "bt": 9,
        "m": 1,
        "band": "qualified_success",
        "ae": 2,
        "be": 3,
        "aeroCost": 0,
        "rhoCost": 1,
        "symbol": "Strain"
      },
      {
        "id": "CWS-H1-08-RA-GUARD",
        "seed": 2828521411,
        "action": "Guard fallback: pull cannot obtain clear closer destination with Rhowarr already adjacent and Rassira occupying closest square; retain arm link",
        "effort": 3,
        "tier": "conservation",
        "cost": 0
      },
      {
        "id": "CWS-H1-09-A-REACTIVE-THROW",
        "seed": 3676589478,
        "action": "Aero Reactive Throw against Rhowarr's committed torso-hold shove",
        "a": 18,
        "b": 14,
        "f": null,
        "n": 0,
        "at": 19,
        "bt": 19,
        "m": 0,
        "band": "tie",
        "ae": 3,
        "be": 4,
        "aeroCost": 3,
        "rhoCost": 3,
        "symbol": null
      },
      {
        "id": "CWS-H1-10-TIE-CONT",
        "seed": 744922341,
        "action": "CoW tie continuation: same committed throw vs shove, no second card or fresh Effort die; bilateral E1 already paid",
        "a": 6,
        "b": 10,
        "f": 6,
        "n": 1,
        "at": 10,
        "bt": 15,
        "m": -5,
        "band": "qualified_failure",
        "symbol": "Resolve",
        "additionalEnduranceEach": 1
      },
      {
        "id": "CWS-H1-11-RA-DISENGAGE",
        "seed": 2430743507,
        "action": "Move toward safe spacing while preserving whip link",
        "from": [
          5,
          2
        ],
        "to": [
          6,
          1
        ],
        "effort": 3,
        "tier": "light",
        "cost": 1
      },
      {
        "id": "CWS-H1-12-RHO-TAG",
        "seed": 1335091389,
        "action": "Rhowarr controlled ordinary unarmed lower-limb tag vs Aero's ordinary standing resistance within torso hold; no new movement or escape",
        "a": 12,
        "b": 16,
        "f": 6,
        "n": 1,
        "at": 15,
        "bt": 20,
        "m": -5,
        "band": "qualified_failure",
        "ae": 3,
        "be": 4,
        "rhoCost": 1,
        "aeroCost": 1,
        "symbol": "Resolve",
        "damageDice": [],
        "damage": 0
      }
    ],
    "focus": {
      "Rhowarr": "Aero"
    },
    "cards": {
      "Aero": [
        "Linked Footwork",
        "Step toward Rassira",
        "Opening Handoff",
        "Reactive Throw",
        "Protective Assistance"
      ],
      "Rassira": [
        "Whip Bind",
        "Linked Footwork if compatible",
        "Pull if linked else angle/guard",
        "Protective Handoff",
        "Disengage"
      ],
      "Rhowarr": [
        "Angle step",
        "Grapple Aero",
        "Reserved defense",
        "Shove if linked else strike/close",
        "Reset or strike"
      ]
    },
    "rhoReactionConsumed": true,
    "slot1": {
      "Aero": "unmatched; ordinary movement",
      "Rassira": "strong bind; arm link",
      "Rhowarr": "outside-whip step invalid due active tether; guard fallback"
    },
    "slot2": {
      "Aero": "matched movement under conditional intent; paid own slot",
      "Rassira": "matched move and effort tier reduction; tether preserved",
      "Rhowarr": "free-arm grapple Aero; valid reach5; no eligible pre-hit Ra protective interruption after completed movement/no legal pull destination, Aero throw Angle not established"
    },
    "sparkSettlement": {
      "from": "CWS-H1-06-RHO-GRAPPLE",
      "symbol": "Spark",
      "spend": "Set Up: +2 on Aero's next relevant Angle contest within the hold",
      "used": true
    },
    "throwLeverage": false,
    "strainSettlement": {
      "from": "CWS-H1-07-A-ANGLE",
      "symbol": "Strain",
      "spend": "Telegraphed: -2 on the next relevant Aero throw contest",
      "used": true
    },
    "aeroThrowConsumed": true,
    "postures": {
      "Aero": "standing",
      "Rassira": "standing",
      "Rhowarr": "standing"
    },
    "slot4Continuation": {
      "id": "CWS-H1-10-TIE-CONT",
      "seed": 744922341,
      "action": "CoW tie continuation: same committed throw vs shove, no second card or fresh Effort die; bilateral E1 already paid",
      "a": 6,
      "b": 10,
      "f": 6,
      "n": 1,
      "at": 10,
      "bt": 15,
      "m": -5,
      "band": "qualified_failure",
      "symbol": "Resolve",
      "additionalEnduranceEach": 1
    },
    "slot5": {
      "Aero": "Protective Assistance untriggered: Rho attacks Aero, not Rassira",
      "Rassira": "move into safe spacing (6,1); 10ft tether preserved",
      "Rhowarr": "controlled unarmed tag fails; no damage"
    },
    "final": {
      "windowActive": true,
      "currentHand": 1,
      "nextHand": 2,
      "ordinaryInitiativeRefreshed": false,
      "postures": {
        "Aero": "standing",
        "Rassira": "standing",
        "Rhowarr": "standing"
      },
      "positions": {
        "Aero": [
          4,
          1
        ],
        "Rassira": [
          6,
          1
        ],
        "Rhowarr": [
          4,
          2
        ]
      },
      "links": [
        {
          "owner": "Rassira",
          "target": "Rhowarr",
          "type": "whip_control",
          "region": "selected_arm",
          "maxRange": 10
        },
        {
          "owner": "Rhowarr",
          "target": "Aero",
          "type": "one_arm_torso_hold",
          "region": "torso",
          "holdingRegion": "unbound_arm"
        }
      ],
      "hp": {
        "Aero": 23,
        "Rassira": 20,
        "Rhowarr": 32
      },
      "endurance": {
        "Aero": 15,
        "Rassira": 20,
        "Rhowarr": 17
      },
      "resolve": {
        "Aero": 2,
        "Rassira": 0
      },
      "gmRuin": 1,
      "synergyBenefitConsumed": {
        "card": "Linked Footwork",
        "beat": 2,
        "receiver": "Rassira",
        "saved": 0
      },
      "liveCampaignChanged": false
    },
    "fateSummary": {
      "Aero": {
        "Resolve": 2,
        "Spark": 1,
        "Strain": 1
      },
      "Rassira": {
        "Ruin": 1
      },
      "Rhowarr": "NPC Fate disabled in matched fixture"
    },
    "assumptions": [
      "Aero's broad conditional synergy intent and explicitly partner-directed slot2 movement matches Rassira's independently committed Linked Footwork; no retroactive Slot1 match.",
      "One shared benefit consumed on valid activation even if same d4 face yields identical actual cost.",
      "Reactive throw may use successfully established angle inside one-arm torso hold; no extra escape or free attack.",
      "Tie continuation resolves original throw vs shove without new card or fresh action-effort rolls; +1 bilateral Endurance, applicable Fate, prior next-roll Strain expired.",
      "Rassira's precommitted protective response required a threatened paid transition/recovery; movement completed before declaration, no clear legal closer pull destination, no new control effect. Existing whip link not automatically whole-body restriction.",
      "Rhowarr's controlled unarmed tag uses free lower limb; held Aero ordinary resistance not a free movement/Reaction.",
      "Maintaining whip link and one-arm torso hold does not incur automatic upkeep in this fixture; no permanent rule."
    ]
  },
  "hand2": {
    "fixture": "CW-SYNERGY-01",
    "hand": 2,
    "positions": {
      "Aero": [
        3,
        2
      ],
      "Rassira": [
        5,
        0
      ],
      "Rhowarr": [
        5,
        1
      ]
    },
    "hp": {
      "Aero": 23,
      "Rassira": 15,
      "Rhowarr": 32
    },
    "endurance": {
      "Aero": 10,
      "Rassira": 14,
      "Rhowarr": 9
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 3
    },
    "gmRuin": 2,
    "links": [
      {
        "owner": "Rassira",
        "target": "Rhowarr",
        "type": "whip_control",
        "region": "selected_arm",
        "maxRange": 10
      }
    ],
    "postures": {
      "Aero": "standing",
      "Rassira": "standing",
      "Rhowarr": "standing"
    },
    "synergyUsed": {
      "card": "Linked Footwork",
      "beat": 4,
      "receiver": "Rassira",
      "saved": 0,
      "matched": "Aero reposition with expressed cooperative intention; Rassira precommitted compatible movement, actual clear endpoints"
    },
    "receipts": [
      {
        "id": "CWS-H2-01",
        "seed": 1327465742,
        "action": "Beat1 — Grappling Reversal vs Rhowarr torso hold",
        "party": "Aero",
        "partyDice": [
          11
        ],
        "p": 11,
        "n": 12,
        "f": 2,
        "nudge": 1,
        "partyBaseMod": 3,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 15,
        "enemy": 17,
        "m": -2,
        "band": "qualified_failure",
        "symbol": "Spark",
        "partyTier": "moderate",
        "enemyTier": "light",
        "pe": 1,
        "ne": 3,
        "partyCost": 0,
        "enemyCost": 1,
        "bilateralTieCost": 0,
        "settlement": "Set Up +2 next eligible check"
      },
      {
        "id": "CWS-H2-02",
        "seed": 1438533215,
        "action": "Beat1 — Whip-leverage Angle using existing arm control",
        "party": "Rassira",
        "partyDice": [
          15
        ],
        "p": 15,
        "n": 6,
        "f": 6,
        "nudge": 1,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 20,
        "enemy": 11,
        "m": 9,
        "band": "strong_success",
        "symbol": "Resolve",
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 1,
        "ne": 1,
        "partyCost": 0,
        "enemyCost": 0,
        "bilateralTieCost": 0,
        "settlement": "player bank"
      },
      {
        "id": "CWS-H2-03",
        "seed": 2610842584,
        "action": "Beat1 — Rhowarr attempts to break whip control; Rassira resists",
        "party": "Rassira",
        "partyDice": [
          5
        ],
        "p": 5,
        "n": 7,
        "f": 6,
        "nudge": 1,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 10,
        "enemy": 12,
        "m": -2,
        "band": "qualified_failure",
        "symbol": "Resolve",
        "partyTier": "light",
        "enemyTier": "moderate",
        "pe": 2,
        "ne": 2,
        "partyCost": 0,
        "enemyCost": 1,
        "bilateralTieCost": 0,
        "settlement": "player bank"
      },
      {
        "id": "CWS-H2-04",
        "seed": 1739401443,
        "action": "Beat2 — Present Opening for Rassira within the torso hold",
        "party": "Aero",
        "partyDice": [
          7
        ],
        "p": 7,
        "n": 15,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 3,
        "enemyBaseMod": 5,
        "minorMod": 2,
        "bonus": 0,
        "total": 12,
        "enemy": 20,
        "m": -8,
        "band": "strong_failure",
        "symbol": null,
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 1,
        "ne": 2,
        "partyCost": 0,
        "enemyCost": 0,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H2-05",
        "seed": 456575796,
        "action": "Beat2 — Adaptive whip-control reacquisition",
        "party": "Rassira",
        "partyDice": [
          9
        ],
        "p": 9,
        "n": 5,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 4,
        "enemyBaseMod": 4,
        "minorMod": 0,
        "bonus": 0,
        "total": 13,
        "enemy": 9,
        "m": 4,
        "band": "qualified_success",
        "symbol": null,
        "partyTier": "moderate",
        "enemyTier": "light",
        "pe": 3,
        "ne": 4,
        "partyCost": 2,
        "enemyCost": 1,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H2-06",
        "seed": 704026203,
        "action": "Beat2 — Reserved brace expires without a qualifying force-movement attempt; guard fallback",
        "actor": "Rhowarr",
        "tier": "conservation",
        "effort": 2,
        "cost": 0
      },
      {
        "id": "CWS-H2-07",
        "seed": 522049362,
        "action": "Beat3 — Break Grip against selected torso hold",
        "party": "Aero",
        "partyDice": [
          19
        ],
        "p": 19,
        "n": 2,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 3,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 22,
        "enemy": 7,
        "m": 15,
        "band": "strong_success",
        "symbol": null,
        "partyTier": "moderate",
        "enemyTier": "light",
        "pe": 2,
        "ne": 2,
        "partyCost": 1,
        "enemyCost": 0,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H2-08",
        "seed": 1832716520,
        "action": "Beat3 — Throw invalid without torso link; guard fallback",
        "actor": "Rhowarr",
        "tier": "conservation",
        "effort": 4,
        "cost": 1
      },
      {
        "id": "CWS-H2-09",
        "seed": 679903673,
        "action": "Beat4 — No remaining torso hold; ordinary acrobatic reposition to opposite side of Rhowarr for intended shove",
        "actor": "Aero",
        "from": [
          4,
          1
        ],
        "to": [
          3,
          2
        ],
        "tier": "light",
        "effort": 4,
        "cost": 1
      },
      {
        "id": "CWS-H2-10",
        "seed": 1302476466,
        "action": "Beat4 — Linked Footwork with Aero: legal distinct coordinated step preserving whip range",
        "actor": "Rassira",
        "from": [
          6,
          1
        ],
        "to": [
          5,
          0
        ],
        "tier": "conservation",
        "effort": 2,
        "cost": 0,
        "baseTier": "light",
        "baseCost": 0
      },
      {
        "id": "CWS-H2-11",
        "seed": 2176465580,
        "action": "Beat4 — Rhowarr fallback breaks hostile whip link; opposed resistance",
        "party": "Rassira",
        "partyDice": [
          20
        ],
        "p": 20,
        "n": 9,
        "f": 3,
        "nudge": -1,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 24,
        "enemy": 14,
        "m": 10,
        "band": "strong_success",
        "symbol": "Strain",
        "partyTier": "light",
        "enemyTier": "moderate",
        "pe": 4,
        "ne": 1,
        "partyCost": 1,
        "enemyCost": 0,
        "bilateralTieCost": 0,
        "settlement": "Telegraphed -2 next eligible check"
      },
      {
        "id": "CWS-H2-12",
        "seed": 79969023,
        "action": "Beat5 — Resolve-assisted ordinary shove toward Rassira",
        "party": "Aero",
        "partyDice": [
          10,
          3
        ],
        "p": 10,
        "n": 2,
        "f": 4,
        "nudge": 1,
        "partyBaseMod": -1,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 10,
        "enemy": 7,
        "m": 3,
        "band": "qualified_success",
        "symbol": "Spark",
        "partyTier": "moderate",
        "enemyTier": "light",
        "pe": 4,
        "ne": 4,
        "partyCost": 3,
        "enemyCost": 1,
        "bilateralTieCost": 0,
        "settlement": "Set Up +2 next eligible check"
      },
      {
        "id": "CWS-H2-13",
        "seed": 1475790602,
        "action": "Beat5 — Whip pressure Angle against existing bound arm",
        "party": "Rassira",
        "partyDice": [
          16
        ],
        "p": 16,
        "n": 8,
        "f": 6,
        "nudge": 1,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": -2,
        "bonus": 0,
        "total": 19,
        "enemy": 13,
        "m": 6,
        "band": "strong_success",
        "symbol": "Resolve",
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 4,
        "ne": 3,
        "partyCost": 1,
        "enemyCost": 1,
        "bilateralTieCost": 0,
        "settlement": "player bank"
      },
      {
        "id": "CWS-H2-14",
        "seed": 3539626884,
        "action": "Beat5 — Rhowarr controlled unarmed strike vs Rassira ordinary resistance",
        "party": "Rassira",
        "partyDice": [
          6
        ],
        "p": 6,
        "n": 4,
        "f": 5,
        "nudge": -1,
        "partyBaseMod": 2,
        "enemyBaseMod": 3,
        "minorMod": 0,
        "bonus": 0,
        "total": 7,
        "enemy": 7,
        "m": 0,
        "band": "tie",
        "symbol": "Strain",
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 3,
        "ne": 4,
        "partyCost": 1,
        "enemyCost": 1,
        "bilateralTieCost": 1,
        "settlement": "Telegraphed -2 next eligible check"
      },
      {
        "id": "CWS-H2-15",
        "seed": 440296120,
        "action": "Beat5 — Rhowarr controlled unarmed strike vs Rassira ordinary resistance — tie continuation",
        "party": "Rassira",
        "partyDice": [
          1
        ],
        "p": 1,
        "n": 16,
        "f": 1,
        "nudge": -1,
        "partyBaseMod": 2,
        "enemyBaseMod": 3,
        "minorMod": -2,
        "bonus": 0,
        "total": 1,
        "enemy": 19,
        "m": -18,
        "band": "strong_failure",
        "symbol": "Ruin",
        "partyTier": "light",
        "enemyTier": "light",
        "pe": null,
        "ne": null,
        "partyCost": 0,
        "enemyCost": 0,
        "bilateralTieCost": 0,
        "settlement": "GM bank"
      },
      {
        "id": "CWS-H2-16",
        "seed": 2496834247,
        "action": "Rhowarr training strike damage",
        "dice": [
          2
        ],
        "modifier": 3,
        "damage": 5
      }
    ],
    "cards": {
      "Aero": [
        "Grappling Reversal",
        "Present Opening for Rassira",
        "Break Grip",
        "Acrobatic Escape",
        "Resolve-assisted shove (conditional)"
      ],
      "Rassira": [
        "Whip leverage Angle",
        "Whip-control reacquisition",
        "Protective reaction",
        "Move",
        "Angle / whip attack"
      ],
      "Rhowarr": [
        "Break whip control",
        "Brace/Guard",
        "Throw Aero",
        "Move/escape whip",
        "Unarmed strike"
      ]
    },
    "assumptions": [
      "This is an isolated playtest with predeclared pilot rules, not canonical runtime.",
      "Aero reversal opposed Acrobatics+3 vs Athletics+5 while torso held. Qualified success breaks selected hold; strong additionally allows legal positional exchange if it preserves the other link. Angle contested against relevant defense, +2 Handoff applies only to an actual compatible Rassira follow-up this or next beat, no duplicate modifier.",
      "Break Grip checks selected hostile grip in reach; if none, no phantom check. Escape checks an actual hold, otherwise a legal ordinary one-square disengage; no free move after failed held escape.",
      "Slot 5 Resolve spend: proposed test-only spend 1 Resolve to grant Advantage on a paid, legal ordinary shove contest, still pay Effort; only if standing, close range, physical ability and a clear destination 5ft closer to Rassira. Does not automatically move or break unrelated hold. No spend if ineligible. This is a candidate self-check extension to the prior support spend menu, not an established rule.",
      "Defensive ordinary resistance remains part of the opposed action, not an extra card. Tie bilateral E1 and continuation as previous hand, no new card or fresh action Effort; Fate separately applicable. No NPC Fate as in baseline."
    ],
    "adaptations": {
      "Rassira": "Replace pull with reacquire if lost at beat1 close",
      "Rhowarr": "If arm still controlled at beat1 close swap slots3 and4"
    },
    "pending": {
      "Aero": 2
    },
    "raOpening": {
      "beat": 1,
      "target": "Rhowarr",
      "expires": 2,
      "invalidated": "whip control was broken before Aero could exploit the tether-dependent line"
    },
    "raAdapted": true,
    "beat": 5,
    "skipped": [
      {
        "action": "Rassira reserved Protective Handoff",
        "reason": "no imminent valid threat/transition trigger"
      }
    ],
    "aeroMovedBeat4": true,
    "resolveSpend": {
      "amount": 1,
      "source": "player conditional authorization",
      "effect": "test-only Advantage on paid shove",
      "destination": [
        5,
        1
      ],
      "modifier": "Athletics -1 (Aero action register; raw shove candidate, not DEX substitution)",
      "success": true,
      "result": "CWS-H2-12"
    },
    "raClosingOpening": {
      "beat": 5,
      "expires": "hand close",
      "effect": "actual pressure; no extra mechanical bonus since cap spent"
    },
    "final": {
      "windowActive": true,
      "currentHand": 2,
      "nextHand": 3,
      "ordinaryInitiativeRefreshed": false,
      "positions": {
        "Aero": [
          3,
          2
        ],
        "Rassira": [
          5,
          0
        ],
        "Rhowarr": [
          5,
          1
        ]
      },
      "hp": {
        "Aero": 23,
        "Rassira": 15,
        "Rhowarr": 32
      },
      "endurance": {
        "Aero": 10,
        "Rassira": 14,
        "Rhowarr": 9
      },
      "resolve": {
        "Aero": 1,
        "Rassira": 3
      },
      "gmRuin": 2,
      "links": [
        {
          "owner": "Rassira",
          "target": "Rhowarr",
          "type": "whip_control",
          "region": "selected_arm",
          "maxRange": 10
        }
      ],
      "postures": {
        "Aero": "standing",
        "Rassira": "standing",
        "Rhowarr": "standing"
      },
      "synergyBenefitConsumed": {
        "card": "Linked Footwork",
        "beat": 4,
        "receiver": "Rassira",
        "saved": 0,
        "matched": "Aero reposition with expressed cooperative intention; Rassira precommitted compatible movement, actual clear endpoints"
      },
      "settledModifier": {
        "Aero": {
          "value": 2,
          "source": "CWS-H2-12 Spark spent as Set Up",
          "expiry": "next eligible check during first beat of Hand 3; otherwise expires",
          "bankedSymbol": false
        }
      },
      "liveCampaignChanged": false
    },
    "notes": [
      "Opening Handoff from Rassira beat1 strong setup invalidated by break of tether before compatible follow-up; Aero beat2 setup failed, so no +2. Rassira reacquired independently.",
      "Beat3 Break Grip canceled Rho throw before dice; guard fallback effort paid, separate whip link preserved.",
      "Beat4 linked movement cap consumed with no numeric saving on d4=2.",
      "Beat5 Resolve spend is a proposed self-Advantage extension, confirmed intended spend, did not itself force movement. Aero chose raw Strength/Athletics -1 rather than unapproved DEX substitution; source action register standard shove blocked pending a formal formula. Legal diagonal 5ft push after success. First d20 already highest in pair, so holding enemy/Fate faces fixed Advantage did not change result.",
      "The successful shove made Rassira newly adjacent to Rhowarr. Independent Rho commitment targeted Rassira if reachable; he struck with free limb while bound arm remained controlled. Tie cost both one Endurance; separate continuation natural 1 + negative Fate gave Ruin and failed, damage d4+3.",
      "Aero last Spark was resolved immediately into a scoped Set Up modifier; it is not a banked Spark. No new hand or turn until user commits."
    ]
  },
  "hand3": {
    "fixture": "CW-SYNERGY-01",
    "hand": 3,
    "positions": {
      "Aero": [
        4,
        1
      ],
      "Rassira": [
        5,
        0
      ],
      "Rhowarr": [
        6,
        2
      ]
    },
    "hp": {
      "Aero": 23,
      "Rassira": 15,
      "Rhowarr": 32
    },
    "endurance": {
      "Aero": 7,
      "Rassira": 9,
      "Rhowarr": 5
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 3
    },
    "gmRuin": 3,
    "links": [
      {
        "owner": "Rassira",
        "target": "Rhowarr",
        "type": "whip_control",
        "region": "selected_arm",
        "maxRange": 10
      }
    ],
    "postures": {
      "Aero": "standing",
      "Rassira": "standing",
      "Rhowarr": "standing"
    },
    "synergyUsed": {
      "card": "Opening Handoff",
      "beat": 4,
      "receiver": "Rassira",
      "bonus": 2,
      "setup": "CWS-H3-07",
      "actual": {
        "receipt": "CWS-H3-09",
        "total": 18,
        "enemy": 12,
        "margin": 6,
        "band": "strong_success",
        "counterfactualMargin": 4,
        "naturalOverride": false
      }
    },
    "pending": {},
    "receipts": [
      {
        "id": "CWS-H3-01",
        "seed": 2159548535,
        "action": "Beat1 — Advance to requested flank coordinate (5,4) bottom-left; zero-based (4,1)",
        "actor": "Aero",
        "from": [
          3,
          2
        ],
        "to": [
          4,
          1
        ],
        "tier": "light",
        "effort": 3,
        "cost": 1
      },
      {
        "id": "CWS-H3-02",
        "seed": 440316420,
        "action": "Beat1 — Whip-controlled-arm leverage Angle",
        "party": "Rassira",
        "partyDice": [
          3
        ],
        "npcDice": [
          3
        ],
        "p": 3,
        "n": 3,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 7,
        "enemy": 8,
        "m": -1,
        "band": "qualified_failure",
        "symbol": null,
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 2,
        "ne": 1,
        "partyCost": 0,
        "enemyCost": 0,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H3-03",
        "seed": 3851159970,
        "action": "Beat1 — Rhowarr attempts escape of whip link; Rassira resists",
        "party": "Rassira",
        "partyDice": [
          5
        ],
        "npcDice": [
          18
        ],
        "p": 5,
        "n": 18,
        "f": 1,
        "nudge": -1,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 0,
        "total": 8,
        "enemy": 23,
        "m": -15,
        "band": "strong_failure",
        "symbol": "Ruin",
        "partyTier": "light",
        "enemyTier": "moderate",
        "pe": 2,
        "ne": 3,
        "partyCost": 0,
        "enemyCost": 2,
        "bilateralTieCost": 0,
        "settlement": "GM bank"
      },
      {
        "id": "CWS-H3-04",
        "seed": 2049437470,
        "action": "Beat2 — Establish flank and potential throw leverage",
        "party": "Aero",
        "partyDice": [
          19
        ],
        "npcDice": [
          5
        ],
        "p": 19,
        "n": 5,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 3,
        "enemyBaseMod": 4,
        "minorMod": 0,
        "bonus": 0,
        "total": 22,
        "enemy": 9,
        "m": 13,
        "band": "strong_success",
        "symbol": null,
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 3,
        "ne": 2,
        "partyCost": 1,
        "enemyCost": 0,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H3-05",
        "seed": 1107620280,
        "action": "Beat2 — Adapted whip-control reacquisition",
        "party": "Rassira",
        "partyDice": [
          18
        ],
        "npcDice": [
          11
        ],
        "p": 18,
        "n": 11,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 4,
        "enemyBaseMod": 4,
        "minorMod": 0,
        "bonus": 0,
        "total": 22,
        "enemy": 15,
        "m": 7,
        "band": "strong_success",
        "symbol": null,
        "partyTier": "moderate",
        "enemyTier": "light",
        "pe": 2,
        "ne": 1,
        "partyCost": 1,
        "enemyCost": 0,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H3-06",
        "seed": 1490580059,
        "action": "Beat2 — Rhowarr controlled unarmed strike at Rassira",
        "party": "Rassira",
        "partyDice": [
          13
        ],
        "npcDice": [
          9
        ],
        "p": 13,
        "n": 9,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 2,
        "enemyBaseMod": 3,
        "minorMod": 0,
        "bonus": 0,
        "total": 15,
        "enemy": 12,
        "m": 3,
        "band": "qualified_success",
        "symbol": null,
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 4,
        "ne": 4,
        "partyCost": 1,
        "enemyCost": 1,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H3-07",
        "seed": 3725070229,
        "action": "Beat3 — Opening Handoff setup: paid Angle to create usable line for Rassira",
        "party": "Aero",
        "partyDice": [
          16
        ],
        "npcDice": [
          2
        ],
        "p": 16,
        "n": 2,
        "f": 2,
        "nudge": 1,
        "partyBaseMod": 3,
        "enemyBaseMod": 4,
        "minorMod": 0,
        "bonus": 0,
        "total": 20,
        "enemy": 6,
        "m": 14,
        "band": "strong_success",
        "symbol": "Spark",
        "partyTier": "light",
        "enemyTier": "light",
        "pe": 3,
        "ne": 1,
        "partyCost": 1,
        "enemyCost": 0,
        "bilateralTieCost": 0,
        "settlement": "Set Up +2 next eligible check"
      },
      {
        "id": "CWS-H3-08",
        "seed": 1934352988,
        "action": "Beat3 — reserved defense unused (Angles not attacks); active guard fallback",
        "actor": "Rhowarr",
        "tier": "conservation",
        "effort": 3,
        "cost": 0
      },
      {
        "id": "CWS-H3-09",
        "seed": 2021078907,
        "action": "Beat4 — Paired controlled-arm balance disruption through actual tether",
        "party": "Rassira",
        "partyDice": [
          12
        ],
        "npcDice": [
          7
        ],
        "p": 12,
        "n": 7,
        "f": null,
        "nudge": 0,
        "partyBaseMod": 4,
        "enemyBaseMod": 5,
        "minorMod": 0,
        "bonus": 2,
        "total": 18,
        "enemy": 12,
        "m": 6,
        "band": "strong_success",
        "symbol": null,
        "partyTier": "moderate",
        "enemyTier": "light",
        "pe": 3,
        "ne": 3,
        "partyCost": 2,
        "enemyCost": 1,
        "bilateralTieCost": 0
      },
      {
        "id": "CWS-H3-10",
        "seed": 22255380,
        "action": "Beat4 — Precommitted adaptation: measured step to (6,2), tether remains in range",
        "actor": "Rhowarr",
        "from": [
          5,
          1
        ],
        "to": [
          6,
          2
        ],
        "tier": "light",
        "effort": 2,
        "cost": 0
      },
      {
        "id": "CWS-H3-11",
        "seed": 3947881116,
        "action": "Beat5 — Guard and preserve whip line",
        "actor": "Rassira",
        "tier": "conservation",
        "effort": 4,
        "cost": 1
      },
      {
        "id": "CWS-H3-12",
        "seed": 1335499093,
        "action": "Beat5 — Guard fallback; no legal further separation maintaining tether",
        "actor": "Rhowarr",
        "tier": "conservation",
        "effort": 2,
        "cost": 0
      }
    ],
    "skipped": [
      {
        "action": "Rassira protective response Slot3",
        "reason": "no actual attack against Aero in transition/recovery"
      },
      {
        "action": "Aero Slot4 Reactive Throw",
        "reason": "no actual incoming attack or forced movement against Aero; Rhowarr movement does not trigger this technique"
      },
      {
        "action": "Aero Slot5 Resolve-assisted active throw",
        "reason": "current throw leverage/reach/landing contract not satisfied; no spend or dice"
      }
    ],
    "cards": {
      "Aero": [
        "Advance toward Rhowarr",
        "Establish Flank",
        "Opening Handoff",
        "Reactive Throw",
        "Resolve-assisted active throw if eligible and reaction did not already throw"
      ],
      "Rassira": [
        "Whip control Angle",
        "Whip rebind",
        "Protective Reaction",
        "Control check or rebind",
        "Guard"
      ],
      "Rhowarr": [
        "Escape bound arm",
        "Strike Rassira or close",
        "Reserved Defense",
        "Step toward (6,2)",
        "Separation"
      ]
    },
    "assumptions": [
      "Player bottom-left one-based (5,4) maps to existing top-left zero-based (4,1), reachable from (3,2) in one diagonal; desired landing (6,3) maps to (5,2).",
      "Establish Flank: paid Angle contested Aero Acrobatics+3 vs ordinary defense+4; success while adjacent and actual flank/lever geometry creates throw preparation, not a free attack or movement; revalidate prepared orientation, target and reach before a throw. Opening Handoff separately contests actual setup; only matched partner followup within same/next beat can activate +2, once/shared.",
      "Reactive Throw slot4 requires actual committed attack/force against Aero after prepared angle; may advance only on valid trigger; if not triggered and user explicitly wanted an active throw, slot5 is a paid improvised active throw with one Resolve for Advantage, as test-only extension. Requires standing, adjacent, free relevant limbs, successful angle, own legal grip OR currently compatible ally control link plus an eligible position to establish leverage as part of opposed compound throw. Not a free grip or automatic success; no spend if invalid. Active throw uses Acrobatics+3 vs Athletics+5 as leverage technique candidate, Heavy effort/Light resistance; success can lower safely in legal landing square of range5ft from Rho, preserve other link only if legal, no damage in controlled sparring; failure no displacement; no implicit second attack.",
      "One whip in fixture only. Mid-throw paired slam requires separately committed legal compatible action/trigger and an authorized outcome; no invented second whip, automatically amplified damage, or out-of-turn attack. If partner followup legal only actual effect; ordinary held-arm link maintained on throw only if compatible with posture and range.",
      "At 0 Endurance, subsequent physical checks have Disadvantage; no underflow. Roll per receipt with random 32-bit seed + Mulberry32, party Fate only, natural overrides and bilateral ties as prior. Spark/Strain settle immediately to temporary next eligible check; carried Hand2 Spark expires after first beat if unused. No GM Ruin spends this hand."
    ],
    "adaptations": {
      "Ra": "If whip link lost after beat1 replace slot2 with rebind",
      "Rho": "If whip link lost after beat1 replace slot4 with separation toward (6,2)"
    },
    "raAdapted": true,
    "rhoAdapted": true,
    "carriedSparkExpired": true,
    "beat": 5,
    "throwPrep": {
      "actor": "Aero",
      "target": "Rhowarr",
      "at": [
        5,
        1
      ],
      "source": "CWS-H3-04"
    },
    "aOpening": {
      "beat": 3,
      "expires": 4,
      "target": "Rhowarr",
      "setup": "CWS-H3-07",
      "requires": "actual compatible controlled-arm check or whip followup"
    },
    "rhoDefenseExpired": true,
    "balanceDisrupted": {
      "target": "Rhowarr",
      "beat": 4,
      "expires": "hand close",
      "meaning": "qualitative loss of balance, not whole body pin or automatic movement prohibition"
    },
    "throwPrepInvalidated": "Rhowarr moved out of reach; prior prepared flank geometry no longer holds",
    "resolvePreserved": true,
    "final": {
      "windowActive": false,
      "closeReason": "three-hand maximum; active whip control survives into ordinary combat",
      "activeInitiative": "Rassira",
      "ordinaryInitiativeRefreshed": false,
      "positions": {
        "Aero": [
          4,
          1
        ],
        "Rassira": [
          5,
          0
        ],
        "Rhowarr": [
          6,
          2
        ]
      },
      "postures": {
        "Aero": "standing",
        "Rassira": "standing",
        "Rhowarr": "standing"
      },
      "links": [
        {
          "owner": "Rassira",
          "target": "Rhowarr",
          "type": "whip_control",
          "region": "selected_arm",
          "maxRange": 10
        }
      ],
      "hp": {
        "Aero": 23,
        "Rassira": 15,
        "Rhowarr": 32
      },
      "endurance": {
        "Aero": 7,
        "Rassira": 9,
        "Rhowarr": 5
      },
      "resolve": {
        "Aero": 1,
        "Rassira": 3
      },
      "gmRuin": 3,
      "synergyBenefitConsumed": {
        "card": "Opening Handoff",
        "beat": 4,
        "receiver": "Rassira",
        "bonus": 2,
        "setup": "CWS-H3-07",
        "actual": {
          "receipt": "CWS-H3-09",
          "total": 18,
          "enemy": 12,
          "margin": 6,
          "band": "strong_success",
          "counterfactualMargin": 4,
          "naturalOverride": false
        }
      },
      "settledModifierExpired": {
        "Aero": 2
      },
      "liveCampaignChanged": false,
      "expiredModifierExplanation": "Aero's Slot3 Spark settled to +2 on next eligible check; neither throw executed before hand close, so modifier expires. Resolve stays 1."
    }
  }
}
```

Replay verification summary: 40/40 matching receipt streams; 0 mismatches. Unique receipt IDs: 40/40.
