// CC-010.1 acceptance: preflight truth, provisional reservation, compound evidence, projection consistency, history labels.
// Browser checks use Chromium with Playwright device EMULATION (iPhone 13) — not WebKit/Safari, not a real device.
"use strict";
const { chromium, devices } = require("playwright");
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const REPO = path.join(__dirname, "../.."), UI = path.join(REPO, "campaigns/starwars_litrpg/ui");
const T = require(path.join(UI, "turn_contract.js")), FX = require("../cc009/fixtures/hask_r2_round9_10.json"), PA = require("./projection_audit.cjs"), V2 = require("../cc009/turn_plan_v2.js");
let fails = 0, n = 0; const ok = (c, m, x) => { n++; console.log((c ? "ok " : "FAIL ") + m + (c ? "" : " " + JSON.stringify(x == null ? "" : x).slice(0, 500))); if (!c) fails++; };
const clone = (x) => JSON.parse(JSON.stringify(x)), sha = (p) => crypto.createHash("sha256").update(fs.readFileSync(path.join(REPO, p))).digest("hex");
const PROTECT = ["campaigns/starwars_litrpg/runs/hask_meadow_r2/records/events.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/records/roll_log.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/hidden/events.jsonl",
  "campaigns/starwars_litrpg/runs/sandbox/records/events.jsonl", "api_bridge/gm/aero_character_runtime.yml", "development/combat_slice/catalog.json"];
const before = PROTECT.map(sha);
const R10 = () => clone(FX.contexts.round10_start.ctx);
const decl = (x) => Object.assign({ actor: "aero", source: "composer", freeform: "", speech: null, actions: [], bonus_actions: [], movement: null, objects: [], reactions: [], unmapped: [] }, x);
const NOTE = "Step inside, check behind me, then close the door";
// CC-010.2 ruling 6: a limited fixture is declared only by a server-authored manifest (a client flag is ignored)
const manifest = (extra) => { const m = Object.assign({ schema: T.MANIFEST_SCHEMA, fixture_id: "hosted-sandbox", limited: true, authored_by: "server", supported: { options: ["look_up_floor"] } }, extra || {}); m.digest = T.manifestDigest(m); return m; };
const BASIS = "ACTION_ECONOMY_RULING §1 (GM ruling on the custom step)";

