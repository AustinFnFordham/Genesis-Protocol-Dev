# Genesis Protocol — Contest of Wills: Aero vs. Rhowarr playtest recap

**Date:** 2026-12-27 (America/New_York)  
**Status:** noncanonical, disposable chat sandbox; design evidence only (Authority Level 7 / draft lane).  
**Scope:** initial tactical sparring and five-card pilot, followed by three flexible five-card rounds and normal initiative handback to Rassira.  
**Baseline:** [Contest of Wills card pilot at 98c487f](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/98c487f2dd1b11985985b8e9c474227faa517706/docs/design-proposals/contest-of-wills-card-pilot.md). Related [Dec 26 design recap at 8151730](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/81517302411f99e18729c2e6a449785d04bad31f/docs/design-proposals/genesis-design-recap-2026-12-26.md).  
**Source:** Austin's Combat System Decisions conversation (Dec 26–27), the independent Rhowarr pilot agent's recovered original commitments, earlier assistant adjudication excerpts, and surviving Round 3 start/dice/closure receipts. This is an archival reconstruction, **not a complete machine replay**: earlier receipts are not all recoverable as raw objects, and three retrieved numerical summaries conflict. Those gaps are identified, not filled in or rerolled. The final Round 3 receipts are included verbatim below. No production code, canonical registry, progression, campaign, or deployment changes authorized.

## 1. Executive assessment

The exercise demonstrated a promising *decision loop*, not statistical balance or runtime correctness. A human-directed Aero selected defensive/creative combinations; an independently directed Rhowarr committed legal conditional intentions before resolution. Rhowarr did not automatically bite at a repeated setup or script his answer to Aero. He established control once, tried to convert it into a throw, shifted toward striking when the throw failed, then withdrew at low HP. Aero traded damage opportunities for defense and recovery as his Endurance fell. The engagement ended because of meaningful separation, not because an arbitrary card count forced another exchange.

The five-slot flexible allocation made a substantial difference: it permitted two attacks and multiple reactions, or **zero attacks and three conditional reactions plus two recovery moves**. A reaction is not guaranteed to fire; an obstructed move fails legality; a learned/eligible compound may have multiple beats or require multiple slots, but its authored cost and each actual check must be visible. Neither the last hand nor the unused slots created recovery or free momentum. The next actor regained initiative with the actual battlefield intact.

The important shortcomings: large potential action compression (15 slots per participant over three hands, more sub-beats for compounds), ambiguous timing of simultaneous and advanced reactions, incomplete tie handling validation, fatigue/recovery and damage formulas uncalibrated, unresolved third-party interference, incomplete immutable historical receipt export, and no production deterministic RNG verification. No measured player decision times, matched repeat-opener bite/no-bite analysis, or controlled population simulation were performed. Do not call the model balanced or implemented on this evidence.

## 2. Authority and experimental rule evolution

| Item | Status / tested interpretation |
|---|---|
| Initial docs-only baseline | Legal hand (not random draw), two offense opportunities, one Angle, one reserved triggered response in one initiative window, at most one adaptation after first resolved beat. Remains prior documented comparison baseline. |
| Flexible five slots | Austin explicitly changed the trial: distribute five slots across Attack, Move, React, Angle in any mix/order, even all one category. No artificial category cap. Never imply five free attacks in addition to ordinary tactical economy. |
| Three hands | Austin requested three full hands followed by Rassira's initiative, not three actions within one hand. Start each fresh hand only when still engaged. Carry HP, Endurance, position, control, banks and still-valid effects across hands. Stop early on meaningful separation, incapacity or valid interrupt. |
| Submission | For this chat pilot, submission of a full hand explicitly authorized eligible stochastic beats without requesting each roll again. Production Submit/Roll authorization and durable transaction semantics remain unchanged; resolve adapter contract before implementation. |
| Resolution | Pair corresponding card slots (A1 × R1, A2 × R2, etc.) and resolve actual triggers as they arise. A later reserved reaction can advance on an eligible commitment; spend original slot once. Do not manufacture a trigger, attack, return, or defense. |
| Compounds | Jab + Cross / Palm Strike + Foot Sweep / Jab + Hook were pilot compounds within one offense slot, but each actual constituent had its own legal check/Effort. Throw involving repositioning can require React or Attack plus Angle. This slot/beat distinction needs explicit technique-profile authority, not automatic permission to concatenate arbitrary moves. |
| Active vs reserved defense | Specialized response requires qualifying trigger and slot. Ordinary resistance to an opposed action remains available even without a specialized React, with its applicable cost. Timing and limits are unfinalized. |
| Ties | Existing adopted CoW policy: both incur consequence and contest again if still eligible. Austin proposed secondary CoW on cross vs grapple tie deciding who may advance an existing eligible response. No new slot or automatic reaction. Pilot bilateral +1 Endurance per fighter on tie; subsequent check must be authorized and bounded. Not an observed tie acceptance test. |
| Adaptation | One eligible change after first resolved beat; no refund, time travel, or newly unlocked ability. Rhowarr declared explicit conditions in early plans; later plans did not elect adaptation. |
| Tempo | Qualitative rhythm/control, distinct from Endurance and the Crucible tally; no quantified Tempo modifier, extra budget or deciding number of rounds was adopted here. |
| Fate | d20 triggers provisional Fate on faces 1,5,6,10,11,15,16,20 (40%); d6 faces 1 Ruin, 2 Spark, 3 Strain, 4 Spark, 5 Strain, 6 Resolve. Normal positive/negative face nudges objective check +1/-1 first; narrative consequence follows. Natural 1/20 determine objective auto failure/success even with modifiers, except simultaneous same critical face is tie in pilot opposed resolver. Austin explicitly corrected nat1 + positive Fate to **one Spark**, not Resolve; nat1 + negative => Ruin; nat20 + positive => Resolve; nat20 + negative => Strain. No bank inflation on a silver lining. Rhowarr/ordinary droid Fate not rolled in this fixture; NPC parity remains open. |
| Symbols | Spark/Strain settle during adjudication; Resolve held by player, Ruin held by GM. Set Up +2 and Telegraphed −2 one eligible check used as pilot examples; no unowned bank expenditure. Resolve cap 5 and possible conversion option under discussion, not implemented; GM cap/expiration/risk reward/consequence balance and momentum tally not resolved. |
| Progression | A meaningful execution/failure may be evidence for independent technique mastery and eventual learned Tactics; no unlock/XP grant, auto cost reduction or acquisition during this fight. Class is starting path, not capability fence. Pairwise Combat Synergy remains distinct from personal mastery. |

