"use strict";

const root = document.getElementById("cockpit");
const query = new URLSearchParams(location.search);
const layoutKey = Object.hasOwn(window.cockpitLayouts.layouts, query.get("layout")) ? query.get("layout") : "a";
const layout = window.cockpitLayouts.layouts[layoutKey];
const {element, sample} = window.GenesisObjectRenderer;
const objects = new Map(window.genesisObjects.objects.map(object => [object.key, object]));
const conventional = new Map(window.GenesisCollection.components.map(object => [object.key, object]));
const actors = {
  aero: {name: "Aero", hp: [42, 58], key: "token-player"},
  wick: {name: "Wick", hp: [46, 52], key: "token-ally"},
  warden: {name: "Warden", key: "token-hostile"}
};
const states = {
  normal: {label: "Review", glyph: "review"},
  selected: {label: "Review", glyph: "review", select: true},
  target: {label: "Review", glyph: "review", select: true, target: true},
  ready: {label: "Submit", glyph: "submit", select: true, target: true, ready: true},
  draft: {label: "Review", glyph: "review", select: true, target: true, draft: true},
  combination: {label: "Review", glyph: "review", select: true, target: true, event: "combo-seal"},
  guard: {label: "Review", glyph: "review", select: true, target: true, event: "guard"}
};
const stateKey = Object.hasOwn(states, query.get("state")) ? query.get("state") : "draft";
const state = states[stateKey];
const light = {off: "Off", all: "All Accents"}[query.get("light")] || "One Focal Cue";
const focusOwner = state.event ? "event" : "core";
const reviewWidth = window.cockpitLayouts.reference[0];
const reviewHeight = window.cockpitLayouts.reference[1];
const controls = [
  ["Move", "move", "secondary"], ["Strike", "attack", "secondary"],
  ["Guard", "guard", "secondary"], ["Force", "force", "tertiary"]
];
const access = [["Character", "equip"], ["Journal", "plan"], ["Plan", "inspect"]];

root.dataset.layout = layoutKey;
root.dataset.state = stateKey;
root.dataset.light = light;
if (query.get("bounds") === "1") root.dataset.bounds = "";
if (query.get("diagram") === "1") root.dataset.diagram = "";
document.title = "Genesis Protocol · " + layout.name;

function place(node, y, x) {
  node.style.setProperty("--at-y", y / reviewHeight * 100 + "%");
  if (x !== undefined) node.style.setProperty("--at-x", x / reviewWidth * 100 + "%");
  return node;
}

function band(node, y, height) {
  place(node, y);
  node.style.setProperty("--band-height", height / reviewHeight * 100 + "%");
  return node;
}

function drawing(tag, attributes) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  return node;
}

function makeFloor() {
  const field = band(element("div", "battlefield"), ...layout.world);
  field.dataset.region = "Battlefield";
  const image = element("img", "room-image");
  image.src = "../ui-02/scenes/current-room.webp";
  image.alt = "A lantern lights the floor just inside the open watch-post door.";
  const grid = drawing("svg", {class: "floor-grid", viewBox: "0 0 390 290", preserveAspectRatio: "none", "aria-hidden": "true"});
  const rays = [];
  const edges = [];
  for (let column = -6; column <= 6; column++) {
    rays.push("M" + (195 + column * 25) + " 0L" + (195 + column * 60) + " 290");
  }
  for (const y of [0, 28, 62, 103, 152, 212, 285]) edges.push("M0 " + y + "H390");
  grid.append(drawing("path", {d: [...rays, ...edges].join(" ")}));
  field.append(image, grid);
  root.append(field);
}

function makeCinema() {
  if (!layout.cinema) return;
  const shot = band(element("div", "cinematic"), ...layout.cinema);
  const photo = element("div", "cinematic-crop");
  const image = element("img");
  image.src = "../ui-00/evidence/cockpit.webp";
  image.alt = "From the original Genesis concept, Aero faces the Warden across the lantern-lit threshold.";
  photo.append(image);
  shot.append(photo);
  root.append(shot);
}

