"use strict";

const viewport = document.getElementById("viewport");
const state = document.getElementById("state");
const light = document.getElementById("light");
const inspection = document.getElementById("inspect");
const grid = document.getElementById("candidate-screens");
const actual = document.getElementById("preview-actual");
const form = document.getElementById("owner-form");
const entries = Object.entries(window.cockpitLayouts.layouts);
const viewers = new Map();

function make(tag, text, className) {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
}

for (const [key, layout] of entries) {
  const card = make("figure", "", "cockpit-candidate");
  const title = make("figcaption");
  title.append(make("span", key.toUpperCase(), "candidate-letter"), make("h3", layout.name));
  const frame = make("iframe");
  frame.title = layout.name + " · Hask Meadow";
  const note = make("p", layout.note, "candidate-note");
  const links = make("div", "", "candidate-links");
  const open = make("a", "Open standalone");
  const image = make("a", "390 px capture");
  image.href = "evidence/" + key + "-draft.png";
  links.append(open, image);
  card.append(title, frame, note, links);
  grid.append(card);
  viewers.set(key, {frame, open});
}

function showActualSize() {
  const frame = viewers.values().next().value.frame;
  const {width, height} = frame.getBoundingClientRect();
  const size = Math.round(width) + " × " + Math.round(height);
  actual.value = size.replace(" × ", "x") === viewport.value ? "" : "Preview fits this window at " + size + " px.";
}

function refresh() {
  const [w, h] = viewport.value.split("x");
  grid.style.setProperty("--screen-width", w + "px");
  grid.style.setProperty("--screen-ratio", w + " / " + h);
  for (const [key, {frame, open}] of viewers) {
    const params = new URLSearchParams({layout: key, state: state.value, light: light.value});
    if (inspection.value !== "art") params.set(inspection.value, "1");
    const path = "screen.html?" + params.toString();
    if (frame.getAttribute("src") !== path) frame.src = path;
    open.href = path;
  }
  showActualSize();
}

for (const field of [viewport, state, light, inspection]) field.addEventListener("change", refresh);
form.addEventListener("submit", event => {
  event.preventDefault();
  const key = new FormData(form).get("direction");
  const direction = window.cockpitLayouts.layouts[key];
  const notes = document.getElementById("owner-notes").value.trim();
  const filename = "genesis-ui-04-owner-review.txt";
  const body = [
    "Genesis Protocol UI-04 · Owner review note", "Preferred study: " + key.toUpperCase() + " · " + direction.name,
    "Disposition: Direction preference for further study", "", notes
  ].join("\n");
  const url = URL.createObjectURL(new Blob([body], {type: "text/plain;charset=utf-8"}));
  const download = make("a");
  download.href = url;
  download.download = filename;
  download.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  document.getElementById("owner-result").textContent = "Review note prepared for " + direction.name + ".";
});
new ResizeObserver(showActualSize).observe(grid);
refresh();