### Fixture mechanics (not canon)

- Aero: ordinary offensive strikes +5, Acrobatics/defensive movement +3, pressured breathing recovery Will/Wisdom +2. Rhowarr: STR 17, Athletics +5, generic unarmed offense +3, ordinary defensive Acrobatics/guard +4; specific technique/role may use different modifier (recoveries and throw reports require profile audit). Aero max HP 23, Endurance 22; Rhowarr max HP 32, Endurance 24; Rassira Endurance 22. Aero AC 13 in droid test; Force Points 3 at close of trial. Rhowarr is **Trandoshan**, not Wookiee.
- Provisional opposed bands: ≤−6 strong failure, −5..−1 qualified failure, 0 tie, +1..+4 qualified success, ≥+5 strong success. These do not silently replace experimental six-band standard tactical classification in the baseline. Natural override before grade settlement; grade and authored effects must reconcile.
- Training strikes used 1d4+3 nonlethal HP damage; critical doubles dice (2d4+3). This is not a canonical damage curve, natural-20 damage rule for all techniques, or injury model. Standard grapple establishes a directed link without automatic damage/global immobilization. Control and posture separate.
- Candidate Effort die profiles (face 1/2/3/4): Conservation [0,0,0,1] (mean 0.25), Light [0,0,1,1] (0.5), Moderate [0,1,2,3] (1.5), Heavy [1,2,3,4] (2.5), Explosive [2,3,4,5] (3.5). Deplete Endurance to zero => subsequent effort-consuming checks at disadvantage in pilot; no retrospective disadvantage or silent Vital Strain. Exhaustion was approached but zero not tested. Universal Endurance; narrative adaptive/optional tracking still needs definition.
- Breathing Reset (CAND-TECH-018 adaptation for a Move card in this pilot): under pressure roll Will/Wisdom vs DC12, Conservation effort; restore 0/1/2/2/3 across failure/failure/tie/success/strong success, clamp to pool. Unengaged base recovery 2 if a legally executed recovery opportunity exists, not automatic at cessation. This is a pilot variation, not registry promotion or permanent action cost.
- Grid 7×5, 5-ft squares, coordinates zero indexed; diagonal adjacency counts as 5 ft. Crates (0,0),(1,0),(5,3),(6,3); pillars (2,4),(6,0). Droids physically occupy their cells. Local Angle is not implicitly board movement. No free movement into occupied squares or through control links. Meaningful disengagement requires actual legal transition, not UI closure.
- CAND-TECH-001..020 and associated operations/conditions remain Forge draft candidates. No URIDs invented, no real martial efficacy asserted by fictional resolution, no runtime or Registry verification implied by this test.

## 3. Earlier tactical initiative and first card test (before measured three hands)

This section captures every recoverable prior action, including actions declared by Austin for which the exact resolution is missing. Tables distinguish requested, resolved, and unknown. Earlier sources are conversation excerpts rather than raw receipts.

