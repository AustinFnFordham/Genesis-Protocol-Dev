"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const http = require("node:http");
const path = require("node:path");
const {chromium, webkit, devices} = require(process.env.GENESIS_PLAYWRIGHT_MODULE || "playwright");

const here = __dirname;
const root = path.dirname(here);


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

async function inspect(engine,browser,address) {
  const context=await browser.newContext({...devices["iPhone 13"],viewport:{width:390,height:844},deviceScaleFactor:3});
  const page=await context.newPage();
  const faults=[];
  page.on("pageerror",error=>faults.push(error.message));
  async function go(values={}, route="ui-06.1/screen.html") {
    await page.goto(address+"/"+route+"?"+new URLSearchParams(values));
    await page.evaluate(()=>Promise.all([...document.images].map(image=>image.decode())));
  }
  async function capture(name) {
    if (engine==="webkit") await page.screenshot({path:path.join(evidence,name+".png"),scale:"css"});
  }
  const get=selector=>page.locator(selector);
  const role=(name,exact=true)=>page.getByRole("button",{name,exact});
  const current=()=>get(".speak-preview blockquote").first().textContent();
  const open=()=>role("Speak").click();
  const close=()=>role("Close").click();
  const qa=[];
  const ui=()=>{
    const box=node=>{
      const {x,y,width,height}=node.getBoundingClientRect();
      return [x,y,width,height].map(value=>Math.round(value*100)/100);
    };
    const layout = document.querySelector(".narrative-anchor");
    return {
      command:box(document.querySelector(".command")), core:box(document.querySelector("#core .object-art")),
      keys:[...document.querySelectorAll(".command button")].map(box), workspace:box(layout),
      hud:box(document.querySelector(".world-hud")), dial:document.querySelector(".speech-dial")?box(document.querySelector(".speech-dial")):null,
      stations:[...document.querySelectorAll(".dial-hit")].map(box),
      footer:document.querySelector(".speak-footer")?box(document.querySelector(".speak-footer")):null
    };
  };

  for (const [width,height] of [[320,700],[375,812],[390,844],[430,932]]) {
    await page.setViewportSize({width,height});
    await go({view:"reading"},"ui-06/screen.html");
    const before=await page.evaluate(ui);
    for (const dial of ["ring","arc"]) {
      await go({tray:"speak",dial,view:"reading"});
      const after=await page.evaluate(ui);
      for (const key of ["command","core","keys"]) assert.deepEqual(after[key],before[key],engine+" "+key);
      assert.ok(after.hud[1]+after.hud[3] <= after.workspace[1]+.2, "selector below identity");
      assert.ok(after.footer[1]+after.footer[3] <= after.command[1]);
      assert.ok(after.stations.every(rect=>rect[2]>=44 && rect[3]>=44));
      const overlap=after.stations.some((a,i)=>after.stations.slice(i+1).some(b=>
        Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0])>.1 &&
        Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1])>.1));
      assert.equal(overlap,false);
      assert.equal(await get("[data-speak-study] [data-plane=emission]").count(),dial==="ring"?5:4);
      assert.equal(await get("[data-speak-study] [data-plane=emission]").first().evaluate(node=>getComputedStyle(node).strokeOpacity),"1");
      const approaches=await get(".dial-hit span").allTextContents();
      assert.equal(approaches.length,dial==="ring"?5:4);
      qa.push({width,height,dial,...after});
      if (width===390) await capture(dial);
    }
  }

  await page.setViewportSize({width:390,height:844});
  await go({tray:"speak",dial:"ring"});
  const published=await page.evaluate(()=>window.WorkspaceFixture.dialogue);
  for (const item of published) {
    const station=get('.dial-hit[data-reply-id="'+item.id+'"]');
    await station.focus();
    assert.equal(await current(),item.text);
    assert.equal(await station.getAttribute("aria-pressed"),"true");
  }
  await role("Read all 5 replies").click();
  assert.deepEqual(await get(".reply-list-text").allTextContents(),published.map(item=>item.text));
  assert.equal(await get('[data-reply-id=d5]').getAttribute("aria-pressed"),"true");
  await capture("list");
  await role("Show dialogue dial").click();
  assert.equal(await current(),published[4].text);
  await page.keyboard.press("Escape");
  await get("#context-tray").waitFor({state:"hidden"});
  assert.equal(await page.evaluate(()=>document.activeElement.textContent),"Speak");

  await go({tray:"speak",dial:"arc"});
  await role(/More replies · 1 more/).click();
  assert.equal(await current(),published[4].text);
  assert.equal(await get(".dial-hit").count(),1);
  await capture("arc-overflow");
  await role("Earlier replies").click();
  assert.equal(await current(),published[0].text);
  await role("Read all 5 replies").click();
  await get(".reply-list-row[data-reply-id=d5]").click();
  await role("Show dialogue dial").click();
  assert.equal(await get(".dial-hit[data-reply-id=d5]").getAttribute("aria-pressed"),"true");
  assert.equal(await current(),published[4].text);

  const modal=get("#configure");
  await go({view:"build",dial:"ring"});
  await role(/Activate sequence 2/,false).click();
  await open();
  await get(".dial-hit[data-reply-id=d2]").click();
  const before=await get("#draft-count").textContent();
  assert.match(before,/15/);
  await role("Add reply").click();
  assert.match(await get("#draft-count").textContent(),/16/);
  assert.equal(await get("#step-local-1 .original-words").textContent(),published[1].text);
  assert.equal(await get("#step-local-1").evaluate(step=>step.closest(".sequence-group").querySelector(".sequence-title strong").textContent),"Return to the barn");

  await open();
  await role("Write your own line").click();
  const authored="  Wick, keep the lantern low.\nWait until I say your name.  ";
  await modal.getByLabel("Original line").fill(authored);
  await get(".speech-placement > summary").click();
  await modal.getByLabel("Destination sequence").selectOption("g1");
  await modal.getByLabel("Position").selectOption("s7");
  await get(".config-condition summary").click();
  await modal.getByLabel("Observable fact").fill("Wick raises his lantern");
  await capture("custom-configuration");
  await page.keyboard.press("Escape");
  await modal.waitFor({state:"hidden"});
  await role("Narrative").click();
  await get("#story-scroll").evaluate(node=>{node.scrollTop=145;});
  await role("Split view · expanded narrative and compact turn").click();
  await page.waitForFunction(()=>document.querySelector("#story-scroll").scrollTop===145 && document.querySelector("#plan-scroll").clientHeight>0);
  await get("#turn-anchor").click();
  await open();
  await role("Configure selected reply").click();
  assert.equal(await modal.locator(".config-quote blockquote").textContent(),published[1].text);
  assert.equal(await modal.locator("#config-words").getAttribute("readonly"),"");
  await capture("suggested-configuration");
  await page.keyboard.press("Escape");
  await modal.waitFor({state:"hidden"});
  await open();
  await role("Write your own line").click();
  assert.equal(await modal.getByLabel("Original line").inputValue(),authored);
  assert.equal(await modal.getByLabel("Position").inputValue(),"s7");
  assert.equal(await modal.getByLabel("Observable fact").inputValue(),"Wick raises his lantern");
  await role("Add reply").click();
  assert.match(await get("#draft-count").textContent(),/17/);
  assert.equal(await get("#step-local-2 .original-words").textContent(),authored);
  const order=await get("#step-s7").evaluate(node=>node.closest("li").nextElementSibling?.querySelector("details")?.id);
  assert.equal(order,"step-local-2");

  await go({view:"build"});
  await get("#step-s4 summary").click();
  await get("#plan-scroll").evaluate(node=>{node.scrollTop=166;});
  await role("Split view · expanded narrative and compact turn").click();
  await page.waitForFunction(()=>document.querySelector("#plan-scroll").scrollTop===166);
  await capture("split");
  await get("#turn-anchor").click();
  await page.waitForFunction(()=>document.querySelector("#plan-scroll").scrollTop===166);
  assert.equal(await get("#step-s4").getAttribute("open"),"");
  await role("Review the ordered plan").click();
  assert.equal(await role("Edit order").isVisible(),true);
  await role("Edit order").click();
  assert.equal(await role("Edit order").isVisible(),false);
  assert.equal(await role("Read scene").count(),0);
  assert.equal(await role("Build").count(),0);
  for (const name of ["Act","Skill","Move"]) {
    await role(name).click();
    assert.equal(await get("#context-tray").getAttribute("data-speak-study"),null);
    assert.ok(await get(".tray-option").count()>0);
    await close();
  }

  await page.setViewportSize({width:320,height:700});
  await go({tray:"speak",text:"200"});
  assert.equal(await get(".dial-hit").count(),0);
  assert.deepEqual(await get(".reply-list-text").allTextContents(),published.map(item=>item.text));
  const last=get(".reply-list-row").last();
  await last.scrollIntoViewIfNeeded();
  assert.ok(await last.isVisible());
  assert.ok(await role("Add reply").isVisible());
  const [selector,dock] = await Promise.all([get(".narrative-anchor").boundingBox(),get("#context-tray").boundingBox()]);
  assert.ok(dock.y > selector.y + selector.height);
  await capture("list-large-320");

  await page.setViewportSize({width:390,height:844});
  const environment=[];
  for (const theme of ["default","cool","warm","mono"]) {
    await go({tray:"speak",theme,dial:"ring"});
    assert.equal(await get("html").getAttribute("data-theme"),theme);
    assert.equal(await current(),published[0].text);
    environment.push(await get(".environment").evaluate(node=>getComputedStyle(node).filter));
    if (theme==="cool") await capture("ring-cool");
  }
  assert.equal(new Set(environment).size,1);
  await go({tray:"speak",layer:"emission"});
  assert.equal(await get("[data-plane=well]").first().evaluate(node=>getComputedStyle(node).visibility),"hidden");
  assert.equal(await get(".dial-hit").count(),5);
  await capture("emitter-masks");

  await page.setViewportSize({width:1060,height:900});
  await go({},"ui-06.1/index.html");
  await page.frameLocator("#portrait-frame").locator(".dial-hit").first().waitFor();
  await get("#dial").selectOption("arc");
  await page.frameLocator("#portrait-frame").locator("[data-candidate=arc]").waitFor();
  assert.deepEqual(faults,[]);
  await context.close();
  return {engine,version:browser.version(),qa,fullReplies:published.length,retainedScroll:{scene:145,sequence:166}};
}

(async () => {
  await fs.mkdir(evidence,{recursive:true});
  const server=http.createServer(serve);
  await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
  const address="http://127.0.0.1:"+server.address().port;
  try {
    const results=[];
    for (const [engine,type,options] of [["webkit",webkit,{}],["edge",chromium,{channel:"msedge",args:["--disable-gpu"]}]]) {
      const browser=await type.launch(options);
      try {
        results.push(await inspect(engine,browser,address));
        console.log(engine+" "+browser.version()+" · 8 portrait geometries and Speak workflows passed");
      } finally {
        await browser.close();
      }
    }
    await fs.writeFile(path.join(evidence,"browser-metrics.json"),JSON.stringify(results,null,2)+"\n");
  } finally {
    server.close();
  }
})().catch(error=>{console.error(error);process.exitCode=1;});
