"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const http = require("node:http");
const path = require("node:path");
const {chromium, webkit, devices} = require(process.env.GENESIS_PLAYWRIGHT_MODULE || "playwright");

const here = __dirname;
const root = path.dirname(here);
const scenarios = {reading:"interpreted", dialogue:"dialogue", sequencer:"complex", review:"interpreted"};
const themes = ["default","cool","warm","mono"];
const evidence = path.join(here, "evidence");
const mime = {".js":"text/javascript", ".css":"text/css", ".html":"text/html", ".webp":"image/webp", ".png":"image/png", ".svg":"image/svg+xml"};

async function serve(request, response) {
  const pathname = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
  const file = path.resolve(root, "." + pathname);
  if (!file.startsWith(root + path.sep)) {
    response.writeHead(404).end();
    return;
  }
  try {
    const data = await fs.readFile(file);
    response.writeHead(200, {"Content-Type":mime[path.extname(file)] || "application/octet-stream"});
    response.end(data);
  } catch {
    response.writeHead(404).end();
  }
}

function geometry() {
  const box = selector => {
    const {x,y,width,height} = document.querySelector(selector).getBoundingClientRect();
    return [x,y,width,height].map(value => Math.round(value * 100) / 100);
  };
  const keys = [...document.querySelectorAll("button.instrument-key")];
  const core = document.querySelector(".core-hit");
  const hit = [...keys,core].map(node => node.getBoundingClientRect());
  const intersections = hit.flatMap((a,i) => hit.slice(i + 1).filter(b =>
    Math.min(a.right,b.right) - Math.max(a.left,b.left) > .25 &&
    Math.min(a.bottom,b.bottom) - Math.max(a.top,b.top) > .25));
  return {
    viewport:[innerWidth,innerHeight], command:box(".command"), housing:box(".assembly"),
    core:box(".object-art[data-core]"), world:box(".world"), workbench:box(".workbench"),
    tapSizes:hit.map(r => [r.width,r.height].map(value => Math.round(value * 100) / 100)),
    safeBottom:Math.round((innerHeight - Math.max(...hit.map(r => r.bottom))) * 100) / 100,
    overlaps:intersections.length,
    keys:keys.map(key => key.textContent),
    sceneRoles:getComputedStyle(document.documentElement).getPropertyValue("--theme-environment-filter").trim(),
    sceneGrade:[".environment",".foreground",".atmosphere"].map(selector => {
      const style=getComputedStyle(document.querySelector(selector));
      return [style.filter,style.backgroundImage];
    })
  };
}