| Order | Committed or requested action | Recovered result / evidence |
|---|---|---|
| 1 | Aero maintains focus on Rhowarr, preserves Reaction; uses Acrobatics to escape existing hold; requests opposed and applicable Fate/Effort roll. | Earlier hold subsequently broken; exact escape roll and pre-escape hold type not independently recoverable. Do not invent receipt 001 or a bear hug. |
| 2 | Aero adopts fluid standing boxing/JKD guard, prepares evasive redirection and conditional follow-up. | **Evasive Redirection** vs Rhowarr. Recovered account: 19+3=22 vs 15+3=18, margin +4 qualified success; no Fate trigger; Aero Effort cost 0, Rho cost 3 (24→21), no damage; 5-ft lateral move, Reaction spent, Tempo neutral. Receipt CW011-R1-E1-REDIRECT-002. One alternate excerpt reports totals 19 (16+3) vs 15 (12+3); incompatible with the no-Fate narrative for raw16. Treat faces/totals as conflicting historical evidence; verify original receipt before replay. Outcome/margin/cost are consistent. No invented nerve-target damage or follow-up. |
| 3 | Handoff to Rassira; investigate disturbance with Perception. | Recovered account: d20 18+4=22 vs DC14, strong success, no Fate; Endurance 22/22 and Reaction preserved; localized two training droids and warned Aero. Receipt CW011-R1-RASSIRA-OBSERVE-003. Alternate excerpt 14+4=18 vs DC14; both successful; original die/total unresolved. Warning preserved without metagame knowledge of round structure. |
| 4 | Training Droid 1 turn, attack against Aero AC. | d20 6+4=10 vs AC13 miss; no damage, enemy Fate not used. Aero HP23/23 E19/22. Receipt CW011-R1-DROID1-ATTACK-004. |
| 5 | Training Droid 2 grapple vs Aero Acrobatics +3. | Aero 18+3=21 vs Droid 16+4=20, +1 qualified success, grapple prevented. Recovered Effort faces 2/1; no Endurance delta reported, exact profile not preserved. Receipt CW011-R1-DROID2-GRAPPLE-005, reported seed 3699152069. |
| 6 | Begin Aero's Round 2 initiative; refresh eligible resources; reassess queued combo without dice. | No roll on refresh. User refines five-slot ordering and flexible allocation. |
| 7 | First flexible five-card test; Aero proposed Jab + Cross combo, hop back, Judo throw reaction with Angle for leverage, Axe kick down. User spends Spark Set Up on upcoming Cross, requests jab damage, then clarifies that the whole submitted hand should resolve automatically. | Original full receipt chain missing. Independently recovered Rhowarr plan below. Later observed sequence: jab/cross, attempted retreat while Rhowarr grappled, attempted reactive throw; Rhowarr relinquished grip and escaped the throw, followed by missed axe kick. Do not assert unverified individual hit results or raw rolls. Prior summary records Aero dealt 13 and took 7 HP damage, spent net 8 Endurance, Rho net 1; matches ensuing start (Aero 16 HP/E11, Rho 19 HP/E20). Reported seeded axe-kick replay: seed 3408769311, faces 1 vs 12, Fate6; silver lining Spark under later explicit clarification. Exact earlier ordering/receipt unavailable. |
| 8 | Austin asks Rassira to go, establish scene, then do three full rounds of cards before her next initiative. | Observed start of measured trial below. Exact intervening Rassira action/roll not recoverable; do not supply invented dialogue or movement cause. User corrects that Rassira cannot know “three rounds, boys”; no metagame dialogue. |

### Original independent Rhowarr commitment — preliminary five-card hand

Source: Rhowarr pilot agent's preserved original text, recovered read-only after play. No rolls generated by opponent agent. Permitted observed start: Rho (4,2), HP32/32 E21/24, both hands free, prior hold broken; Aero standing (3,1), both hands free; droids (3,0),(2,1); Rassira (1,2). Observed escape, redirect and 5-ft step.

1. **Angle:** square and widen base facing Aero, ready open hands (one slot; visible tell knees bend, feet widen, hands rise without contact).
2. **Attack:** ordinary two-handed nonlethal grapple from diagonal adjacency, contingent on reach and hands available, no automatic hold.
3. **React:** if perceives Aero redirecting attack/breaking contact, release compromised grip and guard rather than resist redirect. One actual trigger only; otherwise unspent/forfeited.
4. **Move:** if separated, legal 5-ft step to safe adjacent cell, avoid occupied droids/cells; otherwise lateral step preserving adjacency if legal.
5. **Attack:** basic controlled unarmed strike only if safely adjacent and not maintaining active hold; no unsupported attack otherwise.
- Only adaptation after first resolved beat if observed movement makes slot 2 grapple illegal: substitute allowed Move to regain safe adjacency. No additional slots. The agent had no new roll authorization and did not supply historical results beyond later GM observations.