(async () => {
  // ---- 1. unmatched custom intent is never "definitively legal" ----
  { const c = R10(), v = T.validate(decl({ unmapped: [NOTE] }), c), pf = T.preflight(v, c);
    ok(v.legal && pf.kind === "needs_gm" && pf.submittable && !/legal/i.test(pf.head), "1. unmatched text: structurally acceptable, 'the GM must rule', never 'Legal'", pf);
    const cs = T.validate(decl({ steps: [{ id: "c1", type: "free", kind: "custom", text: NOTE }] }), c); ok(T.preflight(cs, c).kind === "needs_gm", "1b. a custom step is likewise 'needs GM', not ready");
    const plain = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "look_up_floor" }] }), c); ok(T.preflight(plain, c).kind === "ready", "1c. a plan of listed options only is 'Ready to submit'"); }
  // ---- 2. unsupported fixture capability is not called an invalid Genesis ability ----
  { const c = R10(); c.capability_manifest = manifest({ note: "This hosted sandbox only includes a few of Aero's options." }); c.capability_manifest.digest = T.manifestDigest(c.capability_manifest);
    const v = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "force_pull" }] }), c), pf = T.preflight(v, c);
    ok(!v.legal && pf.kind === "unsupported_fixture" && /test fixture/.test(pf.head) && !/not allowed|illegal|rules/i.test(pf.head), "2. an option missing from a limited fixture is 'not in this fixture', not 'illegal'", pf);
    const live = R10(); ok(T.preflight(T.validate(decl({ steps: [{ id: "s1", type: "action", option: "force_pull" }] }), live), live).kind === "illegal", "2b. the same option in a full (non-fixture) context is reported against the rules");
    const mixed = T.validate(decl({ steps: [{ id: "s1", type: "action", option: "force_pull" }, { id: "s2", type: "object", option: "pick_up_rake" }] }), c);
    ok(T.preflight(mixed, c).kind === "illegal", "2c. a real rules error (hands) is never hidden behind the fixture label", mixed.errors.map((e) => e.code)); }
  // ---- 3. provisional reservation: reserved, not spent; reconciled without double charge ----
  { const c = R10(); c.contract_features = ["provisional_reservation"];
    const v = T.validate(decl({ unmapped: [NOTE] }), c);
    ok(v.used.reserved && v.used.reserved.action === 1 && v.used.provisional_action === 1 && v.used.action === 1, "3. with the sandbox D2 feature, unmapped combat text reserves one Main Action", v.used);
    const v2 = T.validate(decl({ unmapped: [NOTE], steps: [{ id: "s1", type: "action", option: "look_up_floor" }] }), c);
    ok(v2.legal && !v2.used.reserved && v2.info.some((i) => i.code === "NO_RESERVATION"), "3b. no Main left: nothing is held, it is not refused, and the player is told", v2.info.map((i) => i.code));
    const liveV = T.validate(decl({ unmapped: [NOTE] }), R10()); ok(!liveV.used.reserved && liveV.used.action === 0, "3c. live contexts (no feature flag) are unchanged: versioned sandbox behaviour only");
    const b = { action: 1, bonus_action: 1, object_interaction: 1, movement_ft: 30, reaction: 1 }, res = v.used.reserved;
    const oi = T.reconcileReservation(b, res, { cost: "object_interaction", basis: BASIS });
    ok(oi.ok && oi.budget.object_interaction === 0 && oi.budget.action === 1 && oi.released.action === 1, "3d. GM rules object interaction: OI charged, the held action comes back (no double charge)", oi);
    const oi2 = T.reconcileReservation(Object.assign({}, b, { object_interaction: 0 }), res, { cost: "object_interaction", basis: BASIS });
    ok(!oi2.ok && oi2.code === "RULED_COST_UNAVAILABLE" && oi2.budget.action === 1, "3e. (ruling 2 supersedes CC-010.1) OI already used: no automatic switch to the action; nothing charged until a ruling names a resource", oi2);
    const act = T.reconcileReservation(b, res, { cost: "action", basis: BASIS }); ok(act.ok && act.budget.action === 0 && Object.keys(act.charged).length === 1, "3f. GM rules a Main Action: exactly one action charged");
    const none = T.reconcileReservation(b, res, { cost: "none", basis: BASIS }); ok(none.ok && JSON.stringify(none.budget) === JSON.stringify(b), "3g. GM rules it free: nothing charged");
    const fail = T.reconcileReservation(Object.assign({}, b, { bonus_action: 0 }), res, { cost: "bonus_action", basis: BASIS });
    ok(!fail.ok && fail.code === "RULED_COST_UNAVAILABLE" && fail.budget.bonus_action === 0 && fail.budget.action === 1, "3h. an unaffordable ruling changes nothing (atomic)", fail); }
  // ---- 4. compound actions show exact committed and pending parts ----
  { const step = { id: "c1", type: "free", kind: "custom", text: NOTE }, events = [{ event_id: "evt_9001" }, { event_id: "evt_9002" }];
    const progress = { completed: [], interrupted_step: "c1", reason: "both hands occupied", substeps: { c1: [
      { text: "Enter shed", status: "completed", event_id: "evt_9001" }, { text: "Check behind", status: "completed", event_id: "evt_9002" }, { text: "Close door", status: "pending", reason: "both hands were occupied" }] } };
    const rows = T.compoundRows(step, progress, events);
    ok(rows.map((r) => r.text + ":" + r.status).join("|") === "Enter shed:completed|Check behind:completed|Close door:pending" && rows[2].reason === "both hands were occupied", "4. evidence-backed parts are shown exactly", rows);
    const fab = T.compoundRows(step, { substeps: { c1: [{ text: "Close door", status: "completed" }] } }, events);
    ok(fab[0].status === "unverified", "4b. a part reported completed without an event is shown as unverified, never completed", fab);
    const single = T.compoundRows(step, { completed: [], interrupted_step: "c1", reason: "hands" }, events);
    ok(single.length === 1 && single[0].status === "interrupted" && single[0].text === NOTE, "4c. without part-by-part evidence the step is one row: no sub-steps invented from its text", single);
    const sp = T.compoundRows({ id: "s1", type: "speech", text: "Lantern to me." }, { completed: ["s1"] }, []); ok(sp[0].status === "said" && sp[0].reply === false, "4d. completed speech reads 'said' with no reply recorded, not 'resolved'", sp); }
  // ---- 5. current state agrees with the committed cursor; projection defects classified ----
  { const a = PA.audit();
    ok(a.findings.cursor.state_revision === a.source.events && a.findings.cursor.state_ledger_head === a.findings.cursor.last_event && a.findings.cursor.context_event === a.findings.cursor.last_event,
       "5. the exported state's revision, ledger head and turn context are the committed cursor", a.findings.cursor);
    ok(a.findings.identity.length === 1 && a.findings.identity[0].targets.join() === "barn_door,shed_door" && a.findings.identity[0].class === "authoritative_state_defect", "5b. the shed door's two target ids are found and classified (not edited)");
    ok(a.findings.doors.length === 0, "5c. with the identity resolved, no scene or context contradicts the authoritative door state", a.findings.doors);
    ok(a.findings.hands.length > 0 && a.findings.hands.every((h) => h.class === "projection_defect" && /never written as a structured hand record/.test(h.note)), "5d. hand mismatches are classified as projection-from-equipment defects, not ledger errors");
    ok(a.findings.stale_feed.length === 0 && a.voided.length >= 1, "5e. voided narration never appears as current feed", a.voided); }
  // ---- 8. explicit End Turn stays distinct (contract + v2) ----
  { const c = R10(), v = T.validate(decl({ steps: [{ id: "s1", type: "speech", text: "Steady." }] }), c);
    ok(v.ends_turn === false && T.validate(decl({ end_turn: true, steps: [{ id: "s1", type: "speech", text: "Steady." }] }), c).ends_turn === true, "8. a submission continues the turn; End Turn ends it");
    const z = R10(); z.budget = { action: 0, bonus_action: 0, reaction: 0, movement_ft: 0, object_interaction: 0 };
    const p = V2.add(V2.newPlan(z), { slot: "speech", speech: { text: "Breathe." } }); ok(V2.evaluate(p, z).legal && V2.evaluate(p, z).ends_turn === false, "8b. v2 (D7): at zero budget, brief speech is allowed and the turn still waits for End Turn"); }

  // ---- browser (emulated iPhone 13) ----
  const MOCK = fs.readFileSync(path.join(UI, "test_datapad_ui.cjs"), "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1];
  const STATE = JSON.parse(fs.readFileSync(path.join(REPO, "development/.qa/state_hask.json"), "utf8"));
  const browser = await chromium.launch(), ctxB = await browser.newContext(devices["iPhone 13"]), errs = [];
  const open = async (ctx, extra) => { const st = clone(STATE); st.turn_context = ctx; Object.assign(st, extra || {}); const pg = await ctxB.newPage(); pg.on("pageerror", (e) => errs.push(e.message));
    await pg.addInitScript(({ mock, st }) => { window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st }); await pg.goto(require(path.join(UI, "hosted_url.cjs")).hostedUrl(path.join(UI, "genesis_datapad.html"))); await pg.waitForSelector("#submitTurn"); return pg; };
  { const c = R10(); c.contract_features = ["provisional_reservation"]; const p = await open(c);
    await p.locator("#w_note").scrollIntoViewIfNeeded(); await p.tap("#w_note"); await p.keyboard.type(NOTE); await p.waitForTimeout(500);
    const head = (await p.locator("#liveCheck .check > b").first().textContent()).trim();
    ok(/GM must rule/.test(head) && !/legal/i.test(head), "B1. on the phone, a custom note never shows a green 'Legal turn'", head);
    const eco = await p.locator("#liveBudget .eco").evaluateAll((xs) => xs.map((x) => x.className + "|" + x.textContent));
    ok(eco.some((x) => /eco--reserved/.test(x) && /Action: 0 remaining · 1 reserved for the GM's ruling/.test(x)), "B2. the tracker shows the Main Action as reserved (not spent), with its count", eco);
    ok(/Main Action reserved/.test(await p.locator("#notePending").textContent()), "B2b. the note chip says the action is reserved until the ruling");
    ok((await p.locator("#submitTurn").textContent()).includes("turn continues"), "B3. the CC-010 submit label is preserved");
    const box = await p.locator("#submitTurn").boundingBox(); ok(box && box.height >= 44, "B4. submit stays a full-size touch target", box);
    const fold = await p.locator("#liveCheck details.pf-more").count(); ok(fold === 1 && !(await p.locator("#liveCheck details.pf-more").evaluate((d) => d.open)), "B5. the standing explanation is folded; risks and GM notes stay visible");
    await p.locator("#liveCheck details.pf-more summary").focus(); await p.keyboard.press("Enter"); ok(await p.locator("#liveCheck details.pf-more").evaluate((d) => d.open), "B6. keyboard opens the details (Enter on the summary)");
    ok(await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth) <= 1, "B7. no horizontal overflow at phone width"); }
  { const c = clone(FX.contexts.round9_after_stop.ctx); c.plan_result = Object.assign({}, c.plan_result || {}, { stop_kind: "interrupted", completed: 2, reason: "both hands occupied", substeps: { s4: [
      { text: "Enter shed", status: "completed", event_id: "evt_1376" }, { text: "Check behind", status: "completed", event_id: "evt_1377" }, { text: "Close door", status: "pending", reason: "both hands were occupied" }] } });
    const p = await open(c, { feed: [{ event_id: "evt_1376", who: "gm", text: "a" }, { event_id: "evt_1377", who: "gm", text: "b" }] });
    const items = await p.locator("ul.compound li").allTextContents();
    ok(items.join("|") === "Enter shed: done|Check behind: done|Close door: not yet done (both hands were occupied)" || items.join("|") === "Enter shed: done|Check behind: done|Close door: not done yet (both hands were occupied)", "B9. the Datapad lists the compound parts exactly as evidenced", items);
    ok(await p.locator("#pendingSteps, .check.interrupt").count() >= 1, "B10. pending work stays visible after the interruption"); }
  { const p = await open(R10());
    const hist = await p.locator(".previous-history .pill.hist").count(), cur = await p.locator(".now .now-cursor").textContent().catch(() => "");
    ok(hist > 0 && /As of evt_/.test(await p.locator(".previous-history .pill.hist").first().textContent()), "B11. earlier narrative is labelled with the record point it was written at", hist);
    ok(/as of evt_1417 \(rev 1125\)/.test(cur), "B12. the current-state strip names the committed cursor it reflects", cur); }
  ok(errs.length === 0, "no page errors", errs);
  await browser.close();
  ok(JSON.stringify(PROTECT.map(sha)) === JSON.stringify(before), "no live gameplay, ledger, sheet or catalog file changed");
  console.log(fails ? fails + " FAILED" : "all " + n + " passed"); process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
