// CC-010.1 read-only projection consistency audit over the committed Hask Meadow r2 record (and the Datapad state export).
// It never edits the ledger. Each finding is classified: authoritative_state_defect | projection_defect | stale_history_presentation |
// unsupported_fixture | consistent.
"use strict";
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const REPO = path.join(__dirname, "../.."), EVP = "campaigns/starwars_litrpg/runs/hask_meadow_r2/records/events.jsonl";
const lower = (s) => String(s || "").toLowerCase();
function loadProposals() { const dir = path.join(REPO, "development/cc010_2/proposals"); return fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith(".json")).map((f) => JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"))) : []; }
function audit(opts) {
  opts = opts || {};
  const raw = opts.events ? Buffer.from(opts.events.map((e) => JSON.stringify(e)).join("\n")) : fs.readFileSync(path.join(REPO, EVP)), ev = opts.events || raw.toString("utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l));
  const voided = new Set(ev.filter((e) => e.kind === "ruling_void").flatMap((e) => [].concat((e.details || {}).voids || (e.details || {}).voided || (e.details || {}).event_id || [])));
  ev.filter((e) => e.kind === "ruling_void").forEach((e) => { const m = String(e.summary).match(/evt_\d{4}/g); if (m) m.forEach((x) => voided.add(x)); });
  const out = { hands: [], doors: [], pending: [], dialogue: [], stale_feed: [] };
  // H: published hands vs the latest structured hand record before the context
  let lastHands = null, lastHandsEvt = null;
  // D: door state from environment changes (authoritative), compared with later scene headers / context summaries
  // Identity split found in the committed record: the dig crew's shed door is target "barn_door" (evt_0313-evt_0408) and
  // "shed_door" (evt_0828-evt_0830). Evidence: evt_0330 / evt_0348 summaries both say "The dig crew's shed door".
  // CC-010.2 ruling 4: aliases come from append-only correction proposals/events, never hard-coded and never by editing history.
  const ALIASES = {}; [].concat(opts.proposals || loadProposals()).forEach((pr) => Object.entries(pr.stable_ids || {}).forEach(([id, v]) => (v.aliases || []).forEach((a) => (ALIASES[a] = id))));
  ev.filter((e) => e.kind === "world_correction" && e.details && e.details.aliases).forEach((e) => e.details.aliases.forEach((a) => (ALIASES[a] = e.details.object)));
  const canon = (t) => ALIASES[t] || t;
  const doorState = {}; const DOOR = /\b(open|opened|stands open|shut|closed|barred|unbarred)\b/;
  const norm = (c) => /unbarred/.test(c) ? "shut_unbarred" : /barred/.test(c) ? "barred" : /open/.test(c) ? "open" : /shut|closed/.test(c) ? "shut" : null;
  let prevPending = null, prevPendingEvt = null, declBetween = null, lastDecl = null, speechWindow = null;
  ev.forEach((e, i) => {
    if (voided.has(e.event_id)) return;
    const d = e.details || {};
    if ((e.kind === "equipment_change" || e.kind === "hand_state") && d.hands) { lastHands = d.hands; lastHandsEvt = e.event_id; }   // ruling 5: held non-inventory objects as structured hand_state
    if (e.kind === "environment_change" && d.target && /door/.test(d.target)) { const st = norm(lower(d.change)); if (st) doorState[canon(d.target)] = { state: st, event: e.event_id, target_as_recorded: d.target }; }
    if (e.kind === "player_declaration") { declBetween = e; lastDecl = e; }
    if (e.kind === "turn_context") {
      if (d.hands && lastHands) {
        ["left", "right"].forEach((h) => { const a = !!d.hands[h], b = !!lastHands[h];
          if (a !== b) out.hands.push({ context: e.event_id, hand: h, published: d.hands[h], last_structured: lastHands[h], structured_event: lastHandsEvt,
            class: "projection_defect", note: "the published context is the authority; holding a non-inventory thing (hatch, rake) was never written as a structured hand record, so any projection built only from equipment_change shows the hand free" }); });
        lastHands = d.hands; lastHandsEvt = e.event_id;
      }
      const ps = (d.pending_steps || []).map((x) => x.text || x.option || x.type).join(" | ");
      if (prevPending && ps && ps === prevPending && declBetween) {
        const carried = JSON.stringify((declBetween.details || {}).declaration || {}).includes((d.pending_steps[0] || {}).text || "\u0000");
        out.pending.push({ context: e.event_id, previous_context: prevPendingEvt, declaration_between: declBetween.event_id, steps: ps,
          class: carried ? "consistent" : "stale_history_presentation", note: carried ? "re-declared by the player" : "pending set republished unchanged after a new declaration that did not continue it" });
      }
      prevPending = ps || null; prevPendingEvt = e.event_id; declBetween = null;
    }
    if ((e.kind === "scene_state" || e.kind === "turn_context") && /shed door|barn door/.test(lower(e.summary))) {
      const auth = doorState.shed_door; const m = lower(e.summary).match(/(?:shed|barn) door[^;.,]{0,40}?\b(unbarred|barred|open|shut|closed)\b|\b(open|shut|barred|unbarred)\b[^;.,]{0,20}(?:shed|barn) door/);
      const said = m && norm(m[1] || m[2]);
      if (auth && said && said !== auth.state && !(said === "shut" && auth.state === "shut_unbarred") && !(said === "shut" && auth.state === "barred"))
        out.doors.push({ event: e.event_id, kind: e.kind, says: said, authoritative: auth, class: "projection_defect" });
    }
    // S: completed speech with no NPC response before the next context
    if (e.kind === "plan_progress") speechWindow = { pp: e, decl: lastDecl };
    if (e.kind === "turn_context" && speechWindow) {
      const win = ev.slice(ev.indexOf(speechWindow.decl), i), spoke = win.filter((x) => x.kind === "speech" && /aloud to (wick|her|him|the )/i.test(x.summary));
      const replied = win.some((x) => /npc_(dialogue|reaction|action)/.test(x.kind));
      spoke.forEach((x) => { if (!replied) out.dialogue.push({ speech: x.event_id, plan_progress: speechWindow.pp.event_id, class: "stale_history_presentation", note: "said and recorded; no NPC reply recorded — show as 'Said', never 'Resolved'" }); });
      speechWindow = null;
    }
  });
  // N: the Datapad export must not surface voided events as current
  const stP = path.join(REPO, "development/.qa/state_hask.json");
  if (!opts.events && fs.existsSync(stP)) { const st = JSON.parse(fs.readFileSync(stP, "utf8")); (st.feed || []).concat(st.journal || []).forEach((f) => { const id = f.event_id || f.id; if (id && voided.has(id)) out.stale_feed.push({ event: id, class: "projection_defect", note: "voided event shown in feed/journal" }); });
    out.cursor = { state_revision: st.revision, state_ledger_head: st.ledger_head, record_events: ev.length, last_event: ev[ev.length - 1].event_id, context_event: (st.turn_context || {}).context_id || null }; }
  const keyed = {}; ev.filter((e) => e.kind === "environment_change" && e.details && e.details.target).forEach((e) => { (keyed[e.details.target] = keyed[e.details.target] || []).push(e.event_id); });
  out.aliases_applied = ALIASES;
  out.identity = Object.keys(ALIASES).filter((k) => keyed[k] && keyed[ALIASES[k]]).map((k) => ({ targets: [k, ALIASES[k]], events: { [k]: keyed[k], [ALIASES[k]]: keyed[ALIASES[k]] }, class: "authoritative_state_defect",
    note: "one physical door under two target ids; a target-keyed projection shows it barred and open at once. Fix: a GM-published alias/correction event, never an edit to history." }));
  return { schema: "genesis-cc010.1-projection-audit/0.1", canonical: false, source: { path: EVP, sha256: crypto.createHash("sha256").update(raw).digest("hex"), events: ev.length }, voided: [...voided].sort(),
           summary: Object.fromEntries(Object.entries(out).filter(([k]) => Array.isArray(out[k])).map(([k, v]) => [k, v.length])), findings: out };
}
module.exports = { audit };
if (require.main === module) { const r = audit(); fs.mkdirSync(path.join(__dirname, "evidence"), { recursive: true }); fs.writeFileSync(path.join(__dirname, "evidence/projection_audit.json"), JSON.stringify(r, null, 1) + "\n"); console.log(JSON.stringify({ summary: r.summary, cursor: r.findings.cursor, voided: r.voided.length })); }