## 4. Measured three-hand trial

**Starting state:** both standing, unarmed, both hands free, no active links, Aero (3,1) vs Rho (4,1), distance 5 ft. Aero HP16/23 E11/22; Rho HP19/32 E20/24. Rassira (2,2) observing; standby droids (3,0) and (2,1). The trial start is deliberately distinct from initial full-HP sparring.

### Hand 1 — grappling pressure versus redirection

| Slot | Aero commitment (owner supplied) | Rhowarr commitment (independent, preserved) |
|---|---|---|
| 1 | Attack: Palm Strike + Foot Sweep | Attack: ordinary controlled two-handed grapple, free hands/reach required; visible open hands extending as base squares. |
| 2 | Move: Backward Roll | Angle: if legal hold maintained, prepare nonlethal takedown; otherwise ordinary square stance/guard only. |
| 3 | React: Circular Redirection | Attack: controlled throw/takedown only if linked and prior Angle supplied; uses slots 2+3; else basic controlled single strike if legal/unlinked, otherwise unused. |
| 4 | Angle/Move: Circle-Walk positional maneuver | React: advance for first actual incoming counterattack; voluntarily release/guard if Aero attempts redirect/throw while linked, or forearm block ordinary strike (not both, one trigger). |
| 5 | React: Reactive Throw | Move: if separated, safe legal 5-ft step to regain adjacency avoiding occupied squares; if adjacent, safe lateral step if desired, else unused. |

Rhowarr declared one adaptation only if first grapple leaves him unlinked and Aero outside reach: replace slot 2 Angle with legal Move to regain adjacency; slot 3 then cannot perform compound and falls back to basic legal single strike. No other adaptation. Aero's Reactive Throw requires its paid Angle/React composite prerequisite; no credit for an unexecuted trigger.

| Execution order | Checks / dice recovered | Result |
|---|---|---|
| 1a Palm Strike vs advanced Rho forearm block (Rho slot 4) | 3+5=8 vs 8+4=12; recovered Effort faces 3/1, per-beat cost not reliably recovered | Blocked, no damage; Rho response advanced/consumed once. |
| 1b Foot Sweep vs Rho grapple (slot 1) | natural 1+3=4 vs 11+5=16; Fate6 => **1 Spark**, not Resolve | Rho establishes standing torso control, sweep prevented. Spark spent Set Up +2 on next eligible response. No forced prone. |
| 2 Backward Roll vs preparatory Angle | No roll for Aero's illegal movement | Standing torso hold and obstructed rear path prevent roll; Rho prepares throw within paid slots 2+3. |
| 3 Circular Redirection vs Rho throw | One recovered summary: 18+3+2=23 vs 7+2=9; another: 13+3+2=18 vs 2+5=7. Both report success and both spend effort; raw numbers conflict and one raw Fate trigger would require further evidence. | Successful redirection prevents throw, breaks selected grapple link; retains standing posture. No damage. Do not fabricate authoritative faces from inconsistent excerpts. |
| 4 Circle-Walk vs Rho tracking | 2+3=5 vs nat20+4=24 | Repositioning attempt fails; Rho tracks Aero. No free movement or tempo benefit. |
| 5 Reserved Reactive Throw vs Rho lateral move | No eligible throw trigger; Rho moves | Reactive Throw unspent; no attack or Effort for Aero. Rho steps laterally to (4,2). |

**End Hand 1 / start Hand 2:** HP unchanged at 16 and 19. Aero Endurance 11→7 (net −4); Rho 20→18 (net −2). Both standing, unarmed, both hands free, no links, positions Aero (3,1), Rho (4,2), diagonal 5 ft. Source: next actual start brief and historical outcome summary; per-beat Effort costs are incomplete/conflicting and are not backfilled from totals. Historical end reference CW011-H1-COMPLETE-023 (raw object unavailable). Prior seeded dice discussion: two natural 1s can occur legitimately (for any preselected pair of independent fair d20 rolls, 1/400); earlier axe-kick and Foot Sweep rolls included natural 1s; exact adjacency in the entire RNG sequence not established.

### Hand 2 — selective defense and counter-pressure

| Slot | Aero commitment (owner supplied) | Rhowarr commitment (independent, preserved) |
|---|---|---|
| 1 | React: Duck and Weave | Attack: compound controlled short straight then open-hand body-level palm; one slot, each actual eligible strike separately checked/costed, second only if reachable/active/safe. Observable forward weight/raised hands. |
| 2 | Attack: Jab + Hook | Move: conditional legal 5-ft step toward safe adjacency if Aero disengaged; otherwise hold position and unused slot. |
| 3 | React: Counterstrike | Angle: reset base and breathing in balanced guard; one ordinary stance slot, no guaranteed recovery. |
| 4 | Move: Breathing Reset | Attack: one basic controlled unarmed strike if adjacent, active, unlinked and safe. |
| 5 | React: Circular Redirection | React: advance first actual perceptible incoming unarmed attack, ordinary block, one slot only. |

