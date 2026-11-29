// Emulated iPhone 13 (Chromium; not Safari) capture of the compact preflight with a reserved note. Usage: node capture.cjs
const { chromium, devices } = require("playwright"), fs = require("fs"), path = require("path");
const REPO = path.join(__dirname, "../.."), UI = REPO + "/campaigns/starwars_litrpg/ui";
const MOCK = fs.readFileSync(UI + "/test_datapad_ui.cjs", "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1];
const st = JSON.parse(fs.readFileSync(REPO + "/development/.qa/state_hask.json")); st.turn_context = JSON.parse(JSON.stringify(require("../cc009/fixtures/hask_r2_round9_10.json").contexts.round10_start.ctx));

(async () => { const b = await chromium.launch(), c = await b.newContext(devices["iPhone 13"]), p = await c.newPage();
  await p.addInitScript(({ mock, st }) => { window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st });
  await p.goto(require(UI + "/hosted_url.cjs").hostedUrl(UI + "/genesis_datapad.html")); await p.waitForSelector("#submitTurn");
  await p.tap('input[name=movement][value=to_rake]'); await p.locator('input[value=set_lantern_down]').scrollIntoViewIfNeeded(); await p.tap('input[value=set_lantern_down]'); await p.waitForTimeout(300);
  await p.locator("#w_note").scrollIntoViewIfNeeded(); await p.tap("#w_note"); await p.keyboard.type("Step inside, check behind me, then close the door"); await p.waitForTimeout(500);
  await p.locator("#liveBudget").scrollIntoViewIfNeeded(); await p.screenshot({ path: path.join(__dirname, "captures/iphone13_budget_movement.png") });
  await p.locator("input[value=clip_hilt]").scrollIntoViewIfNeeded(); await p.waitForTimeout(150);
  await p.screenshot({ path: path.join(__dirname, "captures/iphone13_object_hints.png") }); await b.close(); })();
