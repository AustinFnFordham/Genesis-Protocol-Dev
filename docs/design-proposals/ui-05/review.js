"use strict";

const get = id => document.getElementById(id);
const make = (tag, text) => {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  return node;
};
const stage = get("specimen-frame");
const phone = get("phone");
const state = get("state");
const size = get("viewport");
const entry = get("entry");
const text = get("text");
const inspect = get("inspection");

for (const [key, fixture] of Object.entries(window.narrativeFixtures)) {
  const item = make("option", fixture.label);
  item.value = key;
  state.append(item);
}

function readSize() {
  const {width,height} = phone.getBoundingClientRect();
  get("actual").value = Math.round(width) + " × " + Math.round(height);
}

function refresh() {
  const [w,h] = size.value.split("x");
  stage.style.setProperty("--frame-width", w + "px");
  stage.style.setProperty("--frame-ratio", w + " / " + h);
  const query = new URLSearchParams({state:state.value, mode:entry.value, text:text.value});
  if (inspect.value === "bounds") query.set("bounds","1");
  else if (inspect.value !== "composed") query.set("layer",inspect.value);
  const url = "screen.html?" + query.toString();
  if (phone.getAttribute("src") !== url) phone.src = url;
  get("open-screen").href = url;
  get("mode-note").hidden = entry.value !== "keyboard";
  readSize();
}

inspect.addEventListener("change", () => {
  if (inspect.value === "marker" && !window.narrativeFixtures[state.value].marker) state.value = "interaction";
});
for (const control of [state,size,entry,text,inspect]) control.addEventListener("change", refresh);
new ResizeObserver(readSize).observe(phone);

const decision = get("decision-form");
decision.addEventListener("submit", event => {
  event.preventDefault();
  const choice = new FormData(decision).get("decision");
  const body = ["Genesis UI-05 · Narrative Datapad owner review", choice, "", get("owner-note").value.trim()].join("\n");
  const url = URL.createObjectURL(new Blob([body], {type:"text/plain;charset=utf-8"}));
  const download = make("a");
  download.href = url;
  download.download = "genesis-ui-05-owner-review.txt";
  download.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  get("note-result").value = "Review note prepared.";
});

refresh();
