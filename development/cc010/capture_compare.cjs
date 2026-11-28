// Same composed combat turn rendered by two Datapad builds (Chromium, iPhone 13 emulation). Usage: node capture_compare.cjs <label> <page.html>
const { chromium, devices } = require("playwright"), fs = require("fs"), path = require("path");
const REPO = path.join(__dirname, "../.."), UI = REPO + "/campaigns/starwars_litrpg/ui";
const MOCK = fs.readFileSync(UI + "/test_datapad_ui.cjs", "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1];
const st = JSON.parse(fs.readFileSync(REPO + "/development/.qa/state_hask.json")); st.turn_context = require("../cc009/fixtures/hask_r2_round9_10.json").contexts.round10_start.ctx;
(async () => { const [label, file] = process.argv.slice(2), b = await chromium.launch(), c = await b.newContext(devices["iPhone 13"]), p = await c.newPage();
  await p.addInitScript(({ mock, st }) => { window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st });
  await p.goto(require(UI + "/hosted_url.cjs").hostedUrl(file)); await p.waitForSelector("#submitTurn");
  for (const s of ['input[name=action][value=look_up_floor]', 'input[name=movement][value=to_rake]']) { await p.locator(s).scrollIntoViewIfNeeded(); await p.tap(s); }
  await p.locator("#w_note").scrollIntoViewIfNeeded(); await p.tap("#w_note"); await p.keyboard.type("Wedge the rake handle under the hatch bar"); await p.waitForTimeout(500);
  await p.locator("#submitTurn").scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, 120)); await p.waitForTimeout(200);
  await p.screenshot({ path: path.join(__dirname, "captures/compare", label + "_iphone13_submit.png") });
  console.log(label, JSON.stringify(await p.evaluate(() => ({ submit: document.querySelector("#submitTurn").textContent, chips: [...document.querySelectorAll(".composer .budget .pill")].map((e) => e.textContent) }))));
  await b.close(); })();
