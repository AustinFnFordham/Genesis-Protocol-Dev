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

function geometry() {
  const rect = node => node.getBoundingClientRect();
  const bar = rect(document.querySelector(".command"));
  const shell = rect(document.querySelector(".assembly"));
  const core = rect(document.querySelector("#core .object-art"));
  const targets = [...document.querySelectorAll(".command button")].map(rect);
  const collides = targets.some((a,i) => targets.slice(i+1).some(b =>
    Math.min(a.right,b.right)-Math.max(a.left,b.left)>.1 && Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>.1));
  const round = n => Math.round(n*100)/100;
  return {
    viewport:[innerWidth,innerHeight], command:round(bar.height), shellBottom:round(shell.bottom),
    core:[round(core.width),round(core.height)], safeBottom:round(innerHeight-Math.max(...targets.map(r=>r.bottom))),
    floor:round(Math.min(...targets.flatMap(r=>[r.width,r.height]))), collides,
    story:document.querySelector("#story-scroll")?.clientHeight,
    sequencer:document.querySelector("#plan-scroll")?.clientHeight
  };
}

async function inspect(engine,browser,address) {
  const context=await browser.newContext({...devices["iPhone 13"],viewport:{width:390,height:844},deviceScaleFactor:3});
  const page=await context.newPage();
  const failures=[];
  page.on("pageerror",error=>failures.push(error.message));
  const query=(parts)=>new URLSearchParams(parts);
  async function load(parts={},route="ui-06/screen.html") {
    await page.goto(address+"/"+route+"?"+query(parts));
    await page.evaluate(()=>Promise.all([...document.images].map(image=>image.decode())));
  }
  const capture=async name=>{
    if (engine==="webkit") await page.screenshot({path:path.join(evidence,name+".png"),scale:"css"});
  };
  const measures=[];
  for (const [width,height] of [[320,700],[375,812],[390,844],[430,932]]) {
    await page.setViewportSize({width,height});
    for (const view of ["reading","build","expanded"]) {
      await load({view:view==="reading"?"reading":"sequencer"},"ui-05.3/screen.html");
      const before=await page.evaluate(geometry);
      await load({view});
      const result=await page.evaluate(geometry);
      assert.deepEqual(result.viewport,[width,height]);
      assert.deepEqual(result.core,before.core,engine+" Core geometry");
      assert.ok(Math.abs(result.shellBottom-height)<.06);
      assert.ok(result.floor>=44 && !result.collides && result.safeBottom>=23,JSON.stringify(result));
      const recovered=Math.round((before.command-result.command)*100)/100;
      assert.ok(recovered>0 && recovered/before.command>.045 && recovered/before.command<.055);
      measures.push({view,before:before.command,recovered,...result});
      if (width===390) await capture(view);
    }
  }

  await page.setViewportSize({width:390,height:844});
  await load({view:"reading",safe:"34"});
  const modeled=await page.evaluate(geometry);
  assert.ok(modeled.safeBottom>=34);
  const story=page.locator("#story-scroll"), rail=page.locator("#plan-scroll");
  await story.evaluate(node=>{node.scrollTop=155;});
  await page.locator("#turn-anchor").click();
  await page.locator("#step-s4 summary").click();
  await rail.evaluate(node=>{node.scrollTop=170;});
  await page.locator("#expand-read").click();
  await page.waitForFunction(()=>document.querySelector("#story-scroll").scrollTop===155 &&
    document.querySelector("#plan-scroll").scrollTop===170 &&
    document.querySelector("#story-scroll").clientHeight>0 && document.querySelector("#plan-scroll").clientHeight>0);
  await page.locator("#expand-read").click();
  await page.waitForFunction(()=>document.querySelector("#plan-scroll").scrollTop===170);
  assert.equal(await page.locator("#step-s4").getAttribute("open"),"");
  assert.equal(await page.locator("#port-g0").getAttribute("aria-pressed"),"true");
  await page.locator("#read-anchor").click();
  await page.waitForFunction(()=>document.querySelector("#story-scroll").scrollTop===155);
  await page.locator("#turn-anchor").click();
  await page.waitForFunction(()=>document.querySelector("#plan-scroll").scrollTop===170);
  assert.match(await page.locator("#draft-count").innerText(),/15/);

  const key=name=>page.getByRole("button",{name,exact:true});
  const tray=page.locator("#context-tray");
  for (const [name,range] of [["Speak",5],["Act",3],["Skill",3],["Move",4]]) {
    await key(name).click();
    assert.equal(await tray.locator(".tray-option").count(),range);
    await capture("tray-"+name.toLowerCase());
    await page.keyboard.press("Escape");
    await tray.waitFor({state:"hidden"});
  }
  await page.locator("#step-s3 summary").click();
  await page.locator("#step-s3").getByRole("button",{name:"Insert after"}).click();
  await key("Skill").click();
  await tray.getByRole("button",{name:/Inspect the welding/}).click();
  const editor=page.locator("#configure");
  await editor.getByLabel("Target").selectOption("welding_cart");
  const flair="  I follow the hose with my eyes. ";
  await editor.getByLabel("Your wording or flair").fill(flair);
  assert.equal(await editor.getByLabel("Position").inputValue(),"s3");
  await capture("inspect");
  await page.keyboard.press("Escape");
  await editor.waitFor({state:"hidden"});
  await page.locator("#read-anchor").click();
  await page.locator("#turn-anchor").click();
  await key("Resume activity").click();
  assert.equal(await editor.getByLabel("Your wording or flair").inputValue(),flair);
  assert.equal(await editor.getByLabel("Position").inputValue(),"s3");
  await key("Add activity").click();
  await editor.waitFor({state:"hidden"});
  const sequence=()=>page.locator("#plan-content .sequence-group").first().locator("li details").evaluateAll(
    rows=>rows.map(row=>row.id.replace("step-","")));
  let ids=await sequence();
  assert.deepEqual(ids.slice(2,5),["s3","local-1","s4"]);
  const installed=page.locator("#step-local-1");
  assert.equal(await installed.locator(".original-words").textContent(),flair);
  await installed.getByRole("button",{name:"Later",exact:true}).click();
  ids=await sequence();
  assert.deepEqual(ids.slice(2,5),["s3","s4","local-1"]);
  await installed.getByRole("button",{name:"Remove",exact:true}).click();
  assert.equal(await installed.count(),0);

  await key("New sequence").click();
  assert.equal(await page.locator("#sequence-ports [aria-pressed=true]").count(),1);
  assert.match(await page.locator("#sequence-ports [aria-pressed=true]").getAttribute("aria-label"),/sequence 5/);
  await key("Speak").click();
  await tray.locator(".tray-option").first().click();
  assert.equal(await editor.evaluate(node=>node.open),false);
  assert.match(await page.locator("#draft-count").innerText(),/16/);
  await key("Speak").click();
  await key("Write your own line").click();
  await editor.getByLabel("Target").selectOption("wick");
  await editor.getByLabel("Original line").fill("Wick, keep the light low.\nWait for my signal.");
  await capture("custom-speak");
  await key("Add activity").click();
  assert.match(await page.locator("#draft-count").innerText(),/17/);
  await key("Review the ordered plan").click();
  assert.equal(await page.getByRole("button",{name:"Submit Plan · visual specimen",exact:true}).isDisabled(),true);
  await capture("review");

  await load({view:"build",case:"revision"});
  assert.equal(await page.locator("#plan-content details.action-object").count(),15);
  assert.equal(await page.locator("[data-appearance=needs-revision]").count(),1);
  await capture("revision");
  await key("Inspect affected step").click();
  await page.locator("#step-s4").getByRole("button",{name:"Later",exact:true}).click();
  assert.equal(await page.locator("#plan-content details.action-object").count(),15);
  assert.match(await page.locator("#plan-feedback").innerText(),/Prior preflight/);

  await load({view:"build",case:"conditional"});
  await page.locator("#step-branch-example summary").click();
  assert.match(await page.locator(".conditional-rail").innerText(),/Otherwise · stop and ask me/);
  await capture("conditional");
  await load({view:"build",case:"continuation"});
  assert.equal(await page.locator("#plan-content details.action-object").count(),0);
  await key("Continue in draft").click();
  assert.equal(await page.locator("#plan-content details.action-object").count(),2);
  await load({view:"build",case:"processing"});
  assert.match(await page.locator("#plan-feedback").innerText(),/Scene moved on/);

  await load({ring:"mechanical",view:"build",overlay:"character"});
  const avatar=page.locator("#avatar");
  const dialog=page.locator("#character-access");
  assert.equal(await dialog.locator("li").count(),6);
  await page.keyboard.press("Escape");
  await dialog.waitFor({state:"hidden"});
  await page.waitForFunction(()=>document.activeElement.id==="avatar");
  assert.equal(await avatar.getAttribute("aria-expanded"),"false");
  for (const ring of ["existing","none","mechanical"]) {
    await load({view:"build",ring});
    if (engine==="webkit") await page.locator(".command").screenshot({path:path.join(evidence,"ring-"+ring+".png"),scale:"css"});
  }

  await page.setViewportSize({width:320,height:700});
  await load({view:"build",text:"200",safe:"34"});
  const large=await page.evaluate(geometry);
  assert.ok(large.safeBottom>=34 && large.floor>=44 && !large.collides, JSON.stringify(large));
  await capture("build-large-320");
  await load({view:"build",text:"200",overlay:"inspect"});
  const smallEditor = await page.locator("#configure").evaluate(dialog => {
    const save=dialog.querySelector("#save-activity").getBoundingClientRect();
    const panel=dialog.getBoundingClientRect();
    return {footerInside:save.bottom <= panel.bottom && save.height>=44,
      scrollable:dialog.querySelector(".configuration-fields").scrollHeight >
        dialog.querySelector(".configuration-fields").clientHeight};
  });
  assert.ok(smallEditor.footerInside && smallEditor.scrollable,JSON.stringify(smallEditor));
  await capture("inspect-large-320");

  await page.setViewportSize({width:1080,height:920});
  await load({},"ui-06/index.html");
  await page.frameLocator("#portrait-frame").getByRole("button",{name:"Skill",exact:true}).waitFor();
  assert.equal(await page.locator(".roll-card").count(),5);
  if (engine==="webkit") await page.locator("#die-study").screenshot({path:path.join(evidence,"core-d20.png"),scale:"css"});
  await page.locator("#dice-set").selectOption("pair");
  assert.match(await page.locator(".roll-card").nth(3).innerText(),/4 \+ 7 = 11/);
  assert.equal(await page.locator(".roll-card").nth(2).locator(".die-face").count(),2);
  if (engine==="webkit") await page.locator("#die-study").screenshot({path:path.join(evidence,"core-dice.png"),scale:"css"});
  assert.deepEqual(failures,[]);
  await context.close();
  return {engine,version:browser.version(),measures,modeled,large,retainedScroll:{story:155,sequencer:170},
    flows:["direct choice","insert, resume, edit, reorder, remove","new sequence","custom dialogue","review",
      "revision","branch","continuation","stale context","avatar focus","dice shelf"]};
}

(async () => {
  await fs.mkdir(evidence,{recursive:true});
  const server=http.createServer(serve);
  await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
  const address="http://127.0.0.1:"+server.address().port;
  try {
    const results=[];
    for (const [name,type,options] of [["webkit",webkit,{}],["edge",chromium,{channel:"msedge",args:["--disable-gpu"]}]]) {
      const browser=await type.launch(options);
      try {
        results.push(await inspect(name,browser,address));
        console.log(name+" "+browser.version()+" · 12 geometry specimens and draft workflow passed");
      } finally {
        await browser.close();
      }
    }
    await fs.writeFile(path.join(evidence,"browser-metrics.json"),JSON.stringify(results,null,2)+"\n");
  } finally {
    server.close();
  }
})().catch(error=>{console.error(error);process.exitCode=1;});
