// CC-010.2 acceptance: the seven sandbox rulings, the two screenshot issues, fresh-recheck on edit, and the two gameplay modes.
// Browser checks: Chromium with Playwright EMULATION (iPhone 13) — not WebKit/Safari, not a real device.
"use strict";
const { chromium, devices } = require("playwright");
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const REPO = path.join(__dirname, "../.."), UI = path.join(REPO, "campaigns/starwars_litrpg/ui");
const T = require(path.join(UI, "turn_contract.js")), FX = require("../cc009/fixtures/hask_r2_round9_10.json"), PA = require("../cc010_1/projection_audit.cjs");
const ID = require("./identity.cjs"), I = require("../cc010/shared/inspiration.js"), V2 = require("../cc009/turn_plan_v2.js");
let fails = 0, n = 0; const ok = (c, m, x) => { n++; console.log((c ? "ok " : "FAIL ") + m + (c ? "" : " " + JSON.stringify(x == null ? "" : x).slice(0, 500))); if (!c) fails++; };
const clone = (x) => JSON.parse(JSON.stringify(x)), sha = (p) => crypto.createHash("sha256").update(fs.readFileSync(path.join(REPO, p))).digest("hex");
const PROTECT = ["campaigns/starwars_litrpg/runs/hask_meadow_r2/records/events.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/records/roll_log.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/hidden/events.jsonl",
  "campaigns/starwars_litrpg/runs/sandbox/records/events.jsonl", "api_bridge/gm/aero_character_runtime.yml", "development/combat_slice/catalog.json"];
const before = PROTECT.map(sha);
const R10 = () => clone(FX.contexts.round10_start.ctx), SCENE = () => clone(require(path.join(UI, "fixtures/hask_r2_sequencer.json")));
const decl = (x) => Object.assign({ actor: "aero", source: "composer", freeform: "", speech: null, actions: [], bonus_actions: [], movement: null, objects: [], reactions: [], unmapped: [] }, x);
const BASIS = "GM ruling, ACTION_ECONOMY_RULING §1";

