// CC-011: Combat Flow v2 connected to real committed events, in an isolated sandbox campaign.
// Atomic (engine.js) resolves real turns with server dice; their outcomes are committed through the processor's atomic ledger
// path (contracts.py commit -> batch.apply); Flow v2 is computed ONLY from what the ledger then holds. Flow never writes anything.
"use strict";
const fs = require("fs"), path = require("path"), os = require("os"), cp = require("child_process");
const REPO = path.join(__dirname, "../.."), E = require("../combat_slice/engine.js"), CAT = require("../combat_slice/catalog.json"), SC = require("../combat_slice/scenarios.json");
const I = require("../cc010/shared/inspiration.js");
const PY = path.join(REPO, ".claude/skills/litrpg-process-turn/contracts.py");

function sandboxCampaign() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "cc011_flow_"));
  fs.mkdirSync(path.join(root, "hidden")); fs.mkdirSync(path.join(root, "records"));
  fs.writeFileSync(path.join(root, "hidden/dice_state.json"), JSON.stringify({ seed: 1, turn_no: 1, draws_used: 0, roll_count: 0 }));
  fs.writeFileSync(path.join(root, "records/roll_log.jsonl"), "");
  fs.writeFileSync(path.join(root, "records/events.jsonl"), JSON.stringify({ event_id: "evt_0001", session: 1, turn_no: 1, world_time: "t0", actor: "gm", kind: "combat_start", summary: "Duel begins",
    visibility: "player", knowledge_type: "fact", known_to: [], caused_by: [], roll_ids: [], tags: [], details: { encounter: "duel1" } }) + "\n");
  fs.writeFileSync(path.join(root, "lease.json"), JSON.stringify({ holder: "worker", expires_ms: Date.now() + 600000 }));
  return root;
}
const draft = (kind, summary, details, actor, turn) => ({ session: 1, turn_no: turn, world_time: "round " + turn, actor: actor || "gm", kind, summary, visibility: "player", knowledge_type: "fact",
  known_to: [], caused_by: [], roll_ids: [], tags: ["cc011", "atomic"], details });
function commit(camp, batchId, drafts) {
  const f = path.join(camp, "drafts_" + batchId.replace(/[^a-z0-9]/gi, "_") + ".json"); fs.writeFileSync(f, JSON.stringify(drafts));
  return JSON.parse(cp.execFileSync("python3", ["-B", PY, "commit", camp, f, "--batch-id", batchId, "--lease", path.join(camp, "lease.json")], { encoding: "utf8" }));
}
const ledger = (camp) => fs.readFileSync(path.join(camp, "records/events.jsonl"), "utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l));
const endIfMine = (st, actor) => (E.current(st) === actor ? E.endTurn(st) : st);   // the engine may already have passed the turn
function resolve(s, actor, plan) { let r = E.resolveTurn(s, actor, plan, {}); for (let g = 0; g < 8 && r.paused; g++) { const ch = {}; ch[r.paused.key] = null; r = E.resolveTurn(s, actor, plan, ch); } return r; }
// Atomic turn -> committed outcome drafts (no interpretation beyond the engine's own log and synergy/confirmation functions)
function outcomeDrafts(sBefore, r, actor, plan, turn, respondsTo) {
  const out = [], log = r.state.log.slice(sBefore.log.length);
  E.synergies(sBefore, actor, plan).filter((x) => x.legal).forEach((x) => out.push(draft("combo_attempted", actor + " attempts " + x.name, { combo: x.id, legal: true, encounter: "duel1" }, actor, turn)));
  log.filter((e) => (e.ev === "attack" || e.ev === "contest") && (e.attacker === actor || e.actor === actor)).forEach((e) =>
    out.push(draft("action_resolved", e.text, { pid: e.pid, encounter: "duel1", responds_to: respondsTo || null, receipt: e.receipt || null, success: e.win === true || (e.total != null && !e.miss) }, actor, turn)));
  const confirmed = E.confirmedCombos(r.state, log);
  confirmed.forEach((c) => out.push(draft("combo_confirmed", actor + " completes " + c.name, { combo: c.id, encounter: "duel1" }, actor, turn)));
  out.filter((d) => d.kind === "combo_attempted").forEach((d) => (d.details.dice_failed = !confirmed.some((c) => c.id === d.details.combo)));
  return out;
}
// committed ledger events -> Flow input (the only bridge; everything comes from the ledger)
function flowInput(events) {
  return events.filter((e) => ["combo_attempted", "combo_confirmed", "action_resolved", "npc_action", "environment_change"].includes(e.kind)).map((e) => Object.assign({}, e.details, {
    event_id: e.event_id, kind: e.kind, actor: e.actor, turn: e.turn_no, committed: true }));
}
function run(seed) {
  const camp = sandboxCampaign();
  let s = E.newState(CAT, SC, "duelist", { seed }); Object.keys(s.dist).forEach((k) => (s.dist[k] = 5));
  // turn 1: Aero's feint + strike (seed 4: the feint loses its contest — a valid attempt the dice defeated)
  const p1 = [{ pid: "feint", target: "ilsa" }, { pid: "saber_strike", target: "ilsa" }], r1 = resolve(s, "aero", p1);
  commit(camp, "duel1-t1-aero", outcomeDrafts(s, r1, "aero", p1, 1)); s = endIfMine(r1.state, "aero");
  // turn 1: Ilsa (NPC policy) acts — a committed change Aero can respond to
  const ip = E.npcPlan(s, "ilsa"), ri = resolve(s, "ilsa", ip);
  const res = commit(camp, "duel1-t1-ilsa", [draft("npc_action", "Ilsa acts: " + ip.map((x) => x.pid).join(", "), { pids: ip.map((x) => x.pid), encounter: "duel1" }, "ilsa", 1)]);
  s = endIfMine(ri.state, "ilsa");
  // turn 2: Aero answers Ilsa's committed action with a different capability
  const p2 = [{ pid: "unarmed_strike", target: "ilsa" }], r2 = resolve(s, "aero", p2);   // a different capability in answer to Ilsa
  commit(camp, "duel1-t2-aero", outcomeDrafts(s, r2, "aero", p2, 2, res.events[0]));
  return { camp, state: r2.state, events: ledger(camp) };
}
module.exports = { run, flowInput, sandboxCampaign, commit, ledger };
if (require.main === module) { const r = run(+(process.argv[2] || 4)); const f = I.flow2(flowInput(r.events), { actor: "aero" }); console.log(JSON.stringify({ campaign: r.camp, events: r.events.length, flow: f }, null, 1)); }
