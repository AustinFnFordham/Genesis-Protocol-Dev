// CC-010 phase A: measurable UX audit of the existing player UIs (read-only; writes only to development/cc010/captures + evidence).
// ENGINE CAVEAT: only Chromium is installed here. Device profiles are Chromium EMULATION (viewport, DPR, touch, UA). This is
// NOT Safari/WebKit, NOT a real iPhone/iPad, and NOT Edge. Results say exactly that.
// Usage: node development/cc010/audit_ui.cjs <before|after>
"use strict";
const { chromium, devices } = require("playwright");
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const REPO = path.join(__dirname, "../.."), UI = path.join(REPO, "campaigns/starwars_litrpg/ui"), tag = process.argv[2] || "before";
const SHOTS = path.join(__dirname, "captures", tag); fs.mkdirSync(SHOTS, { recursive: true });
const hosted = require(path.join(UI, "hosted_url.cjs")).hostedUrl;
const MOCK = fs.readFileSync(path.join(UI, "test_datapad_ui.cjs"), "utf8").match(/const MOCK = `([\s\S]*?)`;/)[1];
const STATE = JSON.parse(fs.readFileSync(path.join(REPO, "development/.qa/state_hask.json"), "utf8"));
const SCENE_CTX = JSON.parse(fs.readFileSync(path.join(UI, "fixtures/hask_r2_sequencer.json"), "utf8"));
const COMBAT_CTX = require(path.join(REPO, "development/cc009/fixtures/hask_r2_round9_10.json")).contexts.round10_start.ctx;
const PROFILES = {
  iphone_13: Object.assign({}, devices["iPhone 13"]),
  ipad_portrait: Object.assign({}, devices["iPad Pro 11"]),
  ipad_landscape: Object.assign({}, devices["iPad Pro 11 landscape"]),
  desktop_1366: { viewport: { width: 1366, height: 900 }, deviceScaleFactor: 1, isMobile: false, hasTouch: false },
};
const PAGES = {
  datapad_scene: { url: () => hosted(path.join(UI, "genesis_datapad.html")), ctx: SCENE_CTX, ready: "#submitTurn" },
  datapad_combat: { url: () => hosted(path.join(UI, "genesis_datapad.html")), ctx: COMBAT_CTX, ready: "#submitTurn" },
  combat_playtest: { url: () => "file://" + execFileSync("python3", ["-B", path.join(REPO, "development/combat_slice/build_playtest.py")]).toString().trim(), ready: "[data-card]" },
};
function measure() {
  const vis = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none"; };
  const name = (e) => (e.getAttribute("aria-label") || e.getAttribute("aria-labelledby") && document.getElementById(e.getAttribute("aria-labelledby"))?.textContent || e.getAttribute("title") ||
    (e.labels && e.labels[0] && e.labels[0].textContent) || e.getAttribute("placeholder") || (e.tagName !== "INPUT" && e.tagName !== "TEXTAREA" && e.tagName !== "SELECT" ? e.textContent : "") || "").trim();
  const inter = [...document.querySelectorAll("button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex]:not([tabindex='-1'])")].filter(vis);
  const desc = (e) => e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + (e.className && typeof e.className === "string" ? "." + e.className.trim().split(/\s+/).slice(0, 2).join(".") : "");
  // the effective target of a checkbox/radio is its label when it has one (wrapping or for=)
  const hit = (e) => { const l = (e.type === "checkbox" || e.type === "radio") && (e.closest("label") || (e.labels && e.labels[0])); return (l || e).getBoundingClientRect(); };
  const small = inter.filter((e) => { const r = hit(e); return (r.width < 44 || r.height < 44) && !(e.tagName === "A" && getComputedStyle(e).display === "inline"); });
  let fv = 0; for (const ss of document.styleSheets) { try { for (const r of ss.cssRules) if (/:focus-visible/.test(r.cssText)) fv++; } catch (e) {} }
  const ids = {}; document.querySelectorAll("[id]").forEach((e) => { ids[e.id] = (ids[e.id] || 0) + 1; });
  const de = document.documentElement, wide = [...document.body.querySelectorAll("*")].filter((e) => vis(e) && e.getBoundingClientRect().right > de.clientWidth + 1 && getComputedStyle(e).position !== "fixed")
    .filter((e) => !e.closest("[style*='overflow'],pre,table,.scroller,[class*='scroll']")).slice(0, 5).map(desc);
  return { overflow_x: de.scrollWidth > de.clientWidth + 1, scroll_width: de.scrollWidth, client_width: de.clientWidth, overflowing_elements: wide,
    interactive: inter.length, small_targets: small.length, small_samples: [...new Set(small.map(desc))].slice(0, 8),
    unlabeled: inter.filter((e) => !name(e)).map(desc).slice(0, 8), unlabeled_count: inter.filter((e) => !name(e)).length,
    live_regions: document.querySelectorAll("[aria-live],[role=status],[role=alert],[role=log]").length, focus_visible_rules: fv,
    inline_style_elements: document.querySelectorAll("[style]").length, duplicate_ids: Object.keys(ids).filter((k) => ids[k] > 1) };
}
(async () => {
  const browser = await chromium.launch(), out = { tag, engine: "chromium " + browser.version() + " (emulated profiles; not WebKit/Safari, not real devices, not Edge)", results: {} };
  for (const [pk, pg] of Object.entries(PAGES)) for (const [dk, prof] of Object.entries(PROFILES)) {
    const ctx = await browser.newContext(prof), page = await ctx.newPage(), errs = []; page.on("pageerror", (e) => errs.push(e.message));
    if (pg.ctx) { const st = JSON.parse(JSON.stringify(STATE)); st.turn_context = pg.ctx; await page.addInitScript(({ mock, st }) => { if (!window.__store) window.__store = { "view/state": st }; eval(mock); }, { mock: MOCK, st }); }
    await page.goto(pg.url()); await page.waitForSelector(pg.ready, { timeout: 20000 }); await page.waitForTimeout(400);
    const m = await page.evaluate(measure); m.page_errors = errs;
    await page.screenshot({ path: path.join(SHOTS, pk + "__" + dk + ".png"), fullPage: false });
    const comp = page.locator(pk.startsWith("datapad") ? ".composer" : "#planner, #plan, main").first();
    if (await comp.count()) { await comp.scrollIntoViewIfNeeded(); await page.waitForTimeout(150); await page.screenshot({ path: path.join(SHOTS, pk + "__" + dk + "__builder.png") }); }
    out.results[pk + "/" + dk] = m; await ctx.close();
  }
  await browser.close();
  fs.mkdirSync(path.join(__dirname, "evidence"), { recursive: true });
  fs.writeFileSync(path.join(__dirname, "evidence", "ui_audit_" + tag + ".json"), JSON.stringify(out, null, 1) + "\n");
  for (const [k, m] of Object.entries(out.results)) console.log(k.padEnd(32), "ovfX", m.overflow_x ? "YES" : "no ", "small", String(m.small_targets).padStart(3) + "/" + String(m.interactive).padEnd(4), "unlab", String(m.unlabeled_count).padEnd(3), "live", m.live_regions, "fv", m.focus_visible_rules, "inline", m.inline_style_elements, "dupId", m.duplicate_ids.length, m.page_errors.length ? "ERR " + m.page_errors[0].slice(0, 60) : "");
})();