async function inspect(engine, browser, address) {
  const context = await browser.newContext({
    ...devices["iPhone 13"], viewport:{width:390,height:844}, deviceScaleFactor:3
  });
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));

  async function load(view, params={}, phase="ui-05.3") {
    const request = new URLSearchParams({view, case:scenarios[view] || "interpreted", ...params});
    await page.goto(address + "/" + phase + "/screen.html?" + request);
    await page.evaluate(() => Promise.all([...document.images].map(image => image.decode())));
    return page.evaluate(geometry);
  }

  async function capture(name, scale="css") {
    if (engine === "webkit") await page.screenshot({path:path.join(evidence,name+".png"),scale});
  }

  async function scenePixels() {
    const hideInk = await page.addStyleTag({content:".world-hud,.landmark,.world-title{visibility:hidden!important}"});
    try {
      await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
      const world = await page.locator(".world").boundingBox();
      const clip = {x:world.x+1,y:world.y+1,width:Math.floor(world.width)-2,height:Math.floor(world.height)-2};
      return await page.screenshot({clip,scale:"css"});
    } finally {
      await hideInk.evaluate(node => node.remove());
    }
  }

  const comparisons = [];
  for (const view of Object.keys(scenarios)) {
    const previous = await load(view, {theme:"default"}, "ui-05.2");
    const originalScene = await scenePixels();
    for (const theme of themes) {
      const sample = await load(view,{theme});
      for (const part of ["command","housing","core","world","workbench"]) {
        assert.deepEqual(sample[part],previous[part],engine+" "+view+" "+theme+" "+part);
      }
      assert.deepEqual(sample.viewport,[390,844]);
      assert.equal(sample.sceneRoles,"", "UI preferences do not supply scene lighting");
      const art = await scenePixels();
      if (!art.equals(originalScene)) {
        const tmp = require("node:os").tmpdir();
        await fs.writeFile(path.join(tmp,"genesis-053-a.png"),originalScene);
        await fs.writeFile(path.join(tmp,"genesis-053-b.png"),art);
      }
      assert.ok(art.equals(originalScene),engine+" "+view+" "+theme+" changed scene pixels");
      assert.ok(Math.abs(sample.housing[1]+sample.housing[3]-844)<.05);
      assert.ok(sample.tapSizes.every(size => size.every(dimension => dimension >= 44)));
      assert.equal(sample.overlaps,0);
      assert.ok(sample.safeBottom >= 23);
      if (view === "reading") await capture("theme-"+theme);
      else if (theme === "default") await capture(view);
      comparisons.push({view,theme,scenePixels:"identical to UI-05.2 Genesis Default",...sample});
    }
  }

  await load("reading",{safe:"34"});
  const modeled = await page.evaluate(geometry);
  assert.ok(modeled.safeBottom >= 34);
  assert.deepEqual(modeled.keys,["Speak","Act","Skill","Move"]);
  await page.getByRole("button",{name:"Investigations and assessments"}).click();
  assert.deepEqual(await page.locator(".action-meta span").allTextContents(),["Inspect","Assess"]);
  await page.getByRole("button",{name:"Available movement"}).click();
  assert.deepEqual(await page.locator(".action-meta span").allTextContents(),["Movement"]);
  await page.getByRole("button",{name:"All scene opportunities"}).click();
  assert.equal(await page.locator(".action-object").count(),6);

  await load("dialogue");
  const replies = page.locator(".reply");
  assert.equal(await replies.count(),5);
  await replies.first().click();
  const chosenReply = await page.evaluate(() => window.ThresholdStudy.quotes[0]);
  await page.getByRole("button",{name:"Open selected reply draft"}).click();
  assert.equal(await page.locator("#intent").inputValue(),chosenReply);
  const own = "  I signal Wick.\nThen I wait.  ";
  await page.locator("#intent").fill(own);
  await page.getByRole("button",{name:"Review proposed actions"}).click();
  await page.getByRole("button",{name:"Build the example plan"}).click();
  await page.getByRole("button",{name:"Review the ordered plan"}).click();
  assert.equal(await page.locator("[data-original]").textContent(),own);
  const commit = page.getByRole("button",{name:"Submit Plan · visual specimen"});
  assert.equal(await commit.getAttribute("aria-disabled"),"true");
  await commit.click({force:true});
  assert.equal(await page.locator("#threshold").getAttribute("data-view"),"review");
  assert.equal(await page.getByRole("button",{name:/End Turn|authorized roll/i}).count(),0);
  await load("dialogue");
  await page.locator("#intent").fill(own);
  await page.locator(".reply").last().click();
  await page.getByRole("button",{name:"Open selected reply draft"}).click();
  assert.equal(await page.locator("#intent").inputValue(), own, "reply must preserve authored prose");

  await load("review",{case:"revision"});
  await page.getByRole("button",{name:"Revise the affected step"}).click();
  assert.equal(await page.locator("#threshold").getAttribute("data-view"),"revision");
  assert.match(await page.locator("#bench-content").innerText(), /Available prerequisite/i);
  await capture("revision");

  await load("reading");
  const avatar = page.getByRole("button",{name:/Aero, character access/});
  const close = page.getByRole("button",{name:"Close Character Access"});
  const dialog = page.getByRole("dialog",{name:"Aero"});
  await avatar.click();
  assert.equal(await close.evaluate(node => node === document.activeElement),true);
  assert.equal(await dialog.getByRole("listitem").count(),6);
  assert.equal(await dialog.getByRole("button").count(),1);
  assert.equal(await dialog.locator(".character-housing span").count(),4);
  assert.equal(await dialog.locator(".character-housing [data-plane=housing]").evaluate(node =>
    getComputedStyle(node).borderImageSource.includes("housing@3x.png")),true);
  const accessTree = await dialog.ariaSnapshot();
  assert.match(accessTree, /Close Character Access/);
  assert.match(accessTree, /Progression/);
  await capture("character");
  await capture("character-3x","device");
  await page.keyboard.press("Escape");
  await dialog.waitFor({state:"hidden"});
  await page.waitForFunction(() => document.activeElement.id === "avatar");
  await avatar.click();
  await close.click();
  await dialog.waitFor({state:"hidden"});
  await page.waitForFunction(() => document.activeElement.id === "avatar");

  if (engine === "webkit" && process.env.GENESIS_CONSOLE_PIXEL_DIR) {
    await overlayPixels();
  }

  async function overlayPixels() {
    const pixelDir = process.env.GENESIS_CONSOLE_PIXEL_DIR;
    await fs.mkdir(pixelDir,{recursive:true});
    const samples = [];
    for (const theme of themes) {
      await load("reading",{overlay:"1",theme});
      const regions = await page.evaluate(() => {
        const selector = ".character-header .part-label, #character-title, .character-stats span, .character-port strong, .character-port small, .close-ink";
        return [...document.querySelectorAll(selector)].map(node => {
          const range = document.createRange();
          range.selectNodeContents(node);
          const rect = range.getBoundingClientRect();
          const dpr = devicePixelRatio;
          node.dataset.measureInk = "";
          return {
            label:node.textContent.trim(),
            color:getComputedStyle(node).color.match(/\d+/g).slice(0,3).map(Number),
            bounds:[Math.floor(rect.left*dpr),Math.floor(rect.top*dpr),Math.ceil(rect.right*dpr),Math.ceil(rect.bottom*dpr)]
          };
        });
      });
      await page.screenshot({path:path.join(pixelDir,theme+"-ink.png")});
      await page.addStyleTag({content:"[data-measure-ink]{-webkit-text-fill-color:transparent!important}"});
      await page.screenshot({path:path.join(pixelDir,theme+"-background.png")});
      samples.push({theme,regions});
    }
    await fs.writeFile(path.join(pixelDir,"regions.json"),JSON.stringify(samples));
  }

  await page.setViewportSize({width:320,height:700});
  const enlarged = await load("sequencer",{text:"200",safe:"34"});
  assert.deepEqual(enlarged.viewport,[320,700]);
  assert.ok(enlarged.safeBottom >= 34);
  assert.equal(enlarged.overlaps,0);
  await capture("sequencer-large-320");
  await load("reading",{text:"200",overlay:"1",safe:"34"});
  const clippedCaptions = await page.locator(".character-port small").evaluateAll(captions =>
    captions.filter(caption => caption.getBoundingClientRect().bottom > caption.closest("li").getBoundingClientRect().bottom + .5)
      .map(caption => caption.textContent));
  assert.deepEqual(clippedCaptions,[]);
  await capture("character-large-320");
  await page.setViewportSize({width:320,height:560});
  await load("reading",{text:"200",overlay:"1",safe:"34"});
  const overflow = await page.locator("#character-sections").evaluate(list => {
    const button = document.querySelector("#close-character");
    const before = button.getBoundingClientRect().top;
    list.scrollTop = list.scrollHeight;
    const visible = list.lastElementChild.getBoundingClientRect().bottom <= list.getBoundingClientRect().bottom;
    return {scrollTop:list.scrollTop, visible, closeFixed:button.getBoundingClientRect().top === before};
  });
  assert.ok(overflow.scrollTop > 0 && overflow.visible && overflow.closeFixed, JSON.stringify(overflow));
  await capture("character-scroll-320");

  await page.setViewportSize({width:1060,height:955});
  await page.goto(address+"/ui-05.3/index.html");
  await page.frameLocator("#portrait-frame").getByRole("button",{name:/Speak to Wick/}).first().waitFor();
  await page.locator("#theme").selectOption("cool");
  await page.frameLocator("#portrait-frame").locator('html[data-theme="cool"]').waitFor();
  assert.equal(await page.locator(".theme-card").count(),4);
  assert.equal(await page.locator(".key-card").count(),3);
  await page.locator("#layer").selectOption("emission");
  assert.equal(await page.locator("#key-study img[data-key-layer=emission]").count(),3);
  assert.deepEqual(errors,[]);
  await context.close();
  return {engine,version:browser.version(),comparisons,modeled,enlarged,overflow,accessTree};
}

(async () => {
  await fs.mkdir(evidence,{recursive:true});
  const server = http.createServer(serve);
  await new Promise(resolve => server.listen(0,"127.0.0.1",resolve));
  const address = "http://127.0.0.1:" + server.address().port;
  try {
    const results = [];
    for (const [name,type,options] of [["webkit",webkit,{}],["edge",chromium,{channel:"msedge",args:["--disable-gpu"]}]]) {
      const browser = await type.launch(options);
      try {
        results.push(await inspect(name,browser,address));
        console.log(name+" "+browser.version()+": 16 exact scene matches; geometry, routes, overlay, enlargement and Explorer passed.");
      } finally {
        await browser.close();
      }
    }
    await fs.writeFile(path.join(evidence,"browser-metrics.json"),JSON.stringify(results,null,2)+"\n");
  } finally {
    server.close();
  }
})().catch(error => {console.error(error);process.exitCode=1;});