function makeHeader() {
  const header = place(element("header", "location"), layout.heading);
  const title = element("div", "location-title");
  title.append(element("p", "location-kicker", "Watch post"), element("h1", null, "Hask Meadow"));
  const phase = element("div", "phase");
  phase.append(actionIcon("guard", "phase-icon"), element("span", null, "Combat"));
  header.append(title, phase);
  root.append(header);
}

function makeActorTelemetry(id) {
  const actor = actors[id];
  const display = element("div", "actor-stat");
  display.dataset.actor = id;
  const badge = sample(objects.get(actor.key), {width: 39, mini: true, level: 0, lighting: light});
  badge.classList.add("actor-badge");
  badge.setAttribute("aria-hidden", "true");
  const read = element("div", "actor-read");
  const name = element("strong", null, actor.name);
  const health = element("div", "health");
  const meter = element("meter", "health-meter");
  meter.min = 0;
  meter.max = actor.hp[1];
  meter.value = actor.hp[0];
  meter.setAttribute("aria-label", actor.name + " health");
  health.append(element("span", "health-number", "HP " + actor.hp.join("/")), meter);
  read.append(name, health);
  if (id === "aero") {
    const force = element("div", "force");
    const pips = element("span", "force-pips");
    pips.setAttribute("aria-hidden", "true");
    for (let index = 0; index < 5; index++) {
      const pip = element("i");
      if (index < 3) pip.dataset.full = "";
      pips.append(pip);
    }
    force.append(element("span", null, "Force 3/5"), pips);
    read.append(force);
  }
  display.append(badge, read);
  return display;
}

function makeTelemetry() {
  const rail = place(element("section", "telemetry"), layout.stats);
  rail.setAttribute("aria-label", "Player and ally telemetry");
  rail.append(makeActorTelemetry("aero"), makeActorTelemetry("wick"));
  root.append(rail);
  const order = place(element("div", "initiative"), layout.initiative.y, layout.initiative.x);
  order.dataset.axis = layout.initiative.style;
  order.append(element("strong", "initiative-title", "Initiative"));
  const queue = element("ol", "initiative-queue");
  for (const [index, id] of ["aero", "wick", "warden"].entries()) {
    const entry = element("li", null, actors[id].name);
    entry.dataset.actor = id;
    if (index === 0) {
      entry.dataset.current = "";
      entry.setAttribute("aria-current", "step");
    }
    queue.append(entry);
  }
  order.append(queue);
  root.append(order);
}

function addPiece(placement) {
  const {id, x, y} = placement;
  const actor = actors[id];
  const pin = place(element("figure", "piece"), y, x);
  pin.dataset.actor = id;
  let actorState;
  if (id === "aero" && state.select) actorState = "Selected";
  if (id === "warden" && state.target) actorState = "Targeted";
  if (id === "wick" && stateKey === "guard") actorState = "Marked";
  if (actorState) pin.dataset.mark = actorState.toLowerCase();
  const figure = sample(objects.get(actor.key), {
    width: id === "warden" ? 68 : 64, actorState, lighting: light,
    level: .14, caption: actorState === "Marked" ? "Guarded" : actorState
  });
  figure.querySelector(".object-art").dataset.touch = actor.name;
  pin.append(figure);
  root.append(pin);
}

function makeBrief() {
  const objective = place(element("div", "objective"), layout.objective);
  objective.append(element("span", null, "Objective"), element("strong", null, "Hold the doorway"));
  const beat = place(element("p", "beat", "The Warden bars the shed door."), layout.beat);
  root.append(objective, beat);
}