Rho deliberately avoided repeating the failed grapple-to-throw sequence based on actual observed history; no adaptation declared. No future player intent supplied in opponent brief.

| Execution order | Checks / dice recovered | Result / settlement |
|---|---|---|
| 1a Duck vs short straight | 15+3−1=17 vs 7+3=10 | Strong successful evade, no damage. Fate negative nudge applied before result. Exact Fate face missing; subsequent counter used −2 check modifier, source detail incompletely recovered. |
| Advanced Aero slot 3 Counterstrike vs advanced Rho slot 5 Block | 5+5−2+1=9 vs 7+4=11 | Counterstrike blocked (both reserved cards consumed). Fate6 as reported in continuity summary => +1 Resolve; no free landed counter. |
| 1b Weave vs open-hand palm | 17+3=20 vs 13+3=16 | Qualified successful evade, no damage. Two constituent beats within original Duck/Weave slot only. |
| 2a Jab | natural 20; Fate6 => +1 Resolve | Critical hit, 7 HP damage (2d4+3; individual damage die faces unavailable). Rho HP19→12. |
| 2b Hook | reported totals 22 vs 14 | Hit for 5, Rho HP12→7. Raw check/damage faces not recovered. |
| Rho slot 2 Move | No separation | Unused; no invented motion. |
| Rho slot 3 Angle | Balanced stance reset intended | No automatic recovery claimed, per-beat cost/state unavailable. |
| 4 / advanced Aero slot 5: Circular Redirection vs Rho final strike | totals 12 vs 15 | Failed redirection, Rho lands 5 HP damage; Aero HP16→11. No invented counter. |
| 4 Aero Breathing Reset | total 14 vs DC12; −1 Effort cost, restores +2; Spark | Recovery under pressure succeeds. Spark immediately purchases Set Up +2 next eligible opposed check; no third Resolve/late free attack. |
| Remaining reserved cards | Already advanced and consumed or no trigger | No second counter/block/redirect; close hand. |

**End Hand 2:** Aero HP11/23 (−5), E4/22 (spent 5, recovered 2), Resolve2/5, FP3, Set Up +2 pending for next eligible opposed check. Rho HP7/32 (−12), E15/24 (net −3). Both standing, unarmed, hands free, no links, same (3,1) and (4,2). Historical receipt range 025–032 and closure CW011-H2-COMPLETE-033 are cited in continuity, not all exact filenames/seed payloads recovered. No tie was reported in these two hands; tie behavior remains untested by these observations.

### Hand 3 — defense/recovery intent versus voluntary withdrawal

Before any rolls, independently committed hands:

| Slot | Aero commitment (owner supplied verbatim) | Rhowarr independent commitment |
|---|---|---|
| 1 | React — Circular Redirection | Move — guarded withdrawal, one legal 5-ft step to break adjacency, prefer (4,3), otherwise (5,2) if legal and beyond reach; face Aero, do not pursue. Visible open forearms and weight shifts backward. |
| 2 | Move — Breathing Reset | React — advance ONLY on first actual perceptible incoming unarmed attack before separation: ordinary contested forearm block. |
| 3 | React — Duck and Weave | Angle — if still standing/engaged, stable protective stance with breathing; no guaranteed recovery. |
| 4 | Move — Breathing Reset | Move — if first separation obstructed/not meaningful, one legal unoccupied 5-ft step away, not toward observers/droids. No pursuit/contact. |
| 5 | React — Circular Redirection | React — second distinct actual incoming attack iff slot 2 consumed; never stack responses on one trigger. |

No adaptation declared. Agent chose withdrawal based on 7 HP and nonlethal training safety, not automatic protection or narrative immunity. Both hands contained no attacks. The player did not see Rho's committed plan while selecting their own. Agent role separation was exercised; hard technical enforcement of hidden-information isolation was not audited.

**Resolved slot 1:** Aero's redirection waits for an actual incoming attack; Rho instead steps (4,2)→(4,3), clear cell and now 10 ft from Aero. Light effort d4=3 => 1 Endurance. No d20, Fate or Aero Effort is authorized. Rho E15→14. No damage. Since no actor pursues and separation is meaningful, terminate. Slots 2–5 unused for both, no additional recovery/checks/penalties. Aero's earlier Set Up expires unused at hand boundary. Return initiative to Rassira; her action has not been chosen or executed.

