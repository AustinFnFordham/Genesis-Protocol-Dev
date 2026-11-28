/* Genesis shared capability presentation contract (CC-010, NONCANONICAL).
 *
 * One typed descriptor for anything a character can do, wherever it comes from, so the Turn Builder, the Combo Creator,
 * progression prerequisites and Character Creator previews render the same way. It is PRESENTATION ONLY:
 *   - it never decides legality: each adapter copies the verdict of the system that owns the capability
 *     (turn_contract.validate for live contexts, engine.validatePlan for the Atomic slice, framework.executableBlockers
 *     for progression nodes) and stamps it with that authority's name;
 *   - adapters are registered by source kind (no giant switch); presenters work on the descriptor only;
 *   - `present()` returns a plain view-model (testable without a DOM); `render()` turns it into elements with classes only
 *     (no inline styles; colours come from capability.css tokens).
 */
(function (root, factory) { var api = factory(); if (typeof module === "object" && module.exports) module.exports = api; else root.GenesisCapability = api; })(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var SCHEMA = "genesis-capability/0.1";
  var SLOTS = ["main", "bonus", "reaction", "movement", "object", "free", "speech", "secondary"];
  var STATES = ["available", "conditional", "locked", "hidden"];
  var SLOT_LABEL = { main: "Action", bonus: "Bonus", reaction: "Reaction", movement: "Move", object: "Object", free: "Free", speech: "Say", secondary: "Secondary" };

  function validate(d) {   // schema check for descriptors (no external validator dependency)
    var e = [];
    if (!d || d.schema !== SCHEMA) e.push("schema");
    if (!d || typeof d.id !== "string" || !d.id) e.push("id");
    if (!d || typeof d.label !== "string" || !d.label) e.push("label");
    if (!d || !d.source || typeof d.source.system !== "string") e.push("source.system");
    if (d && SLOTS.indexOf(d.slot) < 0) e.push("slot");
    if (d && d.cost && d.cost.status && ["known", "provisional", "none", "unknown"].indexOf(d.cost.status) < 0) e.push("cost.status");
    if (!d || !d.availability || STATES.indexOf(d.availability.state) < 0) e.push("availability.state");
    if (!d || !d.authority || typeof d.authority.by !== "string" || typeof d.authority.executable !== "boolean") e.push("authority");
    if (d && d.availability && d.availability.state === "locked" && d.authority && d.authority.executable) e.push("locked_but_executable");
    return { ok: e.length === 0, errors: e };
  }
  function base(id, label, system, ref) { return { schema: SCHEMA, id: id, label: label, source: { system: system, ref: ref || id }, slot: "free", cost: { status: "unknown" }, tags: [],
    target_kinds: [], requires: [], produces: [], availability: { state: "available", reasons: [] }, authority: { by: system, status: null, executable: false } }; }

  // ---------------- adapters (registered by source kind) ----------------
  var ADAPTERS = {};
  function register(kind, fn) { ADAPTERS[kind] = fn; }
  function adapt(kind, input, env) { if (!ADAPTERS[kind]) throw new Error("no capability adapter for " + kind); var d = ADAPTERS[kind](input, env || {}); var v = validate(d); if (!v.ok) throw new Error("adapter " + kind + " produced an invalid descriptor: " + v.errors.join(",")); return d; }

  // Atomic combat slice profile (catalog.json) → descriptor. Availability comes from engine.validatePlan when a state is given.
  var ENGINE_SLOT = { main: "main", bonus: "bonus", reaction: "reaction", secondary: "secondary", object: "object", free: "free" };
  register("engine_profile", function (p, env) {
    var d = base(p.pid, p.name, "atomic_combat_slice", "catalog.profiles." + p.pid), c = p.cost || {};
    var slot = Object.keys(c).map(function (k) { return ENGINE_SLOT[k]; }).filter(Boolean)[0] || (p.pid === "move" ? "movement" : p.pid === "speak" ? "speech" : "free");
    d.slot = slot; d.cost = { status: Object.keys(c).length ? "known" : "none", vector: c };
    d.tags = [p.maneuver, p.technique].filter(Boolean).concat(p.resolution && p.resolution.melee ? ["melee"] : [], p.requires && p.requires.weapon_kind ? [p.requires.weapon_kind] : []);
    d.target_kinds = p.requires && p.requires.target ? [p.requires.target] : [];
    d.requires = Object.keys(p.requires || {}).filter(function (k) { return k !== "target"; }).map(function (k) { return { key: k, value: p.requires[k] }; });
    d.produces = p.effect && p.effect.on_success ? [p.effect.on_success] : [];
    d.trigger = p.trigger || null; d.summary = p.rules || "";
    var owned = env.owned ? env.owned.indexOf(p.pid) >= 0 : true, secondaryOff = slot === "secondary" && env.ruleset && env.ruleset.secondary_action === false;
    d.authority = { by: "engine.validatePlan", status: p.status, executable: owned && !secondaryOff && (env.legal == null ? true : !!env.legal) };
    d.availability = secondaryOff ? { state: "hidden", reasons: ["Secondary Actions are not part of this ruleset"] }
      : !owned ? { state: "locked", reasons: ["Not one of this character's abilities"] }
      : env.legal === false ? { state: "conditional", reasons: env.reasons || [] } : { state: "available", reasons: [] };
    if (d.availability.state !== "available") d.authority.executable = false;
    return d;
  });
  // Live turn-contract/3 context entries (options / objects / movement / reactions) → descriptor; legality from turn_contract.
  var CTX_SLOT = { action: "main", bonus_action: "bonus" };
  register("turn_context_option", function (o, env) { var d = base(o.id, o.label, "turn_contract", "ctx.options." + o.id);
    d.slot = CTX_SLOT[o.slot] || "main"; d.cost = { status: "known", vector: { [d.slot]: 1 } }; d.summary = o.detail || o.hint || "";
    d.target_kinds = o.targets ? ["enemy"] : []; d.authority = { by: "turn_contract.validate", status: "published", executable: env.legal !== false };
    if (env.legal === false) d.availability = { state: "conditional", reasons: env.reasons || [] }; return d; });
  register("turn_context_object", function (o, env) { var d = base(o.id, o.label, "turn_contract", "ctx.objects." + o.id);
    d.slot = "object"; d.cost = o.cost === "none" ? { status: "none" } : o.by ? { status: "none", note: "theirs to do" } : { status: "known", vector: { object: 1 }, note: "first each turn is free; another uses your action" };
    d.requires = o.needs_hands ? [{ key: "free_hands", value: o.needs_hands }] : []; d.target_kinds = ["object"];
    d.authority = { by: "turn_contract.validate", status: "published", executable: env.legal !== false };
    if (env.legal === false) d.availability = { state: "conditional", reasons: env.reasons || [] }; return d; });
  register("turn_context_movement", function (m) { var d = base(m.id, m.label, "turn_contract", "ctx.movement." + m.id); d.slot = "movement";
    d.cost = { status: "known", vector: { movement_ft: m.feet || 0 } }; d.target_kinds = ["location"]; d.authority = { by: "turn_contract.validate", status: "published", executable: true }; return d; });
  register("turn_context_reaction", function (r, env) { var d = base(r.id, r.label, "turn_contract", "ctx.reactions." + r.id); d.slot = "reaction"; d.trigger = r.trigger || null;
    d.cost = { status: "known", vector: { reaction: 1 } }; var offered = !!(env.prompt && (env.prompt.options || []).indexOf(r.id) >= 0);
    d.availability = offered ? { state: "available", reasons: [] } : { state: "conditional", reasons: ["Only when: " + (r.trigger || "its trigger happens")] };
    d.authority = { by: "turn_contract.validate", status: "published", executable: offered }; return d; });
  register("custom_intent", function (t, env) { var d = base("custom:" + (t.id || "draft"), t.text || "Custom action", "player", "draft"); d.slot = "free";
    d.cost = env.combat ? { status: "provisional", vector: { main: 1 }, note: "reserved until the GM rules its cost (owner D2)" } : { status: "unknown", note: "the GM adjudicates" };
    d.authority = { by: "gm_adjudication", status: "pending", executable: false }; d.availability = { state: "conditional", reasons: ["The GM rules what it costs and what it does"] }; return d; });
  // CC-008 progression node → descriptor. Executability comes from framework.executableBlockers (injected: no second authority).
  register("progression_node", function (x, env) { var n = x.node, tree = x.tree, d = base(tree.id + "/" + n.id, n.name || n.id.replace(/_/g, " "), "progression", tree.id + "#" + n.id);
    d.slot = "free"; d.cost = { status: "none", note: "a progression entitlement, not an activation" }; d.tags = [tree.layer, n.kind].filter(Boolean);
    d.requires = (n.requires && n.requires.all || []).map(function (r) { return { key: "prerequisite", value: typeof r === "string" ? r : JSON.stringify(r) }; }).concat(n.level ? [{ key: "level", value: n.level }] : []);
    var blockers = env.executableBlockers ? [].concat.apply([], (n.grants || []).map(function (g) { return env.executableBlockers(tree, n, Object.assign({}, g, { executable: true })); })) : [{ code: "NO_CHECKER" }];
    d.authority = { by: "progression.executableBlockers", status: n.status + "/" + (n.provenance_class || "proposed"), executable: false };   // a preview never executes
    d.availability = { state: env.held ? "available" : "locked", reasons: env.held ? [] : ["Not learned yet" + (n.level ? " (level " + n.level + ")" : "")].concat(blockers.map(function (b) { return b.code; })) };
    return d; });
  // Character Creator preview (e.g. a species trait) → descriptor; always a locked preview.
  register("creator_preview", function (t) { var d = base("creator:" + t.id, t.name || t.id, "character_creator", t.source || t.id); d.slot = "free"; d.cost = { status: "none" }; d.summary = t.description || "";
    d.tags = t.tags || []; d.availability = { state: "locked", reasons: ["Preview: chosen in character creation"] }; d.authority = { by: "character_creator", status: "preview", executable: false }; return d; });

  // ---------------- presentation (DOM-free) ----------------
  function costText(d) {
    var c = d.cost || {}, v = c.vector || {};
    if (c.status === "none") return "No cost" + (c.note ? " · " + c.note : "");
    if (c.status === "unknown") return "Cost: GM decides";
    var parts = Object.keys(v).map(function (k) { return k === "movement_ft" ? v[k] + " ft" : k === "fp" ? v[k] + " FP" : (SLOT_LABEL[k] || k) + (v[k] > 1 ? " ×" + v[k] : ""); });
    return (c.status === "provisional" ? "Provisional: " : "") + parts.join(" + ") + (c.note ? " · " + c.note : "");
  }
  function present(d, opts) {
    opts = opts || {};
    var st = d.availability.state, vm = {
      id: d.id, title: d.label, slot: d.slot, slotLabel: SLOT_LABEL[d.slot], state: st, cost: costText(d), provisional: d.cost.status === "provisional",
      reasons: d.availability.reasons.slice(), executable: d.authority.executable, authority: d.authority.by, tags: d.tags.slice(0, 4),
      classes: ["cap", "cap--" + d.slot, "cap--" + st].concat(d.cost.status === "provisional" ? ["cap--provisional"] : []),
      visible: st !== "hidden" && !(opts.mode === "combat_rail" && st === "locked"),   // CMT-001 §1: no locked teasers in the live combat rail
      actionable: st === "available" && d.authority.executable && opts.mode !== "preview",
    };
    vm.a11y = vm.title + ". " + vm.slotLabel + ". " + vm.cost + ". " + ({ available: "Available", conditional: "Needs setup: ", locked: "Locked: ", hidden: "Hidden" }[st]) + (st === "available" ? "" : vm.reasons.join("; "));
    return vm;
  }
  function render(doc, vm) {   // classes only; no inline style
    var el = doc.createElement(vm.actionable ? "button" : "div"); el.className = vm.classes.join(" "); el.setAttribute("data-cap", vm.id); el.setAttribute("aria-label", vm.a11y);
    if (vm.actionable) el.type = "button"; else el.setAttribute("aria-disabled", "true");
    var t = doc.createElement("span"); t.className = "cap__title"; t.textContent = vm.title; el.appendChild(t);
    var s = doc.createElement("span"); s.className = "cap__slot"; s.textContent = vm.slotLabel; el.appendChild(s);
    var c = doc.createElement("span"); c.className = "cap__cost"; c.textContent = vm.cost; el.appendChild(c);
    if (vm.reasons.length) { var r = doc.createElement("span"); r.className = "cap__why"; r.textContent = vm.reasons.join(" · "); el.appendChild(r); }
    return el;
  }
  return { SCHEMA: SCHEMA, SLOTS: SLOTS, STATES: STATES, validate: validate, register: register, adapt: adapt, adapters: function () { return Object.keys(ADAPTERS); }, present: present, render: render, costText: costText };
});
