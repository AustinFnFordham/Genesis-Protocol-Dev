"use strict";

const studies = document.querySelector(".studies");
const gallery = document.querySelector(".study-grid");
const widthPicker = document.getElementById("study-width");
const lightPicker = document.getElementById("study-light");
const textPicker = document.getElementById("study-text");
const readout = document.getElementById("study-actual");
const {element, sample} = window.GenesisObjectRenderer;
const objects = new Map(window.genesisObjects.objects.map(object => [object.key, object]));
const conventional = new Map(window.GenesisCollection.components.map(object => [object.key, object]));
const fixtures = Array.from(document.querySelectorAll("[data-object]"), node => ({
  node, key: node.dataset.object, options: JSON.parse(node.dataset.options)
}));

function addLegacyArt(node, key) {
  const {slices, width, height} = conventional.get(key);
  const dimensions = [height, width, height, width];
  const art = document.createDocumentFragment();
  for (const name of ["shadow", "housing", "well", "trim"]) {
    const layer = element("span", "legacy-plane");
    layer.setAttribute("aria-hidden", "true");
    const path = "../ui-02/assets/" + key + "/" + name;
    layer.style.setProperty("--plane-border", slices.map(side => side + "px").join(" "));
    layer.style.setProperty("--plane-cut", slices.map((side, index) => side / dimensions[index] * 100 + "%").join(" "));
    layer.style.setProperty("--plane-image", 'image-set(url("' + path + '@2x.png") 2x, url("' + path + '@3x.png") 3x)');
    art.append(layer);
  }
  node.prepend(art);
}

function render() {
  const enlarged = textPicker.checked;
  studies.classList.toggle("enlarged", enlarged);
  studies.style.setProperty("--preview-width", widthPicker.value + "px");
  const actual = Math.round(gallery.querySelector(".device").getBoundingClientRect().width);
  readout.value = actual === Number(widthPicker.value) ? "" : actual + " px available";
  for (const {node, key, options} of fixtures) {
    const item = sample(objects.get(key), {
      ...options,
      enlarged: enlarged && key !== "initiative",
      externalize: actual < 325,
      lighting: lightPicker.value
    });
    if (key === "initiative") {
      const label = element("span", "initiative-caption", "Initiative");
      item.append(label);
    }
    node.replaceChildren(item);
  }
}

addLegacyArt(document.querySelector(".rail"), "status");
for (const control of document.querySelectorAll(".quiet-control")) {
  const tertiary = control.classList.contains("quiet-control--tertiary");
  addLegacyArt(control, tertiary ? "tertiary" : "secondary");
}

for (const setting of [widthPicker, lightPicker, textPicker]) setting.addEventListener("change", render);
new ResizeObserver(render).observe(gallery.querySelector(".study"));
render();
