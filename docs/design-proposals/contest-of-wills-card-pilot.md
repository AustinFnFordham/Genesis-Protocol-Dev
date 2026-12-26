# Genesis Protocol · Contest of Wills card pilot

Status: design checkpoint and sandbox playtest plan, 2026-12-26. No runtime, campaign, or rules registry changes. This proposal replaces the earlier five-exchanges-per-turn assumption **for this pilot only**.

## What the player should feel

A close-quarters engagement zooms into a few meaningful beats of an ongoing fight. You can read your opponent, build a rhythm, lay a trap, or change your mind. You don't get extra turns because the camera came closer. You don't forget a move because you didn't draw it.

## One battlefield, one close-up window

- Atomic still owns initiative, legal actions, dice, resources, positions, damage, conditions, and committed receipts. The close-up module owns choices within the engagement; its projection and animation cannot mutate the map. Do not create a second initiative clock, duplicate attacks on return, or freely advance an NPC when a decision or roll is pending.
- Entry follows a legal event and its committed result. The mere presence of a tackle or hold does not create a fresh full turn. Track posture and control separately, including mixed states. Standing Angle options are not interchangeable with grounded leverage options. Availability must reflect both participants' current posture, control, gear, training, and resources. Local Angle does not move a map token unless a legal operation says it does.
- **Pilot budget:** up to two offensive opportunities, one Angle opportunity, and one reserved close-quarters response, in one initiative-bound window. These are not four full exchanges, four free actions, or four guaranteed rolls. Allow unused slots. The player orders their eligible active cards; the response interrupts only at its eligible trigger. A repeated technique still needs a legal state, cost, and opening; the slots do not authorize three consecutive copies or a forced finish.
- Keep the close-quarters response distinct from the battlefield Reaction. No automatic charge or grant across those ledgers. If a specific technique bridges them, require an explicit rule. A second ordinary offensive beat does not by itself burn the reserved response. An explicitly tagged all-in commitment may forfeit it, with the cost shown before commitment.
- When the window closes, ends early, or pauses for a legal interrupt, keep the committed hold and position on the board. The next combatant acts through normal initiative. Revalidate any unfinished choices after an intervention. Do not reopen a full fresh budget for the same window. If the hold ends, cancel incompatible unexecuted beats; no phantom strike on replay. The exact standard-action cost to enter or maintain the window, and out-of-window interruption eligibility, remain open.

## The hand is a view of legal options, not a random deck

1. Show candidate cards grouped by Offense, Angle, and Response. Use current state and confirmed rule data to derive legal options. Keep useful locked cards inspectable with a reason; hide or disable impossible actions. Ordinary Rank 0 use still applies its governing attribute but has no proficiency bonus or automatic disadvantage; an explicitly restricted technique still requires acquisition.
2. Arrange the cards in a timeline, with up to two Offense cards and one Angle card. Reserve one response privately, with a declared trigger or read. Show known tells, never unrevealed opponent intent. A wrong read leaves an opening only as authorized by the relevant rules; it is not an automatic hit.
3. Resolve the first legal beat and update the options. Allow **one eligible adaptation per window** for the pilot: change one unexecuted choice after the first resolved beat, without refunding a spent cost, reversing a result, or bypassing the budget. Mandatory removal of now-illegal cards is not an extra adaptation. A later prototype may tune timing, but not by re-resolving an accepted beat.
4. Emit one ordered chain of receipts. Present the animation from authorized events: intent, changed Angle, response, impact, separation, or handback. An animation can depict a connected motion without implying extra damage or extra actions. Missing art gets a fallback, not a missing outcome.

**No shuffled hand in this pilot.** Later experiment: draw situational opportunities, not basic learned actions. Any drawn opportunity must still pass the same eligibility and cost checks.

## Tempo, Endurance, and opponent reads

