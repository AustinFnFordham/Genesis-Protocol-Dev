/* Genesis Combo Creator core (CC-010, NONCANONICAL). Implements the CMT-001 semantics on top of the Atomic combat slice:
 *   Combo    = a legal composition of capabilities the actor already has. A name is presentation only.
 *   Maneuver = a PURCHASED, authored composition with an approved mechanical benefit. Never created here: requires a purchase
 *              receipt and an authored benefit, which this module only checks for and never issues.
 *   Tactic   = evidence-developed strategy from accepted events (out of scope: no evidence is invented here).
 * Legality is never decided here: engine.validatePlan / engine.synergies / engine.confirmedCombos are the authority.
 * The compatibility index is derived ONLY from structured catalog fields and authored synergies (each edge cites its basis);
 * descriptions are never parsed for meaning.
 */
(function (root, factory) { var api = factory(); if (typeof module === "object" && module.exports) module.exports = api; else root.GenesisCombo = api; })(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var INDEX_SCHEMA = "genesis-combo-index/0.1", COMBO_SCHEMA = "genesis-combo/0.1";
  var RELATIONS = ["requires", "enables", "sequences_into", "combines_with", "amplifies", "conflicts_with", "suppresses", "triggers", "consumes"];
  // engine reason codes → what the player sees
  var LOCK = ["NOT_GRANTED", "UNKNOWN_PROFILE", "SA001_DISABLED", "SWITCH_OFF", "AUGMENT_NOT_GRANTED", "CANNOT_UNDERSTAND", "NOT_A_BEAST"];
  var TIMING = ["REACTION_ONLY"];
  var BUDGET = /^NO_|^CAP_REACHED$/;
  function kindOf(code) { return LOCK.indexOf(code) >= 0 ? "locked" : TIMING.indexOf(code) >= 0 ? "timing" : BUDGET.test(code) ? "budget" : "setup"; }
  function pids(x) { return [].concat(x); }

  // ---------------- compatibility index (structured fields only) ----------------
  function buildIndex(catalog, meta) {
    var P = catalog.profiles || {}, edges = [], unsupported = [];
    function edge(from, rel, to, basis) { edges.push({ from: from, rel: rel, to: to, basis: basis }); }
    Object.keys(P).sort().forEach(function (id) {
      var p = P[id], rq = p.requires || {};
      Object.keys(p.cost || {}).forEach(function (k) { edge(id, "consumes", "slot:" + k, "catalog.profiles." + id + ".cost." + k); });
      Object.keys(rq).forEach(function (k) { if (k === "after_melee_attack_this_turn") return; edge(id, "requires", "state:" + k + "=" + JSON.stringify(rq[k]), "catalog.profiles." + id + ".requires." + k); });
      if (p.trigger) edge("event:" + (typeof p.trigger === "string" ? p.trigger : JSON.stringify(p.trigger)), "triggers", id, "catalog.profiles." + id + ".trigger");
      if (rq.after_melee_attack_this_turn) Object.keys(P).sort().forEach(function (a) { var r = P[a].resolution;
        if (r && r.type === "attack" && r.melee && a !== id) { edge(a, "enables", id, "catalog.profiles." + id + ".requires.after_melee_attack_this_turn + " + a + ".resolution.melee"); edge(a, "sequences_into", id, "catalog.profiles." + id + ".requires.after_melee_attack_this_turn (" + a + " first)"); } });
      if (p.effect && p.effect.on_success) {
        var cited = (catalog.synergies || []).some(function (s) { return (s.basis || []).some(function (b) { return b.indexOf(id + ".effect.on_success") === 0; }); });
        if (!cited) unsupported.push({ profile: id, produces: p.effect.on_success, reason: "no structured consumer: what it changes is described in prose only (no amplifies/suppresses edge inferred)" });
      }
      if (p.cap) edge(id, "conflicts_with", "cap:" + p.cap.group, "catalog.profiles." + id + ".cap (" + p.cap.max + " per " + p.cap.per + ")");
    });
    (catalog.synergies || []).forEach(function (s) {
      for (var i = 0; i + 1 < s.sequence.length; i++) pids(s.sequence[i].pid).forEach(function (a) { pids(s.sequence[i + 1].pid).forEach(function (b) {
        var amp = (s.basis || []).some(function (x) { return x.indexOf(a + ".effect.on_success") === 0; });
        edge(a, amp ? "amplifies" : "combines_with", b, "catalog.synergies." + s.id + (amp ? " basis " + a + ".effect.on_success" : " sequence")); }); });
    });
    // the one stacking rule the engine states in code (comboJudge): two advantage sources on the same attack — one is wasted
    edge("feint", "conflicts_with", "battle_insight", "engine.comboJudge: advantage does not stack"); edge("feint", "conflicts_with", "battle_insight_bonus", "engine.comboJudge: advantage does not stack");
    var seen = {}; edges = edges.filter(function (e) { var k = e.from + "|" + e.rel + "|" + e.to; if (seen[k]) return false; seen[k] = 1; return true; });
    var used = {}; edges.forEach(function (e) { used[e.rel] = (used[e.rel] || 0) + 1; });
    return { schema: INDEX_SCHEMA, version: 1, catalog: meta || {}, ruleset: catalog.ruleset && catalog.ruleset.id, relations: RELATIONS, relation_counts: used,
             relations_without_structured_basis: RELATIONS.filter(function (r) { return !used[r]; }), edges: edges, unsupported_effects: unsupported,
             synergies: (catalog.synergies || []).map(function (s) { return { id: s.id, name: s.name, sequence: s.sequence, conditional: s.conditional } }) };
  }
  function related(index, pid, rel) { return index.edges.filter(function (e) { return e.from === pid && (!rel || e.rel === rel); }); }

  // ---------------- classification (engine is the authority) ----------------
  // components: [{pid, slot?, target?}] in order. Reactions are reserved triggers, never turn steps (timing).
  function classify(E, s, actorId, components, opts) {
    opts = opts || {};
    var a = s.actors[actorId], owned = a.profiles || [], P = s.catalog.profiles, turnSteps = components.filter(function (c) { return !(P[c.pid] && P[c.pid].cost && P[c.pid].cost.reaction); });
    var reasons = [], locked = components.filter(function (c) { return owned.indexOf(c.pid) < 0 || !P[c.pid]; });
    locked.forEach(function (c) { reasons.push({ pid: c.pid, code: "NOT_GRANTED", kind: "locked", text: (P[c.pid] ? P[c.pid].name : c.pid) + " is not one of " + (a.name || actorId) + "'s abilities." }); });
    if (s.switches && !s.switches.secondary_action) components.forEach(function (c) { if (P[c.pid] && P[c.pid].cost && P[c.pid].cost.secondary) reasons.push({ pid: c.pid, code: "SA001_DISABLED", kind: "locked", text: "Secondary Actions are not part of this ruleset." }); });
    var v = locked.length ? null : E.validatePlan(s, actorId, turnSteps.map(function (c) { return { pid: c.pid, target: c.target || opts.target }; }));
    if (v) v.steps.forEach(function (st, i) { (st.reasons || []).forEach(function (r) { reasons.push({ pid: turnSteps[i].pid, code: r.code, kind: kindOf(r.code), text: r.text }); }); });
    var kinds = reasons.map(function (r) { return r.kind; });
    var state = kinds.indexOf("locked") >= 0 ? "locked" : kinds.indexOf("budget") >= 0 ? "over_budget" : kinds.indexOf("timing") >= 0 ? "timing" : kinds.length ? "conditional" : "available";
    var react = components.filter(function (c) { return turnSteps.indexOf(c) < 0; });
    return { state: state, executable: state === "available", reasons: reasons, reserved_reactions: react.map(function (c) { return c.pid; }),
             budget_after: v ? v.budget_after : null, judged_by: "engine.validatePlan", synergy: v ? E.synergies(s, actorId, turnSteps.map(function (c) { return { pid: c.pid, target: c.target || opts.target }; })) : [] };
  }

  // ---------------- combo records ----------------
  var seq = 0;
  function newCombo(components, opts) {
    opts = opts || {};
    return { schema: COMBO_SCHEMA, kind: "combo", id: opts.id || "combo_" + (++seq), actor: opts.actor || null,
             name: opts.name ? { text: opts.name, source: "player" } : opts.generated ? { text: opts.generated, source: "generated" } : null,
             components: components.map(function (c) { return { pid: c.pid, slot: c.slot || null, target: c.target || null }; }), mechanical_benefit: null };
  }
  function rename(combo, text) { var c = JSON.parse(JSON.stringify(combo)); c.name = { text: String(text || "").trim().slice(0, 60), source: "player" }; return c; }
  function editComponents(combo, components) { var c = JSON.parse(JSON.stringify(combo)); c.components = components.map(function (x) { return { pid: x.pid, slot: x.slot || null, target: x.target || null }; });
    if (c.name && c.name.source === "generated") c.name = null;   // a generated name described the old components; a player's name is theirs and stays
    return c; }
  function move(combo, from, to) { var c = JSON.parse(JSON.stringify(combo)), x = c.components.splice(from, 1)[0]; c.components.splice(to, 0, x); return c; }
  function withGeneratedName(combo, text) { if (combo.name && combo.name.source === "player") return combo; var c = JSON.parse(JSON.stringify(combo)); c.name = { text: text, source: "generated" }; return c; }
  // A Maneuver is never produced from a Combo by naming, saving or repetition. This only reports what would be missing.
  function maneuverStatus(combo, entitlement) {
    var missing = [];
    if (!entitlement || !entitlement.purchase_receipt) missing.push("purchase_receipt");
    if (!entitlement || !entitlement.authored_benefit) missing.push("authored_mechanical_benefit");
    if (!entitlement || entitlement.status !== "owner_approved") missing.push("owner_approval");
    return { is_maneuver: missing.length === 0 && combo.kind === "maneuver", kind: combo.kind, missing: missing };
  }
  // hand a combo to the Turn Builder: engine plan steps, and CC-009 v2 activities (same slots)
  var V2_SLOT = { main: "main", bonus: "bonus", secondary: "secondary", reaction: "reaction", object: "object" };
  function toEnginePlan(combo, target) { return combo.components.map(function (c) { return { pid: c.pid, target: c.target || target }; }); }
  function toV2Activities(combo, catalog, target) {
    return combo.components.map(function (c, i) { var p = catalog.profiles[c.pid] || {}, slot = Object.keys(p.cost || {}).map(function (k) { return V2_SLOT[k]; }).filter(Boolean)[0] || "free";
      return { id: combo.id + "_" + i, slot: slot, capability: { option: c.pid }, target: (c.target || target) ? { kind: "enemy", id: c.target || target } : undefined,
               trigger: slot === "reaction" ? (typeof p.trigger === "string" ? p.trigger : JSON.stringify(p.trigger || "")) : undefined, combo: { id: combo.id, name: combo.name && combo.name.text } }; });
  }
  function serialize(list) { return JSON.stringify({ schema: COMBO_SCHEMA + "/library", combos: list }); }
  function deserialize(text) { var o = JSON.parse(text); if (!o || o.schema !== COMBO_SCHEMA + "/library") throw new Error("not a combo library"); return o.combos.map(function (c) { if (c.kind !== "combo") throw new Error("only combos are stored here"); return c; }); }
  return { INDEX_SCHEMA: INDEX_SCHEMA, COMBO_SCHEMA: COMBO_SCHEMA, RELATIONS: RELATIONS, buildIndex: buildIndex, related: related, classify: classify, kindOf: kindOf,
           newCombo: newCombo, rename: rename, editComponents: editComponents, move: move, withGeneratedName: withGeneratedName, maneuverStatus: maneuverStatus,
           toEnginePlan: toEnginePlan, toV2Activities: toV2Activities, serialize: serialize, deserialize: deserialize };
});