### Surviving raw receipt objects (directly read from sandbox storage)
```json
[
  {
    "id": "CW011-H3-START-034",
    "scope": "isolated_three_hand_trial",
    "prior": "CW011-H2-COMPLETE-033",
    "hand": 3,
    "aero": {
      "hp": 11,
      "endurance": 4,
      "fp": 3,
      "resolve": 2,
      "pos": [
        3,
        1
      ],
      "posture": "standing",
      "links": [],
      "setup": 2
    },
    "rhowarr": {
      "hp": 7,
      "endurance": 15,
      "pos": [
        4,
        2
      ],
      "posture": "standing",
      "links": []
    },
    "cards": [
      "React — Circular Redirection",
      "Move — Breathing Reset",
      "React — Duck and Weave",
      "Move — Breathing Reset",
      "React — Circular Redirection"
    ],
    "permissions": "full submitted hand including eligible dice; handback Rassira"
  },
  {
    "id": "CW011-H3-S1-MOVE-035",
    "seed": 3203984555,
    "actor": "Rhowarr",
    "action": "Guarded withdrawal",
    "from": [
      4,
      2
    ],
    "to": [
      4,
      3
    ],
    "effortTier": "Light (pilot)",
    "effortDie": 3,
    "effortCost": 1,
    "opposed": false,
    "aeroReaction": "not triggered",
    "distanceAfterFt": 10,
    "termination": "meaningful disengagement"
  },
  {
    "id": "CW011-H3-COMPLETE-036",
    "status": "sandbox only; ended early on meaningful disengagement",
    "rollReceipts": [
      "CW011-H3-S1-MOVE-035"
    ],
    "aero": {
      "position": [
        3,
        1
      ],
      "hp": 11,
      "maxHp": 23,
      "endurance": 4,
      "maxEndurance": 22,
      "forcePoints": 3,
      "resolve": 2,
      "posture": "standing",
      "controlLinks": [],
      "hands": "free",
      "setUp": "expired unused at hand end"
    },
    "rhowarr": {
      "position": [
        4,
        3
      ],
      "hp": 7,
      "maxHp": 32,
      "endurance": 14,
      "maxEndurance": 24,
      "posture": "standing",
      "hands": "free",
      "controlLinks": []
    },
    "droids": [
      [
        3,
        0
      ],
      [
        2,
        1
      ]
    ],
    "rassira": {
      "position": [
        2,
        2
      ],
      "endurance": 22,
      "maxEndurance": 22,
      "reactionAvailable": true,
      "initiative": "active; no action yet"
    },
    "remainingHandSlots": "unused, terminated, no rolls or recovery",
    "liveCampaignChanged": false
  }
]
```

## 5. Final state and cumulative metrics

| Checkpoint | Aero HP /23 | Aero Endurance /22 | Rho HP /32 | Rho Endurance /24 |
|---|---:|---:|---:|---:|
| Prior full-HP tactical/droid phase (observed) | 23 | 19 | 32 | 21 |
| Measured trial start | 16 | 11 | 19 | 20 |
| Hand 1 closed | 16 | 7 | 19 | 18 |
| Hand 2 closed | 11 | 4 | 7 | 15 |
| Hand 3 disengagement | 11 | 4 | 7 | 14 |

Three-hand total only: Aero took 5, dealt 12, net Endurance −7 (spent 9, recovered 2), gained two Resolve; Rho took 12, dealt 5, net Endurance −6. HP and Endurance changes are separate. Relative to max, final HP Aero ~48%, Rho ~22%, Endurance Aero ~18%, Rho ~58%. Earlier tactical segment excluded from these deltas. Sample of one encounter does not prove any species, build, equipment, or style balanced. Different starting HP/Endurance confound comparisons.

### Final spatial snapshot (grid, 5 ft per square)

Legend A Aero, H Rhowarr, R Rassira, 1/2 droids, C crate, P pillar, dot empty.

```text
        x 0 1 2 3 4 5 6
      y0  C C . 1 . . P
      y1  . . 2 A . . .
      y2  . . R . . . .
      y3  . . . . H C C
      y4  . . P . . . .
```

- Aero (3,1), standing, HP11/23 E4/22 FP3 Resolve2, hands free, no hold, set-up expired. Rho (4,3), standing, HP7/32 E14/24, hands free, no hold, distance 10 ft. No invented equipment or attacks during closure.
- Rassira (2,2), E22/22, Reaction available, **next/active initiative slot**, warning and battlefield persist. Her exact remaining tactical resource ledger beyond known Reaction/E not specified here. No roll/action has occurred on her new turn. Droids 1 and 2 standby, occupied cells unchanged. No campaign consequence or kill was committed.
- Rassira's narrative reaction at handback was “Are you two quite finished?” (not a declaration that she knows the experimental hand count).

## 6. Dice and evidence quality

