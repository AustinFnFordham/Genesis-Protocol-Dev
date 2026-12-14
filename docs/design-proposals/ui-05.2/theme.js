"use strict";

window.GenesisConsoleTheme = (() => {
  const {tokens, keys, core} = window.GenesisConsoleArt;
  const names = Object.keys(tokens.palettes);
  let current;
  let values;
  const images = new Map();

  function set(name) {
    current = names.includes(name) ? name : names[0];
    const root = document.documentElement;
    const palette = tokens.palettes[current];
    values = {
      ...tokens.shared,
      ...Object.fromEntries(Object.entries(tokens.roles).map(([group, roles]) => [
        group, Object.fromEntries(roles.map((role, index) => [role, palette[group][index]]))
      ])),
      ...(root.dataset.sceneLight === "separate" ? {} : {environment: palette.environment})
    };
    if (current === "mono") values.semantic = tokens.monochromeSemantics;
    root.dataset.theme = current;
    for (const [group, entries] of Object.entries(values)) {
      for (const [role, value] of Object.entries(entries)) {
        root.style.setProperty("--theme-" + group + "-" + role, value);
      }
    }
  }

  function uri(group, plane, source) {
    const id = [current, group, plane].join(":");
    if (!images.has(id)) {
      const svg = source.replace(/\{\{([a-z]+)\.([a-z]+)\}\}/g, (_, group, role) => values[group][role]);
      images.set(id, "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg));
    }
    return images.get(id);
  }

  function themeCore(node) {
    for (const image of node.querySelectorAll(".layer[data-layer]")) {
      const plane = image.dataset.layer;
      if (core[plane]) image.src = uri("core", plane, core[plane]);
    }
  }

  function key({label, glyph, family = "radial", side, state, plane, action, accessibleName, inspected = false}) {
    const button = document.createElement(inspected ? "div" : "button");
    button.className = "instrument-key";
    button.dataset.family = family;
    if (side) button.dataset.side = side;
    if (state) button.dataset.keyState = state;
    if (!inspected) {
      button.type = "button";
      button.dataset.touch = label;
      if (accessibleName) button.setAttribute("aria-label", accessibleName);
      if (action) button.addEventListener("click", action);
      else button.setAttribute("aria-disabled", "true");
    }
    const layers = document.createElement("span");
    layers.className = "key-layers";
    layers.setAttribute("aria-hidden", "true");
    for (const [name, template] of Object.entries(keys[family])) {
      if (plane && plane !== name) continue;
      const image = document.createElement("img");
      image.alt = "";
      image.draggable = false;
      image.dataset.keyLayer = name;
      image.src = uri(family, name, template);
      layers.append(image);
    }
    button.append(layers);
    if (!plane || plane === "native") {
      const native = document.createElement("span");
      native.className = "key-native";
      if (glyph) native.append(actionIcon(glyph, "key-glyph"));
      const words = document.createElement("span");
      words.className = "key-label";
      words.textContent = label;
      native.append(words);
      button.append(native);
    }
    if (plane) button.dataset.inspect = plane;
    return button;
  }

  set(new URLSearchParams(location.search).get("theme"));
  return {set, names, tokens, key, themeCore};
})();
