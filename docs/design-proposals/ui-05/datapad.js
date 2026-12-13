"use strict";

const byId = id => document.getElementById(id);
const {element, sample} = window.GenesisObjectRenderer;
const objects = new Map(window.genesisObjects.objects.map(object => [object.key, object]));
const fixtures = window.narrativeFixtures;
const params = new URLSearchParams(location.search);
const key = Object.hasOwn(fixtures, params.get("state")) ? params.get("state") : "exploration";
const fixture = fixtures[key];
const mode = params.get("mode");
const large = params.get("text") === "200";
const pad = byId("datapad");
const intent = byId("intent");
const readToggle = byId("read-toggle");
const writeToggle = byId("write-expand");
const dialog = byId("draft-dialog");
const hints = {Talk:"What do you say?", Inspect:"What do you look for?", Assess:"What do you want to understand?", Interact:"What do you try?", Move:"Where do you go?"};
const approaches = {Talk:"talk", Inspect:"inspect", Assess:"roll", Interact:"equip", Move:"move"};
const sceneReminders = {
  exploration:"The lantern is still lit.", dialogue:"The Warden waits for an answer.",
  reading:"You’re at the watch-post door.", interaction:"The relay is within reach.",
  discovery:"A second signal answers the relay.", decision:"The Warden waits at the door.",
  encounter:"The Warden blocks the doorway."
};
const eventGlyphs = {discovery:"force", check:"roll", outcome:"confirmed", item:"equip", quest:"plan", encounter:"warning"};
let expanded = Boolean(fixture.expanded) || mode === "reading";
let writing = mode === "entry" || mode === "keyboard";

pad.dataset.state = key;
if (large) pad.dataset.text = "large";
if (params.get("bounds") === "1") pad.dataset.bounds = "";
const isolatedPlane = params.get("layer");
if (["environment","character","atmosphere","marker"].includes(isolatedPlane)) pad.dataset.layer = isolatedPlane;
if (mode === "keyboard") pad.dataset.keyboard = "sample";
pad.dataset.entry = writing ? "open" : "rest";
intent.value = writing
  ? "Ask the Warden who else heard the second signal before I step inside."
  : fixture.draft || "";
if (writing) writeToggle.textContent = "Collapse entry";
writeToggle.setAttribute("aria-expanded", String(writing));
byId("story-mode").textContent = fixture.header;
byId("keyboard-context").textContent = sceneReminders[key];

function icon(name, style = "pad-icon") {
  return actionIcon(name, style);
}

function mountArt(id, object, options = {}) {
  const container = byId(id);
  container.replaceChildren(sample(objects.get(object), options));
  return container;
}

mountArt("identity", "token-player", {width:34, mini:true, level:0});
if (fixture.marker) {
  const marker = mountArt("landmark", fixture.marker.object, {width:fixture.marker.object === "spatial-marker" ? 50 : 52,
    label:fixture.marker.label, level:fixture.marker.owner ? .76 : .14});
  marker.hidden = false;
  if (fixture.marker.owner) marker.dataset.owner = "marker";
}
const core = mountArt("core", "core-facet", {
  width:132, label:"Review", glyphName:"review", sockets:true, enlarged:large,
  level:fixture.marker?.owner ? .14 : .88
});
if (!fixture.marker?.owner) core.dataset.owner = "core";
core.dataset.touch = "Command Core";

function createBeat(beat) {
  if (beat.kind === "narration") return element("p", "narrative", beat.text);

  if (beat.kind === "npc" || beat.kind === "player") {
    const speech = element("figure", "speech");
    speech.dataset.speaker = beat.kind;
    const caption = element("figcaption", "speaker");
    caption.append(icon("talk"), element("span", "", beat.who));
    const quotation = element("blockquote", "", beat.text);
    speech.append(caption, quotation);
    return speech;
  }

  const event = element("article", "beat");
  event.dataset.kind = beat.kind;
  const words = element("div");
  words.append(element("h2", "", beat.title), element("p", "", beat.text));
  event.append(icon(eventGlyphs[beat.kind]), words);
  return event;
}

