"use strict";

(() => {
  const get = id => document.getElementById(id);
  const theme = window.GenesisConsoleTheme;
  const {palettes} = theme.tokens;
  const families = [
    ["inset", "Inset mechanical", "A deep, even bearing with a restrained keycap."],
    ["cartridge", "Raised cartridge", "A stepped lip stands proud of the mounting plate."],
    ["radial", "Radial / faceted", "The angled inner edge follows the Core. Selected for this composition."]
  ];
  const states = [
    ["Warning", "warning", "warning"], ["Discard", "discard", "destructive"], ["Confirmed", "confirmed", "confirmed"],
    ["Focus", "inspect", "focus"], ["Disabled", "disabled", "disabled"]
  ];

  function node(tag, className, label) {
    const item = document.createElement(tag);
    item.className = className;
    if (label !== undefined) item.textContent = label;
    return item;
  }

  function renderKeys() {
    theme.set(get("theme").value);
    const plane = get("layer").value;
    const rack = get("key-study");
    rack.replaceChildren();
    for (const [family, name, caption] of families) {
      const card = node("article", "key-card");
      card.append(theme.key({label:"Inspect", glyph:"inspect", family, plane, inspected:true}),
        node("h3", "", name), node("p", "", caption));
      rack.append(card);
    }
  }

  function renderPortrait() {
    const chosen = get("view").value;
    const [width, height] = get("size").value.split("x");
    const options = {
      view:chosen === "character" ? "reading" : chosen,
      case:chosen === "sequencer" ? "complex" : chosen === "revision" ? "revision" : "interpreted",
      theme:get("theme").value,
      text:get("text").value,
      lighting:get("lighting").value,
      safe:get("safe").value
    };
    if (chosen === "character") options.overlay = "1";
    if (get("bounds").checked) options.bounds = "1";
    const url = "screen.html?" + new URLSearchParams(options);
    const frame = get("portrait-frame");
    frame.width = width;
    frame.height = height;
    frame.src = url;
    get("open-specimen").href = url;
  }

  for (const name of theme.names) {
    const label = palettes[name].label;
    get("theme").add(new Option(label, name));
    const card = node("figure", "theme-card");
    const link = node("a", "");
    link.href = "screen.html?view=reading&case=interpreted&theme=" + name;
    const image = node("img", "");
    image.src = "evidence/theme-" + name + ".png";
    image.alt = "";
    image.width = 390;
    image.height = 844;
    image.loading = "lazy";
    link.append(image, node("span", "", label));
    card.append(link);
    get("theme-grid").append(card);

    theme.set(name);
    const row = node("div", "state-row");
    for (const role of Array.from(document.documentElement.style)) {
      if (role.startsWith("--theme-")) row.style.setProperty(role, document.documentElement.style.getPropertyValue(role));
    }
    row.append(node("p", "state-palette", label));
    for (const [label, glyph, state] of states) row.append(theme.key({label, glyph, state, inspected:true}));
    get("state-study").append(row);
  }
  for (const id of ["view","size","text","lighting","safe","bounds"]) get(id).addEventListener("change",renderPortrait);
  get("theme").addEventListener("change", () => { renderKeys(); renderPortrait(); });
  get("layer").addEventListener("change", renderKeys);
  renderKeys();
  renderPortrait();
})();
