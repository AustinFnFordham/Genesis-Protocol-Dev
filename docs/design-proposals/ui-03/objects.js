"use strict";

const catalog = window.genesisObjects;
const objects = new Map(catalog.objects.map(object => [object.key, object]));
const cores = catalog.objects.filter(object => object.batch === "core");
const actors = catalog.objects.filter(object => object.batch === "tactical");
const facet = objects.get("core-facet");
const groups = new Map([
  ["spatial", "Spatial markers"],
  ["instruments", "Dice, telemetry and ability housings"],
  ["feedback", "Combat feedback"],
  ["resolution", "Combinations and encounter frames"]
]);
const {element, sample} = window.GenesisObjectRenderer;
const presentations = {Roll: "roll", Review: "review", Submit: "submit", Complete: "confirmed"};
const names = {
  "material-b": "Finish B ceramic", "identity-socket": "Identity socket", "condition-socket": "Condition socket",
  sockets: "Optional status sockets", "nameplate": "Nameplate seat", emission: "Emitter mask", trim: "Decorative trim",
  native: "Native content", assembled: "Assembled", exploded: "Exploded anatomy", finishes: "Finish A / B"
};
const byId = id => document.getElementById(id);

function addSelect(parent, id, label, values, initial, changed) {
  const wrapper = element("label", null, label);
  const select = element("select");
  select.id = id;
  select.replaceChildren(...values.map(value => {
    const data = typeof value === "string" ? [value, value] : value;
    const option = element("option", null, data[1]);
    option.value = data[0];
    return option;
  }));
  select.value = initial;
  select.addEventListener("change", changed);
  wrapper.append(select);
  parent.append(wrapper);
  return select;
}

function titleFor(layer) {
  return names[layer] || layer.replaceAll("-", " ").replace(/^./, first => first.toUpperCase());
}

function card(object, options, inCollection) {
  const article = element("article", "specimen-card");
  article.dataset.card = object.key;
  const mount = element("div", "mount");
  mount.append(sample(object, options));
  const copy = element("div", "card-copy");
  copy.append(element(inCollection ? "h4" : "h3", null, object.name));
  copy.append(element("p", null, object.description));
  if (!inCollection) copy.append(element("small", null, "168 × 168 reference"));
  if (inCollection) {
    const jump = element("button", null, "Inspect layers");
    jump.setAttribute("aria-label", "Inspect layers for " + object.name);
    jump.type = "button";
    jump.addEventListener("click", () => {
      inspectionObject.value = object.key;
      setLayers();
      location.hash = "inspector";
      inspectionObject.focus({preventScroll: true});
    });
    copy.append(jump);
  }
  article.append(mount, copy);
  return article;
}

const coreControls = byId("core-controls");
const corePresentation = addSelect(coreControls, "core-presentation", "Central presentation", Object.keys(presentations), "Roll", renderCore);
const coreState = addSelect(coreControls, "core-state", "Core appearance", catalog.modes, "Focused", renderCore);
const coreFinish = addSelect(coreControls, "core-finish", "Core material", [["A", "A · Ceramic face"], ["B", "B · Coupon texture"]], "A", renderCore);
const coreSockets = addSelect(coreControls, "core-sockets", "Status sockets", [["off", "Hide"], ["on", "Show"]], "off", renderCore);

function renderCore() {
  const options = {
    label: corePresentation.value, glyphName: presentations[corePresentation.value],
    finish: coreFinish.value, sockets: coreSockets.value === "on", enlarged: readSize.value === "200"
  };
  byId("core").classList.toggle("enlarged", options.enlarged);
  byId("core-grid").replaceChildren(...cores.map(object => card(object, {...options, state: coreState.value}, false)));
  byId("state-strip").replaceChildren(...catalog.modes.map(state => {
    const cell = element("div", "state-cell");
    cell.append(sample(facet, {width: 84, state, mini: true}), element("span", null, state));
    return cell;
  }));
}

const tactical = byId("tactical-controls");
const tokenSize = addSelect(tactical, "tactical-size", "Piece size", ["48", "56", "64"], "56", renderTactical);
const lighting = addSelect(tactical, "tactical-light", "Illumination", ["One Focal Cue", "Off", "All Accents"], "One Focal Cue", renderTactical);
const tokenState = addSelect(tactical, "tactical-state", "Static overlays", ["Fixture", "Identity only", "Selection", "Targeting", "Condition"], "Fixture", renderTactical);
const readSize = addSelect(tactical, "reading-size", "Specimen text", [["100", "100%"], ["200", "200%"]], "100", renderAll);