function makeEvent() {
  if (!state.draft && !state.event && !state.ready) return;
  const event = place(element("div", "event"), layout.event, 195);
  if (state.draft) {
    event.dataset.kind = "draft";
    event.append(element("small", null, "Turn draft"));
    const sequence = element("div", "sequence");
    sequence.append(actionIcon("move", "hud-glyph"), element("span", null, "Move"),
      actionIcon("next", "hud-glyph sequence-direction"), actionIcon("guard", "hud-glyph"), element("span", null, "Guard"));
    event.append(sequence);
  } else if (state.ready) {
    event.dataset.kind = "draft";
    event.append(element("small", null, "Turn plan"), element("strong", null, "Ready to submit"));
  } else {
    event.dataset.kind = "outcome";
    const inScene = sample(objects.get(state.event), {
      width: stateKey === "guard" ? 56 : 60,
      mini: true, level: .88, lighting: light
    });
    inScene.dataset.owner = focusOwner;
    const receipt = element("div", "event-text");
    receipt.append(element("small", null, "Last exchange"), element("strong", null, stateKey === "guard" ? "Wick held guard" : "Combination confirmed"));
    event.append(inScene, receipt);
  }
  root.append(event);
}

function attachRaster(node, key) {
  const {slices, width, height} = conventional.get(key);
  const axes = [height, width, height, width];
  for (const name of ["shadow", "housing", "well", "trim"]) {
    const part = element("span", "raster-plane");
    part.setAttribute("aria-hidden", "true");
    const path = "../ui-02/assets/" + key + "/" + name;
    part.style.setProperty("--rim-size", slices.map(value => value + "px").join(" "));
    part.style.setProperty("--rim-cut", slices.map((value, index) => value / axes[index] * 100 + "%").join(" "));
    part.style.setProperty("--rim-texture", 'image-set(url("' + path + '@2x.png") 2x, url("' + path + '@3x.png") 3x)');
    node.append(part);
  }
}

function makeDock() {
  root.append(element("div", "dock-surface"));
  const core = place(element("div", "core"), layout.core.y, layout.core.x);
  core.dataset.touch = "Command Core";
  core.style.setProperty("--core-size", layout.core.size + "px");
  core.append(sample(objects.get("core-facet"), {
    width: layout.core.size, label: state.label, glyphName: state.glyph, sockets: true,
    level: focusOwner === "core" ? .88 : .14, lighting: light
  }));
  if (focusOwner === "core") core.dataset.owner = focusOwner;
  root.append(core);
  controls.forEach(([label, icon, housing], index) => {
    const [x, y] = layout.actions[index];
    const action = place(element("div", "command"), y, x);
    action.dataset.touch = label;
    action.dataset.action = icon;
    attachRaster(action, housing);
    const face = element("span", "command-content");
    face.append(actionIcon(icon, "hud-glyph"), element("span", "command-label", label));
    action.append(face);
    if (icon === "force") {
      action.dataset.unavailable = "";
      action.append(element("small", null, "Unavailable"));
    }
    root.append(action);
  });
  access.forEach(([label, icon], index) => {
    const option = place(element("div", "access-point"), layout.accessY, layout.access[index]);
    option.dataset.touch = label;
    option.append(actionIcon(icon, "hud-glyph"), element("span", null, label));
    root.append(option);
  });
}

function annotate() {
  if (!root.hasAttribute("data-diagram")) return;
  const labels = [
    ["1 · World and tactical situation", layout.world[0] + layout.world[1] * .39, 103],
    ["2 · Interaction opportunity", layout.objective + 38, 112],
    ["3 · Primary Core", layout.core.y - 12, 195],
    ["4 · Contextual actions", layout.actions[1][1] - 41, 284],
    ["5 · Character and resources", layout.stats + 9, 190],
    ["6 · Supporting access", layout.accessY - 20, 195]
  ];
  for (const [label, y, x] of labels) {
    root.append(place(element("span", "diagram-label", label), y, x));
  }
  for (const [y, label] of [[layout.world[0], "Field start"], [layout.world[0] + layout.world[1], "Field end"]]) {
    root.append(place(element("div", "diagram-line", label), y));
  }
}

makeCinema();
makeFloor();
makeHeader();
makeTelemetry();
makeBrief();
for (const placement of layout.actors) addPiece(placement);
makeEvent();
makeDock();
annotate();
