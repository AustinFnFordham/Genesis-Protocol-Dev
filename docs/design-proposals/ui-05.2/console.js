"use strict";

(() => {
  const theme = window.GenesisConsoleTheme;
  const pad = document.getElementById("threshold");
  const avatar = document.getElementById("avatar");
  const dialog = document.getElementById("character-access");
  const close = document.getElementById("close-character");
  const params = new URLSearchParams(location.search);
  const {element, sample} = window.GenesisObjectRenderer;
  const study = window.ThresholdStudy;
  const catalog = new Map(window.genesisObjects.objects.map(item => [item.key, item]));
  let lens = "all";

  const configurations = {
    reading: ["speak", "act", "skill", "move"],
    dialogue: ["replies", "write", "nearby", "scene"],
    writing: ["speak", "expand", "nearby", "scene"],
    proposals: ["words", "catalog", "steps", "scene"],
    sequencer: ["groups", "inspect", "add", "nearby"],
    review: ["words", "interpretation", "edit", "scene"],
    revision: ["reason", "options", "edit", "scene"],
    context: ["speak", "all", "skill", "move"],
    approval: ["words", "interpretation", "groups", "scene"],
    submitted: ["record"],
    syncing: ["record"],
    return: ["record", "scene"]
  };

  if (params.get("safe") === "34") pad.dataset.modeledSafe = "";
  if (["off", "all"].includes(params.get("lighting"))) pad.dataset.lighting = params.get("lighting");

  function showContext(show, selection) {
    lens = selection;
    show("context");
  }

  function opportunities(items) {
    if (lens === "skills") return {
      summary: "Investigations and assessments available at the watch post.",
      items: items.filter(item => ["Inspect", "Assess"].includes(item.kind))
    };
    if (lens === "routes") return {
      summary: "Published movement at the watch post.",
      items: items.filter(item => item.kind === "Movement")
    };
    return {items};
  }

  function focusWithin(drawer, target) {
    const node = drawer.querySelector(target);
    if (!node) return;
    if (node.matches("summary")) node.parentElement.open = true;
    if (!node.matches("summary, button, textarea, a")) node.tabIndex = -1;
    node.focus({preventScroll:true});
    node.scrollIntoView({block:"nearest", inline:"nearest"});
  }

  function render({view, show, input, drawer}) {
    if (view !== "context") lens = "all";
    const open = target => () => focusWithin(drawer, target);
    const scene = () => {
      show("reading");
      document.getElementById("bench-title").tabIndex = -1;
      document.getElementById("bench-title").focus({preventScroll:true});
    };
    const enter = () => { show("writing"); input.focus(); };
    const browse = selection => () => {
      showContext(show, selection);
      document.getElementById("bench-title").tabIndex = -1;
      document.getElementById("bench-title").focus({preventScroll:true});
    };
    const keys = {
      speak:["Speak", "talk", () => { show("dialogue"); focusWithin(drawer, ".reply"); }, "Speak to Wick"],
      act:["Act", "force", browse("all"), "Browse available scene actions"],
      skill:["Skill", "inspect", browse("skills"), "Investigations and assessments"],
      move:["Move", "move", browse("routes"), "Available movement"],
      replies:["Replies", "talk", open(".reply"), "Suggested replies"],
      write:["Write", "plan", enter, "Write your own line"],
      nearby:["Nearby", "inspect", browse("all"), "Nearby scene opportunities"],
      scene:["Scene", "next", scene, "Return to the scene"],
      expand:["Expand", "next", () => document.getElementById("entry-toggle").click(), "Expand or collapse writing space"],
      words:["Words", "plan", open(".spool-detail summary"), "Your original words"],
      catalog:["Catalog", "inspect", open(".action-object"), "Inspect proposed actions"],
      steps:["Steps", "next", () => { show("sequencer"); focusWithin(drawer, ".sequence-port"); }, "Open Turn Sequencer"],
      groups:["Groups", "plan", open(".sequence-port, .sequence-head"), "Inspect sequence groups"],
      inspect:["Inspect", "inspect", open(".sequence-step-head"), "Inspect the first sequence step"],
      add:["Add", "plan", enter, "Write another intention"],
      interpretation:["Read as", "inspect", open(".spool-detail:nth-child(2) summary"), "Read proposed interpretation"],
      edit:["Edit", "plan", enter, "Edit your original intention"],
      reason:["Reason", "warning", open(".warning-plate"), "Read the preflight reason", "warning"],
      options:["Options", "inspect", open(".review-group"), "Inspect the available prerequisite"],
      all:["All", "force", browse("all"), "All scene opportunities"],
      record:["Record", "plan", open(".commit-receipt"), "Read the fixture record"]
    };
    if (view === "approval") keys.interpretation[2] = open(".spool-detail:nth-child(3) summary");
    if (view === "context") {
      const selected = {all:"all", skills:"skill", routes:"move"}[lens];
      keys[selected][4] = "selected";
    }

    const available = {
      speak:study.quotes.length > 0,
      act:study.opportunities.length > 0,
      all:study.opportunities.length > 0,
      nearby:study.opportunities.length > 0,
      skill:study.opportunities.some(item => ["Inspect", "Assess"].includes(item.kind)),
      move:study.opportunities.some(item => item.kind === "Movement")
    };
    const slots = configurations[view];
    for (const [index, side] of ["left", "right"].entries()) {
      const wing = document.getElementById(side + "-wing");
      wing.replaceChildren();
      for (const id of slots.slice(index * 2, index * 2 + 2)) {
        if (available[id] === false) {
          const empty = element("span", "instrument-key");
          empty.setAttribute("aria-hidden", "true");
          wing.append(empty);
          continue;
        }
        const [label, glyph, action, accessibleName, state] = keys[id];
        const key = theme.key({label, glyph, side, action, accessibleName, state});
        if (state === "selected") key.setAttribute("aria-pressed", "true");
        else if (view === "context" && ["all","skill","move"].includes(id)) key.setAttribute("aria-pressed", "false");
        if (id === "expand") {
          key.id = "console-expand";
          key.setAttribute("aria-controls", "intent");
        }
        wing.append(key);
      }
    }
    entryExpanded(pad.dataset.entry === "open");
  }

  function entryExpanded(open) {
    const key = document.getElementById("console-expand");
    if (!key) return;
    key.setAttribute("aria-expanded", String(open));
    key.dataset.touch = open ? "Fold" : "Expand";
    key.querySelector(".key-label").textContent = key.dataset.touch;
  }

  const destinations = [
    ["Character", "Identity and attributes", "guard"],
    ["Inventory", "Equipment and carried items", "equip"],
    ["Abilities", "Powers and available capabilities", "force"],
    ["Conditions", "Active conditions", "warning"],
    ["Journal", "Scene and campaign record", "plan"],
    ["Progression", "Levels and features", "selected"]
  ];
  for (const [title, caption, glyph] of destinations) {
    const row = element("li", "character-port");
    const ink = element("span", "character-port-ink");
    ink.append(element("strong", "", title), element("small", "", caption));
    row.append(actionIcon(glyph, "pad-icon"), ink);
    document.getElementById("character-sections").append(row);
  }
  const emblem = document.getElementById("character-emblem");
  if (!emblem.childElementCount) emblem.append(sample(catalog.get("token-player"),{width:46,mini:true,level:0}));
  avatar.addEventListener("click", () => {
    dialog.showModal();
    avatar.setAttribute("aria-expanded", "true");
    close.focus();
  });
  dialog.addEventListener("close", () => {
    avatar.setAttribute("aria-expanded", "false");
    avatar.focus({preventScroll:true});
  });

  window.GenesisConsoleAdapter = {
    render, opportunities, entryExpanded, themeCore:theme.themeCore,
    title:view => view === "context" ? {skills:"Investigate", routes:"Movement"}[lens] : undefined
  };
  if (params.get("overlay") === "1") avatar.click();
})();