function renderTactical() {
  const plate = byId("tactical-plate");
  const enlarged = readSize.value === "200";
  const indexOfFocus = tokenState.value === "Targeting" ? 2 : tokenState.value === "Condition" ? 1 : 0;
  const actorStates = {
    Fixture: ["Selected", "Marked", "Targeted", "Neutral"],
    "Identity only": ["", "", "", ""],
    Selection: ["Selected", "", "", ""],
    Targeting: ["", "", "Targeted", ""],
    Condition: ["", "Marked", "", ""]
  };
  plate.classList.toggle("enlarged", enlarged);
  plate.replaceChildren(...actors.map((actor, index) => {
    const actorState = actorStates[tokenState.value][index];
    return sample(actor, {
      width: Number(tokenSize.value),
      actorState,
      caption: actorState,
      level: actorState && index === indexOfFocus ? .68 : .14,
      lighting: lighting.value,
      enlarged
    });
  }));
}

const inspectors = byId("inspector-controls");
const inspectionObject = addSelect(inspectors, "inspect-object", "Object", catalog.objects.map(item => [item.key, item.name]), facet.key, setLayers);
const inspectionLayer = addSelect(inspectors, "inspect-layer", "View", ["assembled"], "assembled", renderInspector);
const inspectionAppearance = addSelect(inspectors, "inspect-appearance", "Reading surface", [["art", "Registered artwork"], ["native", "Native fallback"]], "art", renderInspector);

function setLayers() {
  const object = objects.get(inspectionObject.value);
  const layerNames = ["assembled", "exploded", "native"];
  if (object.layers.some(layer => layer.name === "material-b")) layerNames.push("finishes");
  layerNames.push(...object.layers.map(layer => layer.name));
  inspectionLayer.replaceChildren(...layerNames.map(name => {
    const option = element("option", null, titleFor(name));
    option.value = name;
    return option;
  }));
  renderInspector();
}

function renderInspector() {
  const object = objects.get(inspectionObject.value);
  const mode = inspectionLayer.value;
  const plate = byId("inspector-plate");
  const options = {
    actorState: "Marked", state: "Focused", sockets: true,
    layer: mode, width: object.width,
    enlarged: readSize.value === "200",
    fallback: inspectionAppearance.value === "native" && mode === "assembled",
    externalize: narrow.matches
  };
  plate.classList.toggle("enlarged", options.enlarged);
  if (mode === "exploded" || mode === "finishes") {
    const exploded = element("div", "exploded");
    const cells = mode === "exploded"
      ? [...object.layers.map(layer => layer.name), "native"].map(layer => [{layer}, titleFor(layer)])
      : [[{layer: "assembled", finish: "A"}, "A · Ceramic face"], [{layer: "assembled", finish: "B"}, "B · Coupon texture"]];
    for (const [spec, legend] of cells) {
      const figure = element("figure");
      const width = mode === "exploded" ? Math.min(object.width, 112) : options.width;
      figure.append(sample(object, {...options, ...spec, width, enlarged: mode === "exploded" || options.enlarged}),
        element("figcaption", null, legend));
      exploded.append(figure);
    }
    plate.replaceChildren(exploded);
  } else {
    plate.replaceChildren(sample(object, options));
  }
  byId("inspector-meta").textContent = object.name + " · " + object.width + " × " + object.height
    + " reference · " + object.layers.length + " independent asset planes";
}

function renderCollection() {
  const enlarged = readSize.value === "200";
  byId("collection-groups").classList.toggle("enlarged", enlarged);
  const families = [];
  for (const [batch, label] of groups) {
    const section = element("section", "family-group");
    section.dataset.batch = batch;
    const title = element("h3", null, label);
    const grid = element("div", "object-grid");
    const specimens = catalog.objects.filter(object => object.batch === batch);
    grid.replaceChildren(...specimens.map(object => card(object, {enlarged, externalize: frameMeasure.matches}, true)));
    section.append(title);
    if (batch === "resolution") {
      const spine = objects.get("combo-spine");
      const examples = element("div", "sequence-examples");
      const options = {enlarged, externalize: frameMeasure.matches};
      examples.append(
        sample(spine, {...options, level: 0, label: "Proposed sequence", proposed: true}),
        sample(spine, {...options, level: .68, label: "Combination confirmed"})
      );
      section.append(examples);
    }
    section.append(grid);
    families.push(section);
  }
  byId("collection-groups").replaceChildren(...families);
}

function renderAll() {
  renderCore();
  renderTactical();
  renderCollection();
  renderInspector();
}

const narrow = matchMedia("(max-width: 430px)");
const frameMeasure = matchMedia("(max-width: 670px)");
narrow.addEventListener("change", renderInspector);
frameMeasure.addEventListener("change", renderCollection);
byId("hero-object").append(sample(facet, {state: "Focused", sockets: true}));
setLayers();
renderAll();
