// CC-011 acceptance (JS side). The Python side is .claude/skills/litrpg-process-turn/test_contracts.py (run first: it writes
// evidence/sandbox_events.json from a throwaway campaign). Browser checks: Chromium iPhone 13 EMULATION, not Safari.
"use strict";
const { chromium, devices } = require("playwright");
const fs = require("fs"), path = require("path"), crypto = require("crypto"), cp = require("child_process");
const REPO = path.join(__dirname, "../.."), UI = path.join(REPO, "campaigns/starwars_litrpg/ui");
const T = require(path.join(UI, "turn_contract.js")), I = require("../cc010/shared/inspiration.js"), PA = require("../cc010_1/projection_audit.cjs"), FS = require("./flow_sandbox.cjs");
const FX = require("../cc009/fixtures/hask_r2_round9_10.json");
let fails = 0, n = 0; const ok = (c, m, x) => { n++; console.log((c ? "ok " : "FAIL ") + m + (c ? "" : " " + JSON.stringify(x == null ? "" : x).slice(0, 500))); if (!c) fails++; };
const clone = (x) => JSON.parse(JSON.stringify(x)), sha = (p) => crypto.createHash("sha256").update(fs.readFileSync(path.join(REPO, p))).digest("hex"), h = (x) => crypto.createHash("sha256").update(JSON.stringify(x)).digest("hex");
const PROTECT = ["campaigns/starwars_litrpg/runs/hask_meadow_r2/records/events.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/hidden/events.jsonl", "campaigns/starwars_litrpg/runs/sandbox/records/events.jsonl",
  "api_bridge/gm/aero_character_runtime.yml", "development/combat_slice/catalog.json"];
const before = PROTECT.map(sha);
const R10 = () => clone(FX.contexts.round10_start.ctx);
const decl = (x) => Object.assign({ actor: "aero", source: "composer", freeform: "", speech: null, actions: [], bonus_actions: [], movement: null, objects: [], reactions: [], unmapped: [] }, x);