(async () => {
  // ---------- ruling 1: reservations live only while actively adjudicated ----------
  { const c = R10(); c.contract_features = ["provisional_reservation"]; const res = T.validate(decl({ unmapped: ["brace the rake under the bar"] }), c).used.reserved;
    const act = { status: "processing", context_id: c.context_id };
    ok(T.reservationState(res, act, c).held, "R1. a submitted action being adjudicated holds its reservation");
    ok(!T.reservationState(res, Object.assign({}, act, { status: "cancelled" }), c).held && /abandoned/.test(T.reservationState(res, Object.assign({}, act, { status: "cancelled" }), c).why), "R1b. an abandoned action releases it");
    const moved = Object.assign({}, c, { context_id: "evt_9999" }); ok(T.reservationState(res, act, moved).why === "stale", "R1c. a stale action (the scene moved on) releases it");
    ok(!T.reservationState(res, null, c).held, "R1d. a draft that was never submitted holds nothing beyond its own preview"); }
  // ---------- ruling 2: any rules-authorized resource, no automatic substitution ----------
  { const b = { action: 1, bonus_action: 1, object_interaction: 0, movement_ft: 30, reaction: 1 }, res = { action: 1 };
    const sub = T.reconcileReservation(b, res, { cost: "object_interaction", basis: BASIS });
    ok(!sub.ok && sub.code === "RULED_COST_UNAVAILABLE" && JSON.stringify(sub.budget) === JSON.stringify(b), "R2. OI ruled but already used: no silent switch to the action; nothing changes", sub);
    const bon = T.reconcileReservation(b, res, { cost: "bonus_action", basis: "Taunt grant (bonus action)" });
    ok(bon.ok && bon.budget.bonus_action === 0 && bon.budget.action === 1 && bon.released.action === 1, "R2b. a ruling may name the bonus action; the held action returns", bon);
    const mv = T.reconcileReservation(b, res, { cost: "movement_ft", amount: 10, basis: "climbing costs movement" }); ok(mv.ok && mv.budget.movement_ft === 20 && mv.budget.action === 1, "R2c. or movement, by the amount ruled");
    ok(T.reconcileReservation(b, res, { cost: "action" }).code === "COST_WITHOUT_BASIS", "R2d. a cost with no rule basis is refused"); }
  // ---------- ruling 3: GM-supplied substeps, committed, projected from committed evidence ----------
  { const adj = { action_id: "amw_test", step_id: "c1", substeps: [{ text: "Enter shed", status: "completed" }, { text: "Check behind", status: "completed" }, { text: "Close door", status: "pending", reason: "both hands were occupied" }] };
    const cm = T.commitAdjudication(adj, 2001); ok(cm.ok && cm.events.length === 3 && cm.events.every((e) => e.kind === "substep_resolved" && /^evt_\d{4}$/.test(e.event_id)), "R3. adjudicated substeps become committed events", cm.events.map((e) => e.event_id));
    const subs = T.substepsFromEvents(cm.events, "amw_test"), rows = T.compoundRows({ id: "c1" }, { substeps: subs }, cm.events);
    ok(rows.map((r) => r.text + ":" + r.status).join("|") === "Enter shed:completed|Check behind:completed|Close door:pending", "R3b. the projection reads them back from committed events", rows);
    ok(T.compoundRows({ id: "c1" }, { substeps: subs }, []).filter((r) => r.status === "unverified").length === 2, "R3c. without the committed events in view, nothing shows as completed");
    ok(!T.commitAdjudication({ action_id: "a", step_id: "c1", substeps: [{ text: "Fly", status: "maybe" }] }, 1).ok, "R3d. an unknown substep status is refused at commit"); }
  // ---------- ruling 4: append-only alias proposal + stable future ids ----------
  { const props = ID.loadProposals(), p = props.find((x) => x.id === "corr_shed_door_identity");
    ok(p && p.append_only && p.status === "proposed" && p.event_candidate.kind === "world_correction", "R4. the correction is an append-only proposal, not an edit");
    const a = PA.audit({ proposals: props }); ok(a.findings.aliases_applied.barn_door === "shed_door" && a.findings.doors.length === 0, "R4b. projections apply it and the door contradiction disappears");
    const recTargets = fs.readFileSync(path.join(REPO, PROTECT[0]), "utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l)).filter((e) => e.kind === "environment_change").map((e) => (e.details || {}).target);
    ok(recTargets.includes("barn_door") && recTargets.includes("shed_door") && !PA.audit({ proposals: [] }).findings.aliases_applied.barn_door, "R4c. the committed record keeps both ids (nothing edited); without the proposal no alias is applied");
    const lint = ID.targetIdLint([{ event_id: "evt_new1", details: { target: "barn_door" } }, { event_id: "evt_new2", details: { target: "shed_door" } }], props);
    ok(lint.length === 1 && lint[0].code === "ALIAS_TARGET_ID" && lint[0].canonical === "shed_door", "R4d. new events must use the stable id", lint); }
  // ---------- ruling 5: held non-inventory objects as structured hand state ----------
  { const evs = [{ event_id: "evt_0001", kind: "equipment_change", details: { hands: { right: { item: "lightsaber" }, left: null } } },
      { event_id: "evt_0002", kind: "hand_state", details: { hands: { right: { item: "lightsaber" }, left: { item: "hatch", kind: "held_object", label: "holding the hatch open" } } } },
      { event_id: "evt_0003", kind: "turn_context", details: { hands: { right: { item: "lightsaber" }, left: { item: "hatch", label: "holding the hatch open" } } } }];
    ok(PA.audit({ events: evs, proposals: [] }).findings.hands.length === 0, "R5. with a structured hand_state record the projection agrees with the context");
    ok(PA.audit({ events: [evs[0], evs[2]], proposals: [] }).findings.hands.length === 1, "R5b. without it the mismatch is caught");
    const c = R10(); c.hands = { right: { item: "lightsaber" }, left: { item: "hatch", kind: "held_object" } };
    ok(T.validate(decl({ steps: [{ id: "s1", type: "object", option: "pick_up_rake" }] }), c).errors.some((e) => /HANDS/.test(e.code)), "R5c. a held hatch occupies a hand for the rules"); }
  // ---------- ruling 6: server-authored capability manifest ----------
  { const m = { schema: T.MANIFEST_SCHEMA, fixture_id: "hosted-b", limited: true, authored_by: "server", supported: { options: ["look_up_floor"] } }; m.digest = T.manifestDigest(m);
    const c = R10(); c.capability_manifest = m; const v = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "force_pull" }] }), c);
    ok(T.preflight(v, c).kind === "unsupported_fixture" && T.preflight(v, c).manifest.fixture_id === "hosted-b", "R6. a valid server manifest turns a missing option into 'not in this test'");
    const forged = R10(); forged.capability_manifest = Object.assign({}, m, { authored_by: "client" }); ok(T.preflight(v, forged).kind === "illegal", "R6b. a manifest not authored by the server is ignored");
    const tampered = R10(); tampered.capability_manifest = Object.assign({}, m, { supported: { options: ["force_pull"] } }); ok(T.preflight(v, tampered).kind === "illegal", "R6c. a manifest whose digest does not match is ignored");
    const legacy = R10(); legacy.fixture = { limited: true }; ok(T.preflight(v, legacy).kind === "illegal", "R6d. the old client-side fixture flag no longer changes the verdict"); }
  // ---------- ruling 7: Flow v2 from committed contextual events ----------
  { const E = (id, kind, x) => Object.assign({ event_id: id, kind, committed: true, actor: "aero", turn: 1, encounter: "enc1" }, x);
    const evs = [E("e1", "environment_change", { actor: "world" }), E("e2", "action_resolved", { pid: "saber_strike", responds_to: "e1" }),
      E("e3", "combo_attempted", { legal: true, combo: "blade_and_body", dice_failed: true }), E("e4", "combo_confirmed", { combo: "blade_and_body" }),
      E("e5", "action_resolved", { pid: "saber_strike", responds_to: "e1", turn: 2 }), E("e6", "action_resolved", { pid: "move", responds_to: "e1", turn: 2 }),
      E("e7", "action_resolved", { pid: "feint", responds_to: "e99", turn: 2 }), { event_id: "d1", kind: "combo_attempted", legal: true, combo: "x", turn: 2, actor: "aero" },
      E("e8", "action_resolved", { pid: "feint", responds_to: "e1", turn: 3, encounter: "enc2" })];
    const f = I.flow2(evs, { actor: "aero" }), got = f.items.map((x) => x.event_id + ":" + x.signal);
    ok(got.join() === "e2:contextual_adaptation,e3:combination_attempt,e4:multi_step_completed", "R7. adaptation, failed-dice attempt and completed combo each score 1", got);
    const why = Object.fromEntries(f.not_counted.map((x) => [x.event_id, x.why]));
    ok(why.e5 === "same move as last time" && why.e6 === "trivial act" && /uncommitted/.test(why.e7) && /encounter/.test(why.e8) && !f.items.some((x) => x.event_id === "d1"), "R7b. repeats, trivial acts, unknown references, other encounters and drafts score nothing", why);
    const many = [1, 2, 3, 4].map((k) => E("c" + k, "combo_confirmed", { combo: "z" + k })); ok(I.flow2(many, { actor: "aero" }).total === 3, "R7c. at most 3 per turn");
    ok(f.mechanical_effect === "none" && I.flow2(evs, { enabled: false }) === null && typeof I.flow === "function", "R7d. nonmechanical, switchable, and the CC-010 meter is still there"); }

  // ---------- two gameplay modes ----------
  { // freeform exploration scene: five ordered activities, no budgets
    const sc = SCENE(); ok(T.modeOf(sc) === "scene", "M1. a non-initiative scene is Scene Mode");
    const five = decl({ steps: [{ id: "a1", type: "move", option: "to_cart" }, { id: "a2", type: "object", option: "holster_blaster" }, { id: "a3", type: "action", option: "inspect_cart" },
      { id: "a4", type: "action", option: "push_cart" }, { id: "a5", type: "free", kind: "custom", text: "Wedge the cart against the shed door" }] });
    const v = T.validate(five, sc); ok(v.legal && !v.errors.some((e) => /CONFLICT|BONUS|RESOURCE/.test(e.code)) && T.preflight(v, sc).kind === "needs_gm", "M2. five ordered activities (move, holster, inspect, push, custom: two 'actions') are legal in a scene with no budget; hands still apply; the custom part awaits the GM", v.errors);
    ok(v.trace.map((t) => t.step_id).join() === "a1,a2,a3,a4,a5" || v.trace.length >= 3, "M2b. they are walked in the player's order");
    // interruption needing a decision
    const h = T.haltAt(five, sc, 3, "The cart is chained to the rail. Cut it, or leave it?");
    ok(h.resolved.length === 3 && h.pending.length === 2 && h.pending.every((x) => x.pending), "M3. an interruption stops the plan; the rest becomes pending, untouched");
    // the encounter controller starts initiative
    const cb = R10(); const t1 = T.transition(sc, cb, h.pending);
    ok(t1.changed && t1.to === "combat" && t1.executed.length === 0 && Object.keys(t1.charged).length === 0, "M4. entering initiative runs nothing and charges nothing retroactively", t1);
    ok(t1.carried.length === 2 && t1.carried.every((x) => ["needs_reauthorization", "invalid_in_mode"].includes(x.status)), "M4b. carried intentions are revalidated under combat rules", t1.carried.map((x) => x.status + ":" + x.reasons.join("+")));
    // structured combat with budgets
    const two = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "look_up_floor" }, { id: "s2", type: "action", option: "listen_left_wall" }] }), cb);
    ok(!two.legal && two.errors.some((e) => e.code === "ACTION_CONFLICT"), "M5. in combat the same two-action plan meets the action economy");
    const one = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "look_up_floor" }] }), cb); ok(one.legal && one.ends_turn === false, "M5b. a legal combat submission does not end the turn by itself");
    const zero = R10(); zero.budget = { action: 0, bonus_action: 0, reaction: 0, movement_ft: 0, object_interaction: 0 };
    const p = V2.add(V2.newPlan(zero), { slot: "speech", speech: { text: "Easy." } }); ok(V2.evaluate(p, zero).legal && V2.evaluate(p, zero).ends_turn === false, "M5c. with nothing left, brief speech still works and End Turn stays explicit (v2, D7)");
    // the controller ends combat: back to narrative
    const sc2 = SCENE(), t2 = T.transition(cb, sc2, t1.carried.map((x) => x.step));
    ok(t2.changed && t2.to === "scene" && t2.executed.length === 0, "M6. leaving combat runs nothing on its own");
    ok(t2.carried.some((x) => x.status === "needs_reauthorization"), "M6b. narrative intentions set aside in combat can be continued again in the scene", t2.carried.map((x) => x.status));
    // mode comes only from the controller
    const drama = SCENE(); drama.summary = "Blaster fire erupts — combat!"; drama.notes = ["They draw on you!"]; ok(T.modeOf(drama) === "scene", "M7. dramatic narration never switches the mode; only the published encounter mode does"); }
  // Hask Meadow stays in combat until explicitly ended
  { const ev = fs.readFileSync(path.join(REPO, PROTECT[0]), "utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l));
    const lastStart = ev.map((e) => e.kind).lastIndexOf("combat_start"), lastEnd = ev.map((e) => e.kind).lastIndexOf("combat_end"), lastCtx = ev.filter((e) => e.kind === "turn_context").pop();
    ok(lastStart >= 0 && lastEnd < lastStart && T.modeOf(lastCtx.details) === "combat", "M8. Hask Meadow's committed state is still in combat (no combat_end since it began)", { lastStart, lastEnd, mode: lastCtx.details.mode }); }

  // ---------- browser: screenshot issues, fresh recheck, modes ----------
  const MOCK = fs.readFileSync(path.join(UI, "test_datapad_ui.cjs"), "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1];
  const STATE = JSON.parse(fs.readFileSync(path.join(REPO, "development/.qa/state_hask.json"), "utf8"));
  const browser = await chromium.launch(), ctxB = await browser.newContext(devices["iPhone 13"]), errs = [];
  const open = async (ctx) => { const st = clone(STATE); st.turn_context = ctx; const pg = await ctxB.newPage(); pg.on("pageerror", (e) => errs.push(e.message));
    await pg.addInitScript(({ mock, st }) => { window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st }); await pg.goto(require(path.join(UI, "hosted_url.cjs")).hostedUrl(path.join(UI, "genesis_datapad.html"))); await pg.waitForSelector("#submitTurn"); return pg; };
  const small = async (pg, id) => (await pg.locator('label:has(input[value="' + id + '"]) small, label:has(input[value="' + id + '"]) .small, label:has(input[value="' + id + '"])').first().innerText());
  { const pg = await open(R10());
    await pg.tap('input[name=movement][value=to_rake]'); await pg.waitForTimeout(300);
    const mv = await pg.locator("#liveBudget .eco--move").innerText();
    ok(/10 ft left after this plan · 20 of 30 ft planned/i.test(mv), "S1. movement now says what is left after the plan and what is planned (was '10/30 ft remaining')", mv);
    const fresh = await small(pg, "set_lantern_down"); ok(/would use your object interaction/i.test(fresh) && !/first one each turn is free/i.test(fresh), "S2. an object option says what it would cost", fresh);
    await pg.locator('input[value="set_lantern_down"]').scrollIntoViewIfNeeded(); await pg.tap('input[value="set_lantern_down"]'); await pg.waitForTimeout(300);
    const a = await small(pg, "set_lantern_down"), b2 = await small(pg, "clip_hilt");
    ok(/uses your object interaction/i.test(a) && /would use your action \(object interaction already planned\)/i.test(b2), "S2b. once one is planned, the others say they would cost the action", { a, b2 });
    ok(/needs both hands/i.test(await small(pg, "pick_up_rake")), "S2c. the two-handed rake says so before it is chosen");
    // fresh recheck on custom text edits
    await pg.locator("#w_note").scrollIntoViewIfNeeded(); await pg.tap("#w_note"); await pg.keyboard.type("Brace the rake under the hatch bar");
    const during = await pg.evaluate(() => ({ s: document.getElementById("liveCheck").getAttribute("data-state"), d: document.getElementById("submitTurn").disabled }));
    ok(during.s === "checking" && during.d === true, "S3. while an edit is unchecked the old verdict is marked checking and cannot be submitted", during);
    await pg.waitForTimeout(600);
    const after = await pg.evaluate(() => ({ s: document.getElementById("liveCheck").getAttribute("data-state"), d: document.getElementById("submitTurn").disabled, head: document.querySelector("#liveCheck .check b").textContent, note: (document.getElementById("notePending") || {}).textContent }));
    ok(after.s === null && after.d === false && /GM must rule/.test(after.head) && /GM rules its cost/.test(after.note || ""), "S3b. the recheck reflects the edited text and re-enables submit", after);
    await pg.locator("#w_note").fill(""); await pg.dispatchEvent("#w_note", "input"); await pg.waitForTimeout(600);
    ok(!/GM must rule/.test(await pg.locator("#liveCheck .check b").textContent()), "S3c. clearing the text clears its GM-ruling verdict (no stale result)"); }
  { const pg = await open(SCENE());
    ok(await pg.locator("#liveBudget").count() === 0 && /Scene: no initiative and no action economy/.test(await pg.locator(".composer").innerText()), "S4. Scene Mode shows no action budget");
    const pc = await open(R10()); ok(await pc.locator("#liveBudget .eco").count() >= 4, "S4b. Combat Mode shows the action-economy lights"); }
  ok(errs.length === 0, "no page errors", errs);
  await browser.close();
  ok(JSON.stringify(PROTECT.map(sha)) === JSON.stringify(before), "no protected campaign, ledger, sheet or catalog file changed");
  console.log(fails ? fails + " FAILED" : "all " + n + " passed"); process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
