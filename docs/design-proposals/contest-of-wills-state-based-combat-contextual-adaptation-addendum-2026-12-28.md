# CW-STATE-01 battle-notes addendum: Decision C — contextual execution adaptation

Status: **USER-ACCEPTED DESIGN DECISION C** (candidate execution profiles; not implemented, promoted to Registry, merged or deployed). December 28, 2026. The original three-hand test remains unchanged at [commit 2958f501](https://github.com/AustinFnFordham/Genesis-Protocol-Dev/blob/2958f50152954f102ca64e702822cb6a8354fab4/docs/design-proposals/contest-of-wills-state-based-combat-playtest-2026-12-27.md). The separate one-beat counterfactual is not a rewrite of that control run or a live Hask Meadow change.

## Decision

Austin selected C: a committed intention can use a currently legal, acquired technique that preserves the intention when its original technique becomes ineligible. Localized control restricts the actual controlled limb/region and incompatible operations, not the entire character. Apply symmetrically to NPCs and PCs.

- Before dice: revalidate target, reach, posture, hand occupancy, body-region links, capability acquisition, action/resource budget, and equipment. If one arm is held, a compatible one-arm strike may replace a two-arm striking compound, but it cannot release the hold, invent a grip, add an attack, or automatically transfer an incompatible state modifier. Preserve target and striking intent.
- Execution adaptation does not consume the one tactical-adaptation allowance and cannot manufacture an extra card. Pay the actual approved replacement cost, bounded by the allocated slot and available resources. Do not silently change strike intent into escape, change target, or roll for unapproved alternatives.
- Interactive mode: pause at the affected beat before rolling; show only eligible options and relevant costs, let the player choose or abandon the action, then resume from the committed physical state. Automated mode: select a compatible legal action according to player policy, or skip if no valid substitute. A preconfigured conditional response is also supported. All modes share the same deterministic validation and receipt contract.
- Tactical adaptation (change future plan) remains separate, subject to existing one eligible post-first-beat pilot allowance. Triggered reaction advancement remains separate and cannot invent a trigger or a new action. Use the same rules for Rhowarr: occupied arms can deny a shove but do not necessarily deny every attack.
- Retain all previous constraints: state-payoff compatibility and once-per-instance consumption, physical links, Fate, Endurance, initiative, and no automatic unlock. The actual runtime interface, fallback policy, exact numeric profiles and animation interruption/resume need implementation and validation later.

## Isolated matched-beat test

Fixture CW-STATE-01-C-A01; forked immediately before Aero's invalidated Hand 3 Slot 2, absolute beat 12. Public coordinates Aero (4,3), Rhowarr (4,4), Rassira (6,3). All standing. Rhowarr holds Aero's selected arm; Rassira's whip holds Rhowarr's other arm. Aero has one unrestricted arm, nine Endurance, and one Resolve; Rhowarr has five Endurance. Both original NPC commitments preserved (Rassira Brace Tether and Rhowarr Reserved Guard).

Original control: Jab + Cross fails eligibility because it requires two available arms. No roll or cost. Rhowarr later uses his normal Guard.

Variant: player explicitly selected Single-arm Strike; existing candidate Lead Probe profile used, +5 vs Guard +4, light effort, one card and ordinary training damage on success. Rhowarr's legal reserved Guard advances into this actual incoming strike (candidate +2, substitutes for ordinary resistance, consumes its card), cannot also execute a normal Guard at its slot. No generic held-arm bonus, no traction/forced movement, no Resolve spent, no learned pair synergy. No automatic secondary failure effect added beyond the predeclared sandbox profile and Fate settlement.

| Receipt | Aero | Rhowarr | Fate | Effort | Outcome |
|---|---:|---:|---|---|---|
| CWST-ADAPT-01 | natural 1 + 5 = 6 | 14 + 4 + 2 = 20 | 6: Spark (nat1 positive, no Resolve or nudge) | Aero d4=4 costs 1; Rhowarr d4=2 costs 0 | Strong failure, 0 damage |
| CWST-H3-03 (matched replay, not rerolled) | — | — | — | Rassira d4=2 costs 0 | Brace Tether, identical original commitment |

Both arm links and locations remain. Aero E8, Rassira E16, Rhowarr E5; HP unchanged 12/20/26. Aero's Spark settles into temporary +2 next eligible check (not a bank). Resolve 1 retained, GM Ruin 1 unchanged. No damage receipt authorized, no second Guard, no additional strike/card, no tactical adaptation consumed. The original control run and source archive remain intact. Stop after the forked beat; no later beats executed.

### Interpretation

The decision succeeds as an **eligibility and resource-accounting test**, not a hit-success or balance test. A retained localized restraint no longer invalidates all offense; the permitted replacement actually rolls and allows the opponent's already committed response to matter. The dice still determine success, and the fresh natural 1 is retained rather than selected away. No animation or modifier manufactures success. Further paired simulations should test hit rates, alternative techniques, true lack of legal alternatives, wrong body region, trigger and timer boundaries, and preservation of intent.

Animation handoff: interrupted two-arm intent → legal single-arm strike attempt → Rhowarr active guard → failed contact → Rassira braces existing whip. Do not animate a successful strike or broken grip; no uncommitted follow-up.

## Exact isolated checkpoint

Replay verification: 2/2 receipt seed streams matched in independent JavaScript reproduction (one fresh contest and one replayed unchanged action). The original checkpoint SHA-256 is retained in the appendix.

```json
{
  "fixture": "CW-STATE-01-C-A01",
  "source_commit": "2958f50152954f102ca64e702822cb6a8354fab4",
  "source_original_checkpoint_sha256": "390ec66777dc121b1046b69ca6737a9812148c13404cd0861281d1050298c33c",
  "source_hand": 3,
  "absolute_beat": 12,
  "decision": "C - contextual execution adaptation accepted by user; candidate numeric profile; no live implementation",
  "original": {
    "card": "Jab + Cross",
    "result": "invalidated",
    "receipt_count": 0,
    "cost": 0
  },
  "replacement": {
    "card": "Single-arm Lead Probe",
    "legal_prerequisites": [
      "one unrestricted arm",
      "standing adjacent opponent",
      "previously available universal Lead Probe",
      "same action slot and strike intention"
    ],
    "check": "Aero +5 vs Rhowarr +4 guard, reserved defense +2",
    "effort": "Light for both",
    "on_success": "one d4+3 training damage; natural20 two d4+3; strong exposes guard",
    "resource": "same slot; no Resolve or tactical adaptation spent"
  },
  "before": {
    "positions": {
      "Aero": [
        3,
        2
      ],
      "Rassira": [
        5,
        2
      ],
      "Rhowarr": [
        3,
        1
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rassira": "standing",
      "Rhowarr": "standing"
    },
    "links": [
      {
        "id": "link-whip-h3",
        "owner": "Rassira",
        "target": "Rhowarr",
        "type": "whip_control",
        "region": "selected_arm",
        "maxRange": 10,
        "sourceReceipt": "CWST-H3-01",
        "payoffUsed": false
      },
      {
        "id": "link-rho-arm-h3",
        "owner": "Rhowarr",
        "target": "Aero",
        "type": "arm_control",
        "region": "selected_arm",
        "maxRange": 5,
        "sourceReceipt": "CWST-H3-02",
        "payoffUsed": false
      }
    ],
    "hp": {
      "Aero": 12,
      "Rassira": 20,
      "Rhowarr": 26
    },
    "endurance": {
      "Aero": 9,
      "Rassira": 16,
      "Rhowarr": 5
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gmRuin": 1,
    "pending": {},
    "focus": {
      "Rhowarr": "Aero"
    },
    "states": []
  },
  "receipts": [
    {
      "id": "CWST-ADAPT-01",
      "action": "Single-arm Lead Probe replacing invalid Jab + Cross",
      "seed": 260599834,
      "draws": [
        [
          20,
          1
        ],
        [
          20,
          14
        ],
        [
          6,
          6
        ],
        [
          4,
          4
        ],
        [
          4,
          2
        ]
      ],
      "partyDice": [
        1
      ],
      "npcDice": [
        14
      ],
      "p": 1,
      "n": 14,
      "f": 6,
      "nudge": 0,
      "symbol": "Spark",
      "partyBaseMod": 5,
      "enemyBaseMod": 4,
      "guardBonus": 2,
      "minorMod": 0,
      "partyTotal": 6,
      "enemyTotal": 20,
      "margin": -14,
      "band": "strong_failure",
      "partyEffortDie": 4,
      "enemyEffortDie": 2,
      "partyEffortCost": 1,
      "enemyEffortCost": 0,
      "guardAdvancedFromSlot": 2,
      "bilateralTieCost": 0
    }
  ],
  "after_strike": {
    "positions": {
      "Aero": [
        3,
        2
      ],
      "Rassira": [
        5,
        2
      ],
      "Rhowarr": [
        3,
        1
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rassira": "standing",
      "Rhowarr": "standing"
    },
    "links": [
      {
        "id": "link-whip-h3",
        "owner": "Rassira",
        "target": "Rhowarr",
        "type": "whip_control",
        "region": "selected_arm",
        "maxRange": 10,
        "sourceReceipt": "CWST-H3-01",
        "payoffUsed": false
      },
      {
        "id": "link-rho-arm-h3",
        "owner": "Rhowarr",
        "target": "Aero",
        "type": "arm_control",
        "region": "selected_arm",
        "maxRange": 5,
        "sourceReceipt": "CWST-H3-02",
        "payoffUsed": false
      }
    ],
    "hp": {
      "Aero": 12,
      "Rassira": 20,
      "Rhowarr": 26
    },
    "endurance": {
      "Aero": 8,
      "Rassira": 16,
      "Rhowarr": 5
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gmRuin": 1,
    "pending": {
      "Aero": 2
    },
    "focus": {
      "Rhowarr": "Aero"
    },
    "states": []
  },
  "rassira_replay_receipt": {
    "id": "CWST-H3-03",
    "seed": 981072964,
    "action": "Beat12 Rassira brace tether",
    "draws": [
      [
        4,
        2
      ]
    ],
    "actor": "Rassira",
    "tier": "light",
    "effort": 2,
    "cost": 0
  },
  "after_beat": {
    "positions": {
      "Aero": [
        3,
        2
      ],
      "Rassira": [
        5,
        2
      ],
      "Rhowarr": [
        3,
        1
      ]
    },
    "postures": {
      "Aero": "standing",
      "Rassira": "standing",
      "Rhowarr": "standing"
    },
    "links": [
      {
        "id": "link-whip-h3",
        "owner": "Rassira",
        "target": "Rhowarr",
        "type": "whip_control",
        "region": "selected_arm",
        "maxRange": 10,
        "sourceReceipt": "CWST-H3-01",
        "payoffUsed": false
      },
      {
        "id": "link-rho-arm-h3",
        "owner": "Rhowarr",
        "target": "Aero",
        "type": "arm_control",
        "region": "selected_arm",
        "maxRange": 5,
        "sourceReceipt": "CWST-H3-02",
        "payoffUsed": false
      }
    ],
    "hp": {
      "Aero": 12,
      "Rassira": 20,
      "Rhowarr": 26
    },
    "endurance": {
      "Aero": 8,
      "Rassira": 16,
      "Rhowarr": 5
    },
    "resolve": {
      "Aero": 1,
      "Rassira": 0
    },
    "gmRuin": 1,
    "pending": {
      "Aero": 2
    },
    "focus": {
      "Rhowarr": "Aero"
    },
    "states": [
      {
        "id": "state-adapt-braced-01",
        "target": "Rassira",
        "type": "braced_tether",
        "source": "Rassira",
        "sourceReceipt": "CWST-H3-03",
        "beat": 12,
        "expiresAfterBeat": 13,
        "opportunityFor": "Rassira",
        "active": true,
        "payoffUsed": false
      }
    ]
  },
  "damage": 0,
  "created": null,
  "guard_consumed": true,
  "no_duplicate_guard": true,
  "animation": [
    "restricted_two_arm_combo_interrupted_no_animation",
    "free_arm_lead_probe_resisted",
    "rhowarr_active_guard",
    "rassira_whip_brace"
  ],
  "stop_reason": "isolated beat2 completed; no beats 3-5 or live initiative advanced",
  "original_checkpoint_unchanged": true
}
```
