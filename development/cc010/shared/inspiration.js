/* Combo Inspiration (CC-010, read-only, NONCANONICAL) and the optional Combat Flow meter.
 * Inspiration: suggests compositions from VERIFIED relationships (index edges with a structured basis + authored synergies),
 * classified by the engine for the current context. Names come from deterministic templates over tags; an optional async
 * flavour provider (e.g. Soul) may replace the text later, never the mechanics, and nothing works differently without it.
 * Suggestions are cached by a key of the state that matters (ownership, hands, blade, distance, budget, switches); nothing polls.
 * Flow: a nonmechanical score computed ONLY from accepted (resolved) events; drafts and narration are ignored. It changes no
 * damage, XP, odds, budget, dice or advancement. Every point is itemised; repeats decay so it cannot be farmed.
 */
(function (root, factory) { var api = factory(typeof require === "function" ? require("./combo.js") : root.GenesisCombo); if (typeof module === "object" && module.exports) module.exports = api; else root.GenesisInspiration = api; })(typeof self !== "undefined" ? self : this, function (K) {
  "use strict";
  // ---------------- deterministic names ----------------
  var DISCIPLINE = { flow_strike: "Echani", unarmed_strike: "Echani", sentinel_balance: "Sentinel", force_augment: "Force", force_connection: "Force" };
  var NOUN = { feint: "Feint", saber_strike: "Cut", saber_strike_2h: "Cleave", unarmed_strike: "Palm", flow_strike: "Flow", battle_insight: "Read", battle_insight_bonus: "Read", taunt: "Taunt", dodge_action: "Ward", blaster_shot: "Shot", parry: "Parry", riposte: "Riposte", blade_bind: "Bind", grapple: "Hold" };
  var OPENER = { feint: "False", taunt: "Goading", battle_insight: "Reading", battle_insight_bonus: "Reading", dodge_action: "Patient", tactical_glance: "Watchful" };
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function generateName(components, ctx) {
    var ids = components.map(function (c) { return c.pid; }), disc = ids.map(function (i) { return DISCIPLINE[i]; }).filter(Boolean)[0] || (ctx && ctx.discipline) || "";
    var first = OPENER[ids[0]] || NOUN[ids[0]] || "Opening", last = NOUN[ids[ids.length - 1]] || "Strike";
    var templates = [function () { return (disc ? disc + " " : "") + first + " " + last; }, function () { return first + " into " + last; }, function () { return (disc || "The") + " " + last + " Line"; }];
    var name = templates[hash(ids.join(">")) % templates.length]().replace(/\s+/g, " ").trim();
    return { text: name, source: "generated", template: "deterministic/v1" };
  }
  function blurb(components, catalog) {
    return components.map(function (c) { var p = catalog.profiles[c.pid]; return p ? (p.technique || p.name) : c.pid; }).join(", then ") + ".";
  }
  // ---------------- suggestions ----------------
  function stateKey(s, actorId) {
    var a = s.actors[actorId]; return JSON.stringify({ p: a.profiles, w: a.weapon, form: a.form, used: a.used, fp: a.fp, d: s.dist, sw: s.switches, r: s.round, t: s.turn });
  }
  function candidates(index, owned) {   // authored synergies + two-step chains from verified edges; components limited to owned ones
    var out = [], seen = {};
    index.synergies.forEach(function (sy) { var comp = sy.sequence.map(function (x) { var c = [].concat(x.pid); return { pid: c.filter(function (p) { return owned.indexOf(p) >= 0; })[0] || c[0], slot: x.slot }; });
      var k = comp.map(function (c) { return c.pid; }).join(">"); if (!seen[k]) { seen[k] = 1; out.push({ components: comp, basis: "catalog.synergies." + sy.id, conditional: sy.conditional }); } });
    index.edges.filter(function (e) { return e.rel === "sequences_into" || e.rel === "amplifies"; }).forEach(function (e) {
      var k = e.from + ">" + e.to; if (!seen[k]) { seen[k] = 1; out.push({ components: [{ pid: e.from }, { pid: e.to }], basis: e.basis }); } });
    return out;
  }
  function Inspiration(E, index, opts) {
    opts = opts || {}; var cache = { key: null, list: null }, flavour = opts.flavour || null, flavourCache = {};
    this.computeCount = 0;
    this.suggest = function (s, actorId, target) {
      var key = stateKey(s, actorId) + "|" + target; if (cache.key === key) return cache.list;
      this.computeCount++;
      var owned = s.actors[actorId].profiles || [], list = candidates(index, owned).map(function (c) {
        var cl = K.classify(E, s, actorId, c.components, { target: target }), nm = generateName(c.components);
        return { components: c.components, name: flavourCache[nm.text] || nm, blurb: blurb(c.components, s.catalog), basis: c.basis, conditional: c.conditional || null,
                 state: cl.state, executable: cl.executable, reasons: cl.reasons, judged_by: cl.judged_by, kind: "combo" };
      });
      var order = { available: 0, conditional: 1, over_budget: 2, timing: 3, locked: 4 };
      list.sort(function (a, b) { return order[a.state] - order[b.state] || a.name.text.localeCompare(b.name.text); });
      cache = { key: key, list: list };
      if (flavour) list.forEach(function (x) { var t = x.name.text; if (!flavourCache[t]) Promise.resolve(flavour(x)).then(function (f) { if (f && typeof f === "string") flavourCache[t] = { text: f.slice(0, 60), source: "soul_flavour", template: t }; }, function () {}); });
      return list;
    };
    this.invalidate = function () { cache = { key: null, list: null }; };
  }
  // ---------------- optional Combat Flow meter ----------------
  var FLOW_RULES = { confirmed_combo: 3, distinct_profile_in_turn: 1, defensive_reaction: 2, kept_reach_safely: 1 };
  function flow(acceptedEvents, opts) {
    opts = opts || {}; if (opts.enabled === false) return null;
    var items = [], seenEvt = {}, repeat = {}, byTurn = {};
    (acceptedEvents || []).forEach(function (e) {
      if (!e || !e.event_id || e.accepted !== true) return;            // only committed, identified events; drafts carry no event_id/accepted
      if (seenEvt[e.event_id]) return; seenEvt[e.event_id] = 1;        // the same event never scores twice
      var t = byTurn[e.turn] = byTurn[e.turn] || { kinds: {}, pts: 0 }, pts = 0, why = null;
      if (e.kind === "combo_confirmed") { var sig = e.combo; repeat[sig] = (repeat[sig] || 0) + 1; pts = FLOW_RULES.confirmed_combo / repeat[sig]; why = "confirmed combo " + e.combo + (repeat[sig] > 1 ? " (repeat ×" + repeat[sig] + ", reduced)" : ""); }
      else if (e.kind === "action_resolved" && e.actor === opts.actor) { if (!t.kinds[e.pid]) { t.kinds[e.pid] = 1; if (Object.keys(t.kinds).length > 1) { pts = FLOW_RULES.distinct_profile_in_turn; why = "variety: " + e.pid; } } }
      else if (e.kind === "reaction_resolved" && e.actor === opts.actor && e.defensive) { pts = FLOW_RULES.defensive_reaction; why = "defensive timing: " + e.pid; }
      else if (e.kind === "move_resolved" && e.actor === opts.actor && e.provoked === false && e.ends_in_reach) { pts = FLOW_RULES.kept_reach_safely; why = "positioning: closed without provoking"; }
      if (pts) { pts = Math.min(pts, 5 - t.pts); if (pts > 0) { t.pts += pts; items.push({ event_id: e.event_id, turn: e.turn, points: Math.round(pts * 100) / 100, why: why }); } }   // ≤5 per turn
    });
    var total = Math.round(items.reduce(function (a, b) { return a + b.points; }, 0) * 100) / 100;
    return { total: total, items: items, rules: FLOW_RULES, cap_per_turn: 5, mechanical_effect: "none", note: "Presentation only; computed from accepted events." };
  }
  return { generateName: generateName, blurb: blurb, Inspiration: Inspiration, flow: flow, FLOW_RULES: FLOW_RULES, stateKey: stateKey };
});
