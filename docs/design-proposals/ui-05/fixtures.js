"use strict";

window.narrativeFixtures = {
  exploration: {
    label: "Ordinary exploration", header: "Scene",
    actions: ["Talk", "Inspect", "Assess"],
    beats: [{kind:"narration",text:"Lamplight spills across the threshold. Inside, the relay clicks twice."}]
  },
  dialogue: {
    label: "Character-focused dialogue", header: "Dialogue",
    actions: ["Talk", "Assess"],
    marker: {object:"token-hostile", label:"Warden", owner:false},
    beats: [
      {kind:"npc", who:"Warden", text:"“Leave the door open. We’re being watched.”"},
      {kind:"player", who:"Aero", text:"“Who else heard the signal?”"}
    ]
  },
  reading: {
    label: "Expanded narrative reading", header: "Scene", expanded: true,
    actions: ["Inspect", "Assess", "Move"],
    beats: [{kind:"narration",text:"Lamplight spills across the threshold. Inside, the relay clicks twice."}]
  },
  interaction: {
    label: "Environmental interaction", header: "Scene",
    actions: ["Inspect", "Interact", "Move"],
    marker: {object:"spatial-marker", label:"Relay", owner:true},
    beats: [
      {kind:"narration",text:"Light catches a loose contact on the relay."},
      {kind:"check",title:"Assess the relay",text:"A closer look could trace the signal."}
    ]
  },
  discovery: {
    label: "Significant discovery", header: "Discovery",
    actions: ["Inspect", "Interact", "Talk"],
    marker: {object:"spatial-marker",label:"Relay",owner:true},
    beats: [
      {kind:"discovery",title:"A second signal",text:"The pulse repeats from beneath the floorboards."},
      {kind:"item",detail:true,title:"Brass relay key",text:"Recovered from the relay housing."},
      {kind:"quest",detail:true,title:"Follow the second signal",text:"Journal updated."}
    ]
  },
  decision: {
    label: "Player decision opportunity", header: "Decision",
    actions: ["Talk", "Assess", "Move"],
    draft: "Ask who else heard the signal.",
    beats: [
      {kind:"narration",text:"The Warden steps back, keeping one hand on the latch."},
      {kind:"outcome",title:"The doorway is clear",text:"Wick holds back to give you room."}
    ]
  },
  encounter: {
    label: "Encounter trigger", header: "Encounter",
    actions: ["Talk", "Assess", "Move"],
    marker: {object:"token-hostile",label:"Warden",owner:false},
    beats: [
      {kind:"narration",text:"The Warden’s hand closes around the latch. The relay falls silent."},
      {kind:"encounter",title:"Encounter imminent",text:"The Warden blocks the doorway."}
    ]
  }
};

window.watchPostPassage = [
  "The lantern has burned low enough to leave a ring of soot on the timber above it. Warm light catches the edge of a folded cloth and the copper face of the relay.",
  "Wick stops just short of the step. Beyond the door, the Warden waits with a hand on the latch. The wind pushes at the door, and he lets it move a little before he steadies it.",
  "The relay clicks again. A second pulse answers it from somewhere under the boards. Neither sound is loud enough to carry past the trees.",
  "You have a clear view of the room from here. The door is open and Wick is close enough to hear you. The Warden waits for you to speak."
];
