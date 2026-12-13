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
const states = {
  Dormant: {light: 0, label: "Dormant"},
  Available: {light: .14, label: "Available", outline: "available"},
  Focused: {light: .88, label: "Focused", outline: "focus"},
  Unavailable: {light: 0, label: "Unavailable", outline: "unavailable"}
};
const presentations = {Roll: "roll", Review: "review", Submit: "submit", Complete: "confirmed"};
const meanings = {
  guard: "Guard held", damage: "Damage taken", healing: "Healing received", critical: "Critical outcome",
  resist: "Resisted", status: "Condition applied", force: "Force spent", select: "Selected"
};
const names = {
  "material-b": "Finish B ceramic", "identity-socket": "Identity socket", "condition-socket": "Condition socket",
  sockets: "Optional status sockets", "nameplate": "Nameplate seat", emission: "Emitter mask", trim: "Decorative trim",
  native: "Native content", assembled: "Assembled", exploded: "Exploded anatomy", finishes: "Finish A / B"
};
const icons = {
  roll: "M12 2 21 7L21 17 12 22 3 17V7Z M12 2v10l9-5m-9 5-9-5m9 5v10 M3 17l9-5 9 5",
  review: "M7 3h10l3 3v15H4V3h3m10 0v4h3M7 11h10m-10 4h10m-10 4h5",
  submit: "M3 7h18v13H3ZM7 12l5 4 5-4M12 3v8m-3-3 3 3 3-3",
  confirmed: "m5 12 4 4L19 6M8 3H4v4m12-4h4v4M4 17v4h4m12-4v4h-4",
  player: "M12 2 15 9 22 12 15 15 12 22 9 15 2 12 9 9Z M12 8v8 M8 12h8",
  ally: "M4 17 12 8l8 9M6 9l6-6 6 6m-7 9h2",
  hostile: "M4 5h16l-2 10-6 5-6-5Z M8 10l4 4 4-4",
  neutral: "M12 3 20 8v8l-8 5-8-5V8ZM9 12h6",
  pin: "M6 10a6 6 0 1 1 12 0c0 4-6 10-6 10s-6-6-6-10Zm6 0h.01",
  charge: "M10 3 4 14h7l-2 7 11-12h-7l3-6",
  condition: "M12 3 21 12 12 21 3 12ZM12 8v5m0 3h.01",
  guard: "M12 3c3 2 5 3 8 3v6c0 4-3 7-8 10-5-3-8-6-8-10V6c3 0 5-1 8-3Zm-4 9 3 3 5-6",
  damage: "M15 2 6 12l5 1-2 9 9-12-5-1Z",
  heal: "M10 4h4v6h6v4h-6v6h-4v-6H4v-4h6Z",
  critical: "m12 2 2.5 6 6.5-1.5-3.5 5.5 3.5 5.5-6.5-1.5L12 22l-2.5-6L3 17.5 6.5 12 3 6.5 9.5 8Z",
  resist: "m6 5 4 7-4 7M18 5l-4 7 4 7M11 5h2m-2 14h2",
  selected: "M4 8V4h4m8 0h4v4M4 16v4h4m8 0h4v-4m-11-4 2 2 4-5",
  combo: "m8 3 5 5-5 5-5-5Zm8 8 5 5-5 5-5-5Zm-5 1 2 1",
  target: "M5 8V5h3m8 0h3v3m0 8v3h-3m-8 0H5v-3m7-8v8m-4-4h8"
};

const byId = id => document.getElementById(id);

function element(tag, className, value) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (value !== undefined) node.textContent = value;
  return node;
}

function glyph(name) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  node.setAttribute("viewBox", "0 0 24 24");
  node.setAttribute("class", "glyph");
  node.setAttribute("aria-hidden", "true");
  const line = document.createElementNS(node.namespaceURI, "path");
  line.setAttribute("d", icons[name]);
  node.append(line);
  return node;
}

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

function artworkLayer(layer, decoration, opacity) {
  const image = element("img", "layer");
  image.src = layer.path;
  image.alt = "";
  image.draggable = false;
  image.dataset.layer = layer.name;
  if (decoration) image.dataset.decoration = "";
  if (opacity !== undefined) image.style.opacity = opacity;
  return image;
}

function emission(level, mode) {
  if (level === 0 || mode === "Off") return 0;
  if (mode === "All Accents") return Math.max(level, .48);
  return level;
}