(async () => {
  // ---------- 5. Combat Flow v2 on real committed Atomic events ----------
  { const run = FS.run(7), input = FS.flowInput(run.events), f = I.flow2(input, { actor: "aero" });
    ok(run.events.every((e) => /^evt_\d{4}$/.test(e.event_id)) && run.events.length === 6, "F1. an Atomic duel's outcomes were committed through the ledger batch path", run.events.map((e) => e.kind));
    const att = f.items.find((x) => x.signal === "combination_attempt"), ev = run.events.find((e) => e.event_id === (att || {}).event_id);
    ok(att && ev && ev.details.dice_failed === true && !run.events.some((e) => e.kind === "combo_confirmed"), "F2. a legal combination the dice defeated still earns Flow (+1), from its committed event", { att, d: ev && ev.details });
    ok(f.items.some((x) => x.signal === "contextual_adaptation" && /npc_action/.test(x.why)), "F3. Aero's different answer to Ilsa's committed action is an adaptation (+1)", f.items);
    const stHash = h(run.state), led = fs.readFileSync(path.join(run.camp, "records/events.jsonl"), "utf8");
    I.flow2(input, { actor: "aero" }); I.flow2(FS.flowInput(FS.ledger(run.camp)), { actor: "aero" });
    ok(h(run.state) === stHash && fs.readFileSync(path.join(run.camp, "records/events.jsonl"), "utf8") === led && !/flow/i.test(run.events.map((e) => e.kind).join()), "F4. computing Flow changes no engine state and writes nothing (no mechanical benefit)");
    ok(JSON.stringify(I.flow2(FS.flowInput(FS.ledger(run.camp)), { actor: "aero" })) === JSON.stringify(f), "F5. replay: Flow recomputed from the ledger is identical");
    const again = FS.commit(run.camp, "duel1-t1-aero", JSON.parse(fs.readFileSync(fs.readdirSync(run.camp).filter((x) => x.startsWith("drafts_duel1_t1_aero")).map((x) => path.join(run.camp, x))[0], "utf8")));
    ok(again.events.join() === run.events.filter((e) => e.turn_no === 1 && e.actor === "aero").map((e) => e.event_id).join() && FS.ledger(run.camp).length === 6, "F6. re-committing the same turn is idempotent (same events, no duplicates)", again);
    const draftOnly = input.concat([{ event_id: "draft_x", kind: "combo_attempted", combo: "z", legal: true, turn: 2, actor: "aero" }]); ok(I.flow2(draftOnly, { actor: "aero" }).total === f.total, "F7. an uncommitted draft never scores"); }
  // ---------- 3/4. projections read the processor's committed events ----------
  { const ev = JSON.parse(fs.readFileSync(path.join(__dirname, "evidence/sandbox_events.json"), "utf8"));
    const subs = T.substepsFromEvents(ev, "amw_c11_a"), rows = T.compoundRows({ id: "u1" }, { substeps: subs }, ev);
    ok(rows.map((r) => r.text + ":" + r.status).join("|") === "Enter shed:completed|Check behind:completed|Close door:pending" && rows.every((r) => r.status !== "completed" || /^evt_/.test(r.event_id)), "P1. compound parts are projected from the committed substep events", rows);
    const hs = ev.find((e) => e.kind === "hand_state"), ctxEv = { event_id: "evt_9999", kind: "turn_context", details: { hands: hs.details.hands } };
    ok(PA.audit({ events: [hs, ctxEv], proposals: [] }).findings.hands.length === 0, "P2. the committed hand_state (held hatch) agrees with a context that shows it held");
    const tr = ev.filter((e) => e.kind === "mode_transition"); ok(tr.length === 2 && tr[0].details.to === "combat" && tr[1].details.to === "scene" && tr.every((t) => !t.details.executed.length && !Object.keys(t.details.charged).length), "P3. Scene→Combat→Scene transitions are committed, executing and charging nothing");
    const held = ev.filter((e) => e.kind === "reservation_held").length, settled = ev.filter((e) => /reservation_(reconciled|released)/.test(e.kind));
    ok(held === 5 && settled.length === 4 && new Set(settled.map((e) => e.details.action_id)).size === 4, "P4. every settled reservation is settled exactly once (one still adjudicating)", { held, settled: settled.length }); }
  // ---------- 1. server manifest end to end ----------
  { const out = cp.execFileSync("python3", ["-B", path.join(REPO, ".claude/skills/litrpg-process-turn/contracts.py"), "manifest", path.join(UI, "fixtures/hask_r2_sequencer.json"), "--fixture-id", "sandbox-b", "--limited"], { encoding: "utf8" });
    const m = JSON.parse(out), c = clone(require(path.join(UI, "fixtures/hask_r2_sequencer.json"))); c.capability_manifest = m;
    const miss = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "force_pull" }] }), c), have = T.validate(decl({ steps: [{ id: "s0", type: "move", option: "to_cart" }, { id: "s1", type: "action", option: "inspect_cart" }] }), c);
    ok(T.preflight(miss, c).kind === "unsupported_fixture" && T.preflight(have, c).kind === "ready", "M1. the server-built manifest makes a missing capability 'not in this test' and leaves supported ones ready");
    const pos = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "inspect_cart" }] }), c); ok(T.preflight(pos, c).kind === "illegal" && pos.errors[0].code === "POSITION", "M1b. a supported capability used from the wrong place is still a real rules error (POSITION), never relabelled as a fixture gap");
    const t = clone(c); t.capability_manifest.supported.options.push("force_pull"); ok(T.preflight(miss, t).kind === "illegal", "M2. altering the manifest breaks its digest; the client cannot widen the fixture");
    ok(m.rules && m.rules.extra_object_interaction === "action" && m.fixture && m.supported, "M3. the manifest keeps rules and fixture limits apart"); }
  // ---------- 7. Action-for-Object only when the ruleset authorizes it ----------
  { const c = R10(), none = Object.assign(R10(), { ruleset: { id: "sandbox-strict", extra_object_interaction: "none" } });
    const two = decl({ steps: [{ id: "s1", type: "object", option: "set_lantern_down" }, { id: "s2", type: "object", option: "clip_hilt" }] });
    const vd = T.validate(two, c), vn = T.validate(two, none);
    ok(vd.legal && vd.used.action === 1 && /uses your action/.test(vd.preview[1].text) && /ACTION_ECONOMY_RULING §1/.test(T.rulesOf(c).basis), "A1. under the live ruling the second object interaction uses the action, citing §1");
    ok(!vn.legal && vn.errors.some((e) => e.code === "OBJECT_INTERACTION_SPENT") && /no object interaction left/.test(vn.preview[1].text) && vn.used.action === 0, "A2. where the ruleset does not authorize it, there is no conversion: refused, never billed to the action", vn.errors.map((e) => e.code));
    const MOCK = fs.readFileSync(path.join(UI, "test_datapad_ui.cjs"), "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1], STATE = JSON.parse(fs.readFileSync(path.join(REPO, "development/.qa/state_hask.json"), "utf8"));
    const browser = await chromium.launch(), errs = [];
    const hint = async (ctx) => { const st = clone(STATE); st.turn_context = ctx; const ctxB = await browser.newContext(devices["iPhone 13"]), pg = await ctxB.newPage();   // fresh context: drafts persist per browser pg.on("pageerror", (e) => errs.push(e.message));
      await pg.addInitScript(({ mock, st }) => { window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st }); await pg.goto(require(path.join(UI, "hosted_url.cjs")).hostedUrl(path.join(UI, "genesis_datapad.html"))); await pg.waitForSelector("#submitTurn");
      await pg.locator('input[value="set_lantern_down"]').scrollIntoViewIfNeeded(); await pg.tap('input[value="set_lantern_down"]'); await pg.waitForTimeout(300);
      return pg.locator('label:has(input[value="clip_hilt"])').innerText(); };
    const hd = await hint(c), hn = await hint(none);
    ok(/would use your action/.test(hd), "A3. the Datapad offers the action for a second object only under a ruleset that authorizes it", hd);
    ok(!/use your action/.test(hn) && /no Action-for-Object conversion/.test(hn), "A4. under a ruleset that forbids it, the Datapad never offers the conversion", hn);
    ok(errs.length === 0, "no page errors", errs); await browser.close(); }
  ok(JSON.stringify(PROTECT.map(sha)) === JSON.stringify(before), "no protected campaign, ledger, sheet or catalog file changed");
  console.log(fails ? fails + " FAILED" : "all " + n + " passed"); process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
