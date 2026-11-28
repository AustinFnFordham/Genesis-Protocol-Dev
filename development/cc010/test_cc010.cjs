// CC-010 acceptance scenarios 1-12. Browser parts run in Chromium with Playwright device EMULATION (iPhone 13);
// that is not WebKit/Safari and not a real device. Never touches a campaign, ledger or dice file.
"use strict";
const { chromium, devices } = require("playwright");
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const REPO = path.join(__dirname, "../.."), UI = path.join(REPO, "campaigns/starwars_litrpg/ui");
const CAP = require("./shared/capability.js"), K = require("./shared/combo.js"), I = require("./shared/inspiration.js"), V2 = require("../cc009/turn_plan_v2.js");
const E = require("../combat_slice/engine.js"), CAT = require("../combat_slice/catalog.json"), SC = require("../combat_slice/scenarios.json"), F = require("../progression/framework.js");
const T = require(path.join(UI, "turn_contract.js")), FX = require("../cc009/fixtures/hask_r2_round9_10.json");
let fails = 0, n = 0; const ok = (c, m, x) => { n++; console.log((c ? "ok " : "FAIL ") + m + (c ? "" : " " + JSON.stringify(x == null ? "" : x).slice(0, 500))); if (!c) fails++; };
const clone = (x) => JSON.parse(JSON.stringify(x)), sha = (p) => crypto.createHash("sha256").update(fs.readFileSync(path.join(REPO, p))).digest("hex");
const PROTECT = ["campaigns/starwars_litrpg/runs/hask_meadow_r2/records/events.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/records/roll_log.jsonl", "api_bridge/gm/aero_character_runtime.yml", "development/combat_slice/catalog.json"];
const before = PROTECT.map(sha);
const IX = require("./tools_build_index.cjs").index;
const duel = (close) => { const s = E.newState(CAT, SC, "duelist", { seed: 7 }); if (close) Object.keys(s.dist).forEach((k) => (s.dist[k] = 5)); return s; };
const MOCK = fs.readFileSync(path.join(UI, "test_datapad_ui.cjs"), "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1];
const STATE = JSON.parse(fs.readFileSync(path.join(REPO, "development/.qa/state_hask.json"), "utf8"));

(async () => {
  // ---------- browser: Datapad combat composer on an emulated iPhone 13 ----------
  const browser = await chromium.launch(), ctxB = await browser.newContext(devices["iPhone 13"]), page = await ctxB.newPage(), errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  const st = clone(STATE); st.turn_context = clone(FX.contexts.round10_start.ctx);
  await page.addInitScript(({ mock, st }) => { if (!window.__store) window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st });
  const url = require(path.join(UI, "hosted_url.cjs")).hostedUrl(path.join(UI, "genesis_datapad.html"));
  await page.goto(url); await page.waitForSelector("#submitTurn");
  const tap = async (sel) => { await page.locator(sel).first().scrollIntoViewIfNeeded(); await page.tap(sel); await page.waitForTimeout(120); };
  // 1. compose a complex turn by touch, then edit it
  await tap('input[name=action][value=look_up_floor]'); await tap('input[name=movement][value=to_rake]'); await tap('input[type=checkbox][value=set_lantern_down], #set_lantern_down');
  const CUSTOM = "Wedge the rake handle under the hatch bar so it can't lift";
  await page.locator("#w_note").scrollIntoViewIfNeeded(); await page.tap("#w_note"); await page.keyboard.type(CUSTOM); await page.waitForTimeout(400);
  const lab1 = (await page.locator("#submitTurn").textContent()).trim();
  ok(/turn continues/.test(lab1), "1. a composed multi-part combat turn says Submit plan · turn continues (not 'end turn')", lab1);
  await tap('input[name=action][value=listen_left_wall]');
  ok((await page.locator("#w_note").inputValue()) === CUSTOM, "1b. changing the action keeps the player's own words", await page.locator("#w_note").inputValue());
  await page.reload(); await page.waitForSelector("#submitTurn"); await page.waitForTimeout(300);
  ok((await page.locator("#w_note").inputValue()) === CUSTOM && await page.locator('input[name=action][value=listen_left_wall]').isChecked(), "1c. the edited draft survives a reload (no lost text)");
  const sticky = await page.evaluate(() => { const b = document.querySelector(".composer .budget"); return b && getComputedStyle(b).position; });
  ok(sticky === "sticky", "1d. the remaining budget stays in view while the plan scrolls", sticky);
  const ow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); ok(ow <= 1, "1e. no horizontal overflow on the phone", ow);
  // 2. custom actions visibly disclose provisional costs
  const chip = page.locator(".composer .budget .pill.provisional");
  const decl = { actor: "aero", source: "composer", freeform: "", speech: null, actions: [], bonus_actions: [], movement: null, objects: [], reactions: [], unmapped: [], steps: [{ id: "c1", type: "free", kind: "custom", text: CUSTOM }] };
  const v = T.validate(decl, clone(FX.contexts.round10_start.ctx));
  ok(v.used.provisional_action === 1 && v.used.action === 1 && /counts as your action until then/.test(v.preview[0].text), "2. the contract reports the held action as provisional and the preview says so", { used: v.used, p: v.preview[0] });
  const noteChip = page.locator("#notePending"); const chipText = (await noteChip.count()) ? (await noteChip.textContent()) : null;
  ok(chipText && /GM rules its cost/.test(chipText), "2b. the combat note (unmapped text) now discloses that the GM rules its cost, in the budget strip", chipText);
  const vm = CAP.present(CAP.adapt("custom_intent", { text: CUSTOM }, { combat: true }));
  ok(vm.provisional && /^Provisional: Action/.test(vm.cost) && !vm.actionable, "2c. the shared card for a custom intent shows 'Provisional: Action' and is not executable by itself", vm.cost);
  // 3. a partial submission does not end the turn (or combat)
  ok(await page.locator("#endTurn").isChecked() === false && /turn continues/.test((await page.locator("#submitTurn").textContent())), "3. without 'End my turn' the submission keeps the turn open");
  await tap("#endTurn"); const lab2 = (await page.locator("#submitTurn").textContent()).trim();
  ok(lab2 === "Submit and end turn", "3b. ticking End my turn changes the button to Submit and end turn", lab2);
  const c3 = clone(FX.contexts.round10_start.ctx), p3 = V2.add(V2.newPlan(c3), { slot: "speech", speech: { text: "Steady." } });
  ok(V2.evaluate(p3, c3).ends_turn === false, "3c. v2 (owner D7): only an explicit End Turn ends it");
  // 9. pending steps stay visible after interruption (the real round-9 halt)
  const st9 = clone(STATE); st9.turn_context = clone(FX.contexts.round9_after_stop.ctx);
  const p9 = await ctxB.newPage(); await p9.addInitScript(({ mock, st }) => { window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st: st9 });
  await p9.goto(url); await p9.waitForSelector("#submitTurn"); const body9 = await p9.locator("body").innerText();
  ok(/Lantern to me|lantern/i.test(body9) && /interrupted|not yet|pending|unattempted|still to do/i.test(body9), "9. after the round-9 interruption the unresolved steps are shown", body9.slice(0, 200));
  ok(errs.length === 0, "no page errors in the Datapad", errs);
  await browser.close();

  // ---------- combos (Atomic slice is the authority) ----------
  const s = duel(true), owned = s.actors.aero.profiles;
  // 4. valid candidates use only legally available capabilities
  const insp = new I.Inspiration(E, IX), list = insp.suggest(s, "aero", "ilsa");
  const avail = list.filter((x) => x.state === "available");
  ok(avail.length > 0 && avail.every((x) => x.components.every((c) => owned.includes(c.pid)) && E.validatePlan(s, "aero", x.components.filter((c) => !(CAT.profiles[c.pid].cost || {}).reaction).map((c) => ({ pid: c.pid, target: "ilsa" }))).legal),
     "4. every 'available' suggestion is owned and passes engine.validatePlan", avail.map((x) => x.name.text));
  ok(IX.edges.every((e) => typeof e.basis === "string" && /catalog\.|engine\./.test(e.basis)) && IX.relations_without_structured_basis.includes("suppresses"), "4b. every index edge cites a structured basis; relations without one (suppresses) are reported, not invented");
  // 5. locked abilities visible as inspiration, never executable; and never in the live combat rail (CMT-001 §1)
  const s5 = duel(true); s5.actors.aero.profiles = s5.actors.aero.profiles.filter((p) => p !== "flow_strike");
  const lk = new I.Inspiration(E, IX).suggest(s5, "aero", "ilsa").filter((x) => x.components.some((c) => c.pid === "flow_strike"));
  ok(lk.length > 0 && lk.every((x) => x.state === "locked" && !x.executable && x.reasons.some((r) => r.code === "NOT_GRANTED")), "5. combos needing an unowned ability show as locked with the reason, never executable");
  const d5 = CAP.adapt("engine_profile", Object.assign({ pid: "flow_strike" }, CAT.profiles.flow_strike), { owned: s5.actors.aero.profiles });
  ok(!CAP.present(d5, { mode: "inspiration" }).actionable && CAP.present(d5, { mode: "inspiration" }).visible && !CAP.present(d5, { mode: "combat_rail" }).visible, "5b. the locked card is visible in the opt-in inspiration view, hidden from the combat rail");
  // 6. suggestions respect budgets and timing
  const two = K.classify(E, s, "aero", [{ pid: "saber_strike" }, { pid: "saber_strike" }], { target: "ilsa" });
  ok(two.state === "over_budget" && !two.executable, "6. two Main actions with one Main budget is over budget, not offered as available", two.reasons.map((r) => r.code));
  const rx = K.classify(E, s, "aero", [{ pid: "saber_strike" }, { pid: "riposte" }], { target: "ilsa" });
  ok(rx.reserved_reactions.includes("riposte") && rx.state !== "timing", "6b. a reaction in a combo is a reserved trigger, not a turn step");
  const far = K.classify(E, duel(false), "aero", [{ pid: "saber_strike" }, { pid: "flow_strike" }], { target: "ilsa" });
  ok(far.state === "conditional" && far.reasons.some((r) => r.code === "OUT_OF_REACH"), "6c. out of reach the same combo is conditional, with the setup it needs", far.reasons.map((r) => r.code));
  const off = duel(true); off.switches.secondary_action = false;
  ok(K.classify(E, off, "aero", [{ pid: "feint" }, { pid: "saber_strike" }], { target: "ilsa" }).state === "locked", "6d. Secondary components are locked when the ruleset has no Secondary (owner D8)");
  // 7. a Combo does not become a Maneuver by being named
  let c = K.newCombo([{ pid: "saber_strike" }, { pid: "flow_strike" }], { actor: "aero" }); c = K.rename(c, "Mocking Crane");
  const ms = K.maneuverStatus(c, null);
  ok(c.kind === "combo" && !ms.is_maneuver && ms.missing.includes("purchase_receipt") && c.mechanical_benefit === null, "7. a named combo is still a combo: no purchase, no benefit, not a Maneuver", ms);
  ok(!K.maneuverStatus(c, { purchase_receipt: "r1", authored_benefit: "x", status: "owner_approved" }).is_maneuver, "7b. even with an entitlement, a stored combo record never turns itself into a Maneuver");
  ok((() => { try { K.deserialize(JSON.stringify({ schema: "genesis-combo/0.1/library", combos: [Object.assign(clone(c), { kind: "maneuver" })] })); return false; } catch (e) { return true; } })(), "7c. the combo library refuses records claiming to be Maneuvers");
  // 8. player-authored names persist through edits
  let e8 = K.editComponents(c, [{ pid: "unarmed_strike" }, { pid: "flow_strike" }]); e8 = K.move(e8, 1, 0); e8 = K.withGeneratedName(e8, "Echani Palm Flow");
  ok(e8.name.text === "Mocking Crane" && e8.name.source === "player", "8. edits, reordering and the name generator never overwrite the player's name", e8.name);
  const lib = K.deserialize(K.serialize([e8])); ok(lib[0].name.text === "Mocking Crane" && JSON.stringify(lib[0].components) === JSON.stringify(e8.components), "8b. saving and loading keeps the name and components");
  const g8 = K.editComponents(K.newCombo([{ pid: "feint" }], { generated: "False Cut" }), [{ pid: "taunt" }]); ok(g8.name === null, "8c. a generated name that no longer fits the components is dropped, not kept as if chosen");
  // shared to the Turn Builder
  const acts = K.toV2Activities(e8, CAT, "ilsa"); ok(acts.length === 2 && acts.every((a) => V2.SLOTS.includes(a.slot)) && acts[0].combo.name === "Mocking Crane", "8d. a combo hands the Turn Builder v2 activities with the same slots");
  // 10. accepted events, not drafts, drive Flow
  const draft = [{ kind: "combo_confirmed", combo: "blade_and_body", turn: 1 }, { kind: "action_resolved", actor: "aero", pid: "saber_strike", turn: 1 }];
  ok(I.flow(draft, { actor: "aero" }).total === 0, "10. drafts (no event id / not accepted) score nothing");
  const acc = [{ event_id: "e1", accepted: true, kind: "action_resolved", actor: "aero", pid: "saber_strike", turn: 1 }, { event_id: "e2", accepted: true, kind: "action_resolved", actor: "aero", pid: "flow_strike", turn: 1 },
               { event_id: "e3", accepted: true, kind: "combo_confirmed", combo: "blade_and_body", turn: 1 }, { event_id: "e3", accepted: true, kind: "combo_confirmed", combo: "blade_and_body", turn: 1 },
               { event_id: "e4", accepted: true, kind: "combo_confirmed", combo: "blade_and_body", turn: 2 }];
  const f = I.flow(acc, { actor: "aero" });
  ok(f.total > 0 && f.items.every((i) => i.event_id && i.why) && f.items.filter((i) => i.event_id === "e3").length === 1 && f.items.find((i) => i.event_id === "e4").points < f.items.find((i) => i.event_id === "e3").points,
     "10b. Flow is itemised by accepted event, duplicates ignored, repeats decay (anti-farm)", f.items);
  ok(f.mechanical_effect === "none" && I.flow(acc, { actor: "aero", enabled: false }) === null, "10c. Flow has no mechanical effect and switches off cleanly");
  const fromEngine = E.confirmedCombos(s, []); ok(Array.isArray(fromEngine) && fromEngine.length === 0, "10d. no resolved events → the engine confirms no combo");
  // 11. works without AI naming; suggestions are cached, not polled
  const before11 = insp.computeCount; insp.suggest(s, "aero", "ilsa"); insp.suggest(s, "aero", "ilsa");
  ok(list.every((x) => x.name && x.name.source === "generated" && x.name.text.length > 2) && insp.computeCount === before11, "11. deterministic names with no model; unchanged state reuses the cache", { before11, after: insp.computeCount });
  const s11 = clone(s); s11.actors.aero.used = Object.assign({}, s11.actors.aero.used, { main: 1 }); insp.suggest(Object.assign(s11, { catalog: s.catalog }), "aero", "ilsa");
  ok(insp.computeCount === before11 + 1, "11b. a relevant state change refreshes once");
  ok(I.generateName([{ pid: "feint" }, { pid: "saber_strike" }]).text === I.generateName([{ pid: "feint" }, { pid: "saber_strike" }]).text, "11c. names are deterministic");
  // 12. progression and character-creation data use the same presentation contract
  const AV = require("../progression/fixtures/aero_vertical/aero_vertical.js").build(), tree = AV.trees.find((t) => t.id === "mastery:echani_strike"), node = tree.nodes[0];
  const pd = CAP.adapt("progression_node", { tree, node }, { executableBlockers: F.executableBlockers, held: false }), pv = CAP.present(pd, { mode: "preview" });
  ok(CAP.validate(pd).ok && pv.state === "locked" && !pv.actionable && pd.authority.by === "progression.executableBlockers", "12. a CC-008 progression node renders through the same card contract, locked and non-executable", pv.reasons);
  const cd = CAP.adapt("creator_preview", { id: "echani_martial_arts_training", name: "Martial Arts Training", description: "Echani species trait", tags: ["species", "echani"] });
  ok(CAP.validate(cd).ok && !CAP.present(cd).actionable, "12b. a Character Creator preview uses the same contract and can't execute");
  const ctxOpt = FX.contexts.round10_start.ctx.options[0], od = CAP.adapt("turn_context_option", ctxOpt, {}); ok(CAP.validate(od).ok && CAP.present(od).slot === "main", "12c. live turn-context options adapt to the same descriptor");
  const all = Object.keys(CAT.profiles).map((pid) => CAP.adapt("engine_profile", Object.assign({ pid }, CAT.profiles[pid]), { owned, ruleset: { secondary_action: false } }));
  ok(all.every((d) => CAP.validate(d).ok) && all.filter((d) => d.slot === "secondary").every((d) => d.availability.state === "hidden"), "12d. all " + all.length + " catalog profiles adapt cleanly; Secondary ones are hidden without the ruleset");
  ok(!/style=|\.style\./.test(fs.readFileSync(path.join(__dirname, "shared/capability.js"), "utf8")), "12e. the shared renderer uses classes only (no inline styling)");
  ok(JSON.stringify(PROTECT.map(sha)) === JSON.stringify(before), "no campaign, sheet or catalog file changed during the run");
  console.log(fails ? fails + " FAILED" : "all " + n + " passed"); process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
