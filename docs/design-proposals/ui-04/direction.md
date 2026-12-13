# UI-04 combat cockpit visual direction

**Screen design brief · Noncanonical encounter · Owner selection pending**

Design one active-combat screen at 390 × 844 logical points. Compare three spatial strategies for the same Hask Meadow confrontation. Aero, Wick and the Warden use fixed visual-fixture values. The objective is to hold the doorway. An illustrated room, independent pieces and shared instrument surfaces establish where that decision happens. Existing art and layer approvals carry forward.

## Reference recovery and course correction

| Visually inspected reference | Screen relationship to carry forward | Change in UI-04 |
|---|---|---|
| [Original combat cockpit](../ui-00/evidence/cockpit.webp) | A warm shed threshold connects the cinematic confrontation and playable map. Large silhouettes, a clear triangle of actors, compact initiative and low commitment controls tell the player where to look. | Let the room fill the playable field. Separate initiative setup from active tactical presentation. Anchor the lower interaction region with the existing Facet Core. |
| [Original combat flow](../ui-00/evidence/flow.webp) | The same scene and cast survive the cut from encounter to the map. Combat has its own visual rhythm and an immediate primary interaction. | Compare the three candidates in the same active-combat moment. Keep encounter and initiative states outside this comparison. |
| [Original token language](../ui-00/evidence/language.webp) | Identity, selection, target corners and status attachments occupy different outlines. Feedback belongs near a piece. | Retain the later registered pieces, minimize combat chrome, and distinguish a drafted sequence from a confirmed combination. Enemy readout is limited to identity and visible fixture state. |
| [Rejected composition triptych](../composition-studies/evidence/watch-post-triptych.png) | It demonstrated that the asset layers assembled. The middle study gave the tactical field about 245 points inside a 724-point prototype, the Core a 310-point empty rectangular dock, and top and bottom content similar visual weight. That isolated the art from its purpose. | Use uninterrupted scene area and a Core directly connected to controls. Use overlap and atmospheric handoff instead of consecutive opaque rows. Keep HUD text small in volume without making tactical identity tiny. |

## Translate the Experiential DNA

- **Marvel Snap.** Give game objects a consistent read against a large shared board. Preserve a deliberate commitment anchor and compact resource reads. [Apple Developer design interview and board capture](https://developer.apple.com/news/?id=sosm2p7q)
- **Monopoly GO.** Set the pieces apart from the room in relief, and give the primary object a strong place in the low interaction zone. [Scopely App Store gallery](https://apps.apple.com/us/app/monopoly-go/id1621328561)
- **Pokémon.** A combat-specific reading plane can clarify combatants while retaining the place where contact happens. [Official Pokémon Legends: Arceus gameplay](https://legends.arceus.pokemon.com/en-us/gameplay/)
- **Fire Emblem.** Keep identity and positions continuous between the tactical view and focal exchange. [Official Fire Emblem Heroes system overview](https://fire-emblem-heroes.com/en/system/)
- **Killer Instinct.** A combination deserves a distinguishable outcome cue. Treat it as a compact recognition event, with clear confirmed wording in its displayed fixture. [Official Killer Instinct guide](https://www.ultra-combo.com/how-to-play/)
- **Genesis.** Let the room and its consequences drive the composition. Keep meaning in native words, proportions and glyphs, the instrument in graphite and ceramic, and emitter ownership explicit. [Genesis Experiential DNA](../ui-03/experiential-dna.md)

## Wireframes drawn before implementation

| Candidate | Field in the 844-point viewport | Core master width used | Spatial strategy |
|---|---:|---:|---|
| A · Command Cockpit | 444 pt, 53% | 132 pt | Continuous lower console with four instruments in opposing pairs. It puts the turn draft directly above the assembly and leaves the room uninterrupted behind the fixed telemetry. [Wireframe](wireframes/a.svg) |
| B · Tactical Arena | 460 pt, 55% | 120 pt | Widest-feeling playable floor. Floating initiative and telemetry give the room the edges. A shallow four-action row leads down to the isolated silhouette of the Core at the point of commitment. [Wireframe](wireframes/b.svg) |
| C · Cinematic Tactical Hybrid | 350 pt, 41% | 122 pt | A cinematic confrontation overlaps the top of the world. Initiative moves to the near-right margin. Staggered action wings follow the Core. [Wireframe](wireframes/c.svg) |

World, opportunity, Core, contextual actions, actor information, navigation is the reading order. The diagrams use a 47 pt top and 28 pt bottom study inset. Controls cluster in the lower quarter, with 44-point minimum inspectable touch envelopes and 8-point gaps where target neighbors permit. Character, Journal and Plan are access points for additional information. Longer narrative, rules and any actual action behavior remain outside this screen.