The conversational sandbox used a fresh Math.random-derived 32-bit seed per resolution, seeded Mulberry32, die = floor(rng()*sides)+1 with fixed per-receipt die order, not the continuous production Genesis RNG/ledger. Receipt replay within that envelope must reproduce original values; a new request must not reroll an already accepted event. The latest movement receipt seed 3203984555 gives d4=3 as recorded. Earlier seeds/faces where retrieved are historical reports, not independently checked production rolls. Do not use chat excerpts to establish RNG fairness; a continuous authoritative encounter stream, exact RNG/version/counter, request IDs, per-roll reasons, ordered raw/kept faces, symbol settlement and before/after revisions should be stored for future tests. No hidden GM improvisation of die outcomes. No deterministic re-execution of missing records as if factual.

**Evidence coverage:** all three owner-submitted measured hands and all four opponent commitments preserved in semantic detail, all reliably recovered actions and aggregate state transitions recorded, plus last three exact receipt objects. Prior roll details 001, much of the preliminary five-card hand, some Effort/HP dice faces, Rassira's earlier intervening action, raw 023/025–033, and disputed earlier totals remain unavailable. The discrepancies for Evasive Redirection, Perception, and Hand 1 redirection require original-source verification before a gold replay fixture. No missing action was retroactively rolled; no authority promoted. The pilot is not a substitute for a complete append-only receipt stream.

## 7. Findings, proposed follow-ups, and test matrix

| Finding | Assessment | Next evidence |
|---|---|---|
| Flexible allocation | Strong positive qualitative signal: real strategic freedom, including defensive zero-offense hand. | Compare fixed baseline vs five slot flexible under identical scenarios/seeds. Include five attacks, five reactions, compound spam, and all-reset cases. |
| Opponent agency | Positive: changed tactics after observable failed setup, ultimately chose safe departure. No automated scripted counter. | Match repeat openers with bite/no-bite; use explicit fixed permitted-information briefs; evaluate no hidden player hand leakage and false tells. |
| Conditional card scheduling | Useful but ambiguous: advancement resolves before scheduled slot and consumes it. Hand1 block advances; Hand2 counter then block advances; Hand3 reaction never fires. | Specify trigger priority, per-beat event IDs, interruption depth, simultaneous reservation arbitration, held-vs-skipped response, duplicate/illegal trigger prevention. Define two reactive-only hands with no triggers; no auto-defense/roll. |
| Compound action budget | High exploit risk: two hits in one card and three hands can amplify action count. | Per-profile authored constituent limits and costs, acquisition, reach and posture at every beat; compare 15-slot maximum versus ordinary turn actions without treating openers as freely chainable. |
| Endurance | Encourages pacing, not just attack throughput. Aero nearly exhausted while Rho has room to act but is injured. | Calibrate pool sizes, pressure recovery, failed effort, at-zero disadvantage, late recovery, recovery after disengagement, and action-vs-Effort tradeoffs across species. No Vital Strain conflation. |
| Battlefield continuity | Observers/droids mattered as occupied cells; terminal handback worked. | Active third-party intervention INTO ongoing hold, firearm/Force interrupt, multiple allies/hostiles, grappling control axes, independent pairwise synergy, no duplicate turn/reaction, no stale card. No claims that these were tested here. |
| Tempo | Flavored cadence without arbitrary bonus or conflating Endurance/Fate. | Compare qualitative control tags vs no tempo presentation; only consider bounded effects after order and timing rules proven. |
| Crucible | Nat1+positive Fate silver lining confirmed in policy and Hand1 sweep. Spark can fund real follow-up, final setup expires unused. | Exhaustive d20×d6 mapping, NPC Fate policy, all natural/tie interactions and spend limit, Risk Posture reward, major bank/cap/conversion and momentum tally tests. |
| Progression | Execution data could feed mastery/tactics, but practice is not auto-acquisition. | Immutable actor+resolution evidence, profile provenance, compound constituents, meaningful failures, no duplicated XP for advanced reactions or replay; test unlock pipeline separately. |
| RNG/replay | Latest receipt exists; incomplete earlier evidence exposes need for persistent record keeping. | Bind production deterministic dice to explicit roll requests; full per-beat receipts, crash/recovery, no reroll or replay damage, parent/child compound references, content/position version. |
| UX and time | Mobile dropdown interaction initially failed; structured five-slot text worked. Players need exact posture, control and position before submitting. | Native mobile composer with legal nested category options, selected cost/slots and reasons, control map, preview, actual committed replay; time decision quality/wait, run candidate 15s shared decision timer adjustable/off and paused during processing/dice/replay. |

### NEXT combat decision: engagement timing and third-party intervention (recommendation, not ruling)