function showLayer(name, options) {
  if (name === "material-b") return options.finish === "B";
  if (name === "sockets") return options.sockets;
  if (name === "selection") return options.actorState === "Selected";
  if (name === "status" || name === "condition-socket") return options.actorState === "Marked";
  if (name === "targeting") return options.actorState === "Targeted";
  return true;
}

function addNative(art, object, options) {
  const native = element("div", "native");
  if (options.glyphName) native.append(glyph(options.glyphName));
  if (object.key === "resource-gauge") {
    const marks = element("span", "reserve-ticks");
    marks.setAttribute("aria-hidden", "true");
    for (const index of [0, 1, 2, 3, 4]) {
      const mark = element("i");
      if (index < 3) mark.dataset.filled = "";
      marks.append(mark);
    }
    native.append(marks);
    if (!options.enlarged) native.append(element("span", "native-label", "3/5"));
  } else if (options.inline && options.label) {
    native.append(element("span", "native-label", options.label));
  }
  if (object.key === "combo-spine") {
    native.classList.add("combo-ink");
    const sockets = element("span", "sequence-sockets");
    sockets.setAttribute("aria-hidden", "true");
    for (const name of ["selected", "guard", "confirmed"]) {
      const mark = element("span", "sequence-slot");
      if (!options.proposed) mark.append(glyph(name));
      sockets.append(mark);
    }
    native.append(sockets);
  }
  if (native.childElementCount) art.append(native);
  if (options.actorState === "Marked" && options.layer !== "native") {
    const condition = element("div", "native condition-ink");
    condition.append(glyph("condition"));
    art.append(condition);
  }
}

function sample(object, spec = {}) {
  const wrap = element("div", "object-sample");
  const art = element("div", "object-art");
  const options = {finish: "A", lighting: "One Focal Cue", level: .14, layer: "assembled", ...spec};
  if (object.batch !== "tactical") delete options.actorState;
  const width = options.width || object.width;
  const label = options.label || meanings[object.key] || object.label;
  const external = options.enlarged && object.key === "resource-gauge" ? label + " 3/5" : label;
  const isCore = object.batch === "core";
  const state = isCore ? states[options.state] : null;
  const contain = object.registration.protectedWell !== null;
  const inline = isCore || ["die", "initiative", "combo-spine", "encounter", "resolution"].includes(object.key);
  const largePanel = ["combo-spine", "encounter", "resolution"].includes(object.key);
  art.style.setProperty("--object-width", width + "px");
  art.style.setProperty("--object-ratio", object.width + " / " + object.height);
  if (object.registration.anchor[0] !== object.width / 2) {
    art.style.setProperty("--ax", object.registration.anchor[0] / object.width * 100 + "%");
  }
  if (object.registration.anchor[1] !== object.height / 2) {
    art.style.setProperty("--ay", object.registration.anchor[1] / object.height * 100 + "%");
  }
  art.dataset.key = object.key;
  if (isCore) art.dataset.core = "";
  const assembled = options.layer === "assembled";
  const native = assembled || options.layer === "native";
  const liveInside = inline && !options.mini && !options.enlarged && !(largePanel && options.externalize);
  const decoration = new Set(["trim", "faction", "emission", "selection", "status", "targeting", "sockets", "nameplate"]);
  if (!options.fallback) {
    for (const plane of object.layers) {
      if (assembled && !showLayer(plane.name, options)) continue;
      if (!assembled && plane.name !== options.layer) continue;
      const opacity = assembled && plane.name === "emission"
        ? emission(state ? state.light : options.level, options.lighting) : undefined;
      art.append(artworkLayer(plane, decoration.has(plane.name), opacity));
    }
  }
  if (native && state?.outline) art.classList.add("frame-" + state.outline);
  if (options.fallback && contain) wrap.classList.add("sample-fallback");
  if (!assembled) art.dataset.inspect = "true";
  if (native) {
    addNative(art, object, {
      ...options,
      glyphName: options.glyphName || object.glyph,
      inline: liveInside,
      label
    });
  }
  wrap.append(art);
  if (native && !liveInside && !options.mini && label) wrap.append(element("span", "external-label", external));
  if (native && options.caption) wrap.append(element("span", "object-state", options.caption));
  return wrap;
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
