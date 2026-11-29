// CC-010.2 ruling 4: stable object ids going forward. Lints NEW events (or a proposed batch) against the correction proposals'
// stable-id registry: using an alias where the canonical id exists is an error. Never touches committed history.
"use strict";
const fs = require("fs"), path = require("path");
function registry(proposals) { const r = {}; (proposals || []).forEach((p) => Object.entries(p.stable_ids || {}).forEach(([id, v]) => { r[id] = id; (v.aliases || []).forEach((a) => (r[a] = id)); })); return r; }
function targetIdLint(events, proposals) {
  const reg = registry(proposals);
  return (events || []).filter((e) => e.details && e.details.target && reg[e.details.target] && reg[e.details.target] !== e.details.target)
    .map((e) => ({ event: e.event_id, code: "ALIAS_TARGET_ID", used: e.details.target, canonical: reg[e.details.target] }));
}
function loadProposals() { const d = path.join(__dirname, "proposals"); return fs.readdirSync(d).filter((f) => f.endsWith(".json")).map((f) => JSON.parse(fs.readFileSync(path.join(d, f), "utf8"))); }
module.exports = { registry, targetIdLint, loadProposals };