**How do three close-quarters hands coexist with the rest of the battlefield?** Three cards hands are a tested *maximum* within a pilot initiative-bound window, not three new ordinary turns. We need to decide interrupt/handback contract before expanding multi-opponent mechanics or finalizing Tempo. At 15 slots per fighter, two-strike compounds and advanced responses may create far more meaningful beats than ordinary actor gets; a player outside the engagement must not become a spectator with no legally available opportunities. Rassira was an observer here; no live intervention was actually tested.

Options:
- **A — Strict nested window:** finish up to three hands (or early legal exit), then pass initiative. Allow only already-authorized ordinary battlefield reactions at real triggers; no free action/turn from watching. Easy to implement/present, may overcompress time.
- **B — Interleave one hand per initiative cycle:** next combatant acts after each hand on normal initiative; remaining two hands resume only if still legal on later authorized windows. Fairer time distribution, more fragmented close-up and potentially different pacing; would revise the three-hands-before-handback pilot.
- **C — Hybrid event-boundary interrupts (recommended for next trial):** retain up to three five-slot hands in same initiative window and normal turn handback, but a legal external trigger can interrupt at the next atomic beat boundary using existing battlefield Reaction or other explicitly authored interrupt resource. No free ordinary turn for Rassira and no pause simply for arbitrary observer desire. Revalidate positions, control links, target, timing, remaining slots after every external event; if an intervention ends engagement, cancel incompatible queued cards and resume normal initiative exactly once. Normal tactical movement/action cannot be silently converted into an off-turn interrupt; separate entry/exit costs must be settled.

Next concrete test: identical starting hold, same committed hands/seed schedule, compare observer Rassira vs one legally triggered Rassira intervention (e.g. ally protection reaction if already acquired/eligible) vs an enemy droid attack interrupt where legally authorized; additionally one control run with no trigger and one failed/blocked intervention. Record each beat, handback, costs, positional changes, time-to-next-actor, whether intervention was an actual legal trigger, no stale/duplicate damage/action/response, and no free reset. Test entering and exiting the engagement on the ordinary budget; determine whether the full nested hand window replaces main action, explicit engagement action or other already-authorized resource. Do not force Rassira's regular turn early or restart completed hands.

### Remaining combat design queue (ordered dependencies)

1. Engagement lifecycle, time scaling, multi-actor interrupt timing, entry/exit and ordinary tactical action costs (above).
2. Exact legal-card execution taxonomy: active vs triggered, multiple simultaneous responses, adaptation timing, no trigger, compound slots, ties including both nat1/both nat20, bounded continuation, conditional cost and replay receipt contract.
3. Multi-opponent awareness, surprise timing, focus/distributed defense, geometry/facing, threat/ally coverage, multi-axis grappling leverage, creature size/strength/mass scaling, pairwise synergy progression; independent character turns, no raw Strength summation. Different positions and mixed/grounded posture legal options.
4. Endurance and Effort calibration, recovery/zero pool rules and adaptive narrative costs; Channeling Capacity, pushing beyond proficiency, Force/Luck recharge and fatigue remain separate resources from Vital Strain and Fate Strain.
5. Tempo definition & permissible effects; repeat reads, bait, signals, measured decision timer and body-language/Force Sense without arbitrary knowledge or action grants.
6. Damage/mitigation/armor/weapon range, weapon transitions, equipment/hand occupancy, nonlethal/injury/death semantics, conditions and link cleanup, gear qualities and crafting/infusion/modular upgrades; actual gear profiles vs narrative-only styling.
7. Crucible Fate, objective/narrative nudge, symbol/tally/major banks, risk-reward escalation, NPC symmetry, Flux/moral dice and all combinations. Starship roles/encounter mechanics to complete domain set.
8. Forge integration: canonical shared techniques, class/culture/species access paths, Expertise/Mastery, candidate skill/tactic evidence, pairwise synergy; source-backed mechanical operations and versions before broad content ingestion.
9. Statistical validation: full domain/case matrix, baseline coin/d20/3d4 controls, exact outcome enumeration and stratified simulation with preregistered seed/sample sizes (100/66/33 proposed), appropriate regression and uncertainty. Compare success, symbol frequencies, HP/E cost, wait/actions, recovery, culture/proficiency/gear variants; use held-out baseline comparisons for future species/gear. No claim of millions of rolls run. Separate statistical model validity from software test acceptance.
10. Isolated implementation verification only after owner authorization: actual tactical foundation, CoW resolver, integrated same-map turns, progression evidence, seeded regressions, mobile UI, crash/replay; **no live Hask Meadow change**.

## 8. Disposition

Keep this as a historical **design playtest report** and comparison point for the previously pinned docs-only card pilot. Do not silently rewrite its fixed-slot baseline, promote candidate rules, merge, deploy, alter live Hask Meadow, award progression, or advance Rassira. User may decide the next combat rules and commission a matched sandbox test. All provided final-state fields are conversation sandbox facts, not production campaign state.