- **Tempo** is the cadence and control of the exchange, not an experience bar or a number to maximize. First UI: contested, actor A dictating, or actor B dictating. Track no additional numeric Tempo meter in this slice. Gains and losses need a sourced, visible reason.
- **Endurance** is separate. You can be tired and dictate tempo, or fresh and on the back foot. Compare a measured cadence at normal cost, a press that spends extra Endurance for a permitted opportunity, and a reset that yields pressure instead of overextending. Rhythm means one beat fits the last beat's position and outcome, not repeating a button. Tune exact spend and recovery later; test fixture costs are not canon.
- **Opponent learning is local and observable.** Pilot hypothesis: if an opponent observes the same move and materially same setup twice during an encounter, it may reserve one legal counter if it has the resources and is able to respond. Show a tell before the player commits again. A materially changed Angle, posture, or setup can invalidate that read. The counter is neither automatic nor guaranteed to hit; it competes for the usual response slot. Observers do not share hidden knowledge.
- **Predictability can be bait.** Let the player repeat a setup deliberately, notice the guard shift, and adapt. The payoff must come from a real, committed response or opening, not from completing a scripted string. If the opponent reads something else, there is no free bonus. Keep the default repeat threshold and forgetting/decay provisional.

## Resolver and progression boundaries

- Preserve the approved Contest of Wills principle: shared resolution bands, technique-specific effects, and explicit handling of opposed ties. Preserve the adopted tie policy (consequences to both, then contest again if still eligible); do not silently classify a tied contest as meeting a fixed DC. An agreed tie policy does not authorize an automatic extra roll.
- For standard target-based combat, the discussion favored a shared six-band margin **classification**, not six mandatory mechanical effects per action. Evaluate the recovered experimental bands in a separate resolver check before promotion: ≤−10 severe failure; −9…−5 hard failure; −4…−1 narrow failure; 0…+4 narrow success; +5…+9 strong success; ≥+10 exceptional success. No classification of damage rolls or other targetless dice. No automatic transfer of these numbers to opposed grappling; natural die behavior, native hit rules and the separate narrative consequence axis are not rewritten here.
- Meaningful executions, including qualifying failures, can supply practice evidence. Record constituent move/technique IDs, state context, observed setup, opponent response, adaptation and actual effect so the Forge can evaluate individual practice and emergent tactics. Do not grant training, rename a combo into a new ability, or invent rewards mid-fight. A learned tactic is a reusable option with prerequisites, not an automatic buff or a script that overrides the opponent. Repetition alone is not mastery evidence.

## Playtest: Aero and Rhowarr, with Rassira next

Use a disposable practice encounter and scripted opponent intents. Initialize an established close-quarters state on the tactical board, not a standalone screen that bypasses initiative. Run the same sequence with fixed **test** results so the only difference is opponent behavior.

| Case | Run | Pass |
| --- | --- | --- |
| Two attitudes to the same bait | Aero shows the same legal setup twice across eligible beats/windows. Rhowarr covers it in run A and does not in run B. | Aero sees a tell only in A. His adaptation can use a real opening in A, gains no bonus in B, and neither run creates free attacks. |
| Composure vs all-in | Compare an ordinary second offense with one explicitly marked all-in. | Ordinary plan retains its reserved response; all-in pays the visible cost and forfeits it only when authorized. Tradeoff shows in the next beat. |
| Same slots, different posture | Repeat standing and with one participant grounded / in a hold. | Cards and target eligibility reflect posture and leverage; no standing-only Angle change appears as legal on the ground. |
| Outside intervention | Leave the hold unresolved and advance to Rassira's normal turn. Test a legal intervention and a control run where she does not intervene. | The map shows the hold, Rassira can act without waiting for a second mini-fight, and Aero's next hand reflects only committed changes. |
| Stop and recover | Test separation, mismatched response trigger, tied opposed check, and refresh while a roll is pending. | Incompatible beats stop, unused triggers don't fire, ties use the approved policy, and no refresh, preview, Submit, animation or End Turn authorizes a new roll. |
| Progression and replay | Compare a meaningful bait-and-adapt chain, a failed meaningful use, and rote spam. | Receipts distinguish them without making a new ability live; replay matches the actual outcomes and never applies damage again. |

Play the baseline once without Tempo/adaptation and once with them. Ask: could you tell why a move was available, did the tell change your choice, and did Rassira get a meaningful turn? Record confusion and decision time before tuning any bonuses. Build the smallest functioning slice; no deck construction, new animation production, live campaign migration, or deployment in this pass.