function renderReading() {
  const story = byId("beats");
  const entries = fixture.beats.filter(beat => expanded || !beat.detail).map(createBeat);
  if (expanded) entries.push(...window.watchPostPassage.map(text => element("p", "narrative", text)));
  story.replaceChildren(...entries);
  pad.dataset.reading = expanded ? "expanded" : "normal";
  readToggle.textContent = expanded ? "Close reading" : "Read scene";
  readToggle.setAttribute("aria-expanded", String(expanded));
  byId("passage").scrollTop = 0;
}

renderReading();
readToggle.addEventListener("click", () => {
  if (pad.hasAttribute("data-keyboard")) {
    intent.blur();
    pad.removeAttribute("data-keyboard");
    byId("keyboard").hidden = true;
  }
  expanded = !expanded;
  renderReading();
});

for (const name of fixture.actions) {
  const option = element("button", "context-control");
  option.type = "button";
  option.dataset.touch = name;
  option.append(icon(approaches[name]), element("span", "", name));
  option.addEventListener("click", () => {
    intent.placeholder = hints[name];
    intent.focus();
  });
  byId("contexts").append(option);
}

function addAccess(wing, label, glyph) {
  const node = element(label === "Plan" ? "button" : "span", "access");
  node.dataset.access = label.toLowerCase();
  node.dataset.touch = label;
  node.append(icon(glyph), element("span", "", label));
  if (label === "Plan") {
    node.type = "button";
    node.addEventListener("click", showDraft);
  }
  byId(wing).append(node);
}

addAccess("left-wing", "Character", "guard");
addAccess("left-wing", "Inventory", "equip");
addAccess("right-wing", "Journal", "plan");
addAccess("right-wing", "Plan", "inspect");

if (large) {
  const passage = byId("passage");
  const access = element("div", "enlarged-access");
  access.append(byId("left-wing"), byId("right-wing"));
  passage.append(byId("contexts"), access);
}

function showDraft() {
  byId("draft-preview").textContent = intent.value.trim() || "The intent is still open.";
  dialog.showModal();
}

core.addEventListener("click", () => {
  if (intent.value.trim()) showDraft();
  else intent.focus();
});

writeToggle.addEventListener("click", () => {
  if (mode === "keyboard") {
    pad.removeAttribute("data-keyboard");
    byId("keyboard").hidden = true;
  }
  writing = !writing;
  pad.dataset.entry = writing ? "open" : "rest";
  writeToggle.textContent = writing ? "Collapse entry" : "Expand entry";
  writeToggle.setAttribute("aria-expanded", String(writing));
  if (writing) intent.focus();
});

if (mode === "keyboard") {
  const keyboard = byId("keyboard");
  keyboard.hidden = false;
  for (const keys of ["Q W E R T Y U I O P", "A S D F G H J K L", "⇧ Z X C V B N M ⌫"]) {
    const row = element("div", "keyboard-row");
    row.replaceChildren(...keys.split(" ").map(char => element("span", "", char)));
    keyboard.append(row);
  }
  const bottom = element("div", "keyboard-row keyboard-bottom");
  ["123", "Space", "Return"].forEach(char => bottom.append(element("span", "", char)));
  keyboard.append(bottom);
}

function adjustForViewport() {
  const view = window.visualViewport;
  const editing = document.activeElement === intent;
  if (view && editing && window.innerHeight - view.height > 90) {
    pad.style.setProperty("--actual-height", view.height + "px");
    pad.dataset.keyboard = "native";
  } else if (pad.dataset.keyboard === "native") {
    pad.style.removeProperty("--actual-height");
    pad.removeAttribute("data-keyboard");
  }
}

window.visualViewport?.addEventListener("resize", adjustForViewport);
intent.addEventListener("focus", () => { pad.dataset.focus = ""; adjustForViewport(); });
intent.addEventListener("blur", () => { pad.removeAttribute("data-focus"); adjustForViewport(); });
