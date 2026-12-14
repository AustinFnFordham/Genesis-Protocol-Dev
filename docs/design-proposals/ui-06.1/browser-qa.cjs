"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const http = require("node:http");
const path = require("node:path");
const {chromium, webkit, devices} = require(process.env.GENESIS_PLAYWRIGHT_MODULE || "playwright");

const here = __dirname;
const root = path.dirname(here);


const evidence = path.join(here, "fitted", "evidence");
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

function footprint() {
  const box=node=>{
    const {x,y,width,height}=node.getBoundingClientRect();
    return [x,y,width,height].map(value=>Math.round(value*100)/100);
  };
  const command=document.querySelector(".command");
  const board=document.querySelector(".fitted-board");
  const header=document.querySelector(".world-hud").getBoundingClientRect();
  const world=document.querySelector(".world").getBoundingClientRect();
  return {
    canvas:box(document.querySelector("main")),
    viewport:[document.documentElement.clientWidth, document.documentElement.clientHeight],
    headerFits:header.bottom<=world.bottom && header.right<=world.right && header.left>=world.left,
    storyHeight:document.querySelector("#narrative").getBoundingClientRect().height,
    command:box(command), stock:command.querySelectorAll("[data-command-default]:not([hidden]) button").length,
    board:board?box(board):null,
    core:board?box(board.querySelector(".fitted-core")):box(command.querySelector("#core .object-art")),
    targets:[...command.querySelectorAll(".fitted-hit")].map(box),
    native:[...command.querySelectorAll(".fitted-hit [data-socket]")].map(node=>({part:node.closest("button").dataset.position,plane:node.dataset.socket,box:box(node)})),
    stockChassis:!!command.querySelector(":scope > .assembly").getClientRects().length,
    fittedChassis:!!command.querySelector(".fitted-chassis .assembly")?.getClientRects().length,
    storyVisible:!document.querySelector("#narrative").hidden,
    turnVisible:!document.querySelector("#sequencer").hidden,
    safeBottom:innerHeight-(board?.getBoundingClientRect().bottom??innerHeight),
    reader:board?box(command.querySelector(".speak-reader")):null
  };
}

async function inspect(engine,browser,address) {
  const context=await browser.newContext({...devices["iPhone 13"],viewport:{width:390,height:844},deviceScaleFactor:3});
  const page=await context.newPage();
  const errors=[];
  page.on("pageerror",error=>errors.push(error.message));
  async function go(values={}, route="ui-06.1/screen.html") {
    await page.goto(address+"/"+route+"?"+new URLSearchParams(values));
    await page.evaluate(()=>Promise.all([...document.images].map(image=>image.decode())));
  }
  const get=selector=>page.locator(selector);
  const role=(name,exact=true)=>page.getByRole("button",{name,exact});
  const open=()=>role("Speak").click();
  const back=()=>role("Return to command controls").click();
  const capture=async (name,selector,scale="css")=>{
    if (engine!=="webkit") return;
    const options={path:path.join(evidence,name+".png"),scale};
    if(selector) await get(selector).screenshot(options);
    else await page.screenshot(options);
  };

  async function measuredContrast() {
    const samples=await page.evaluate(()=>{
      const selectors=[".fitted-label",".fitted-partner",".fitted-glyph",".reply-reading-label",
        ".speak-preview blockquote",".reading-action",".reading-footer .speak-placement"];
      return [...document.querySelectorAll(selectors.join(","))].flatMap(node=>{
        const range=document.createRange();
        range.selectNodeContents(node);
        const shape=node.matches("svg");
        const rects=shape?[node.getBoundingClientRect()]:[...range.getClientRects()];
        const style=getComputedStyle(node);
        const color=shape?style.stroke:style.color;
        const selector=selectors.find(key=>node.matches(key));
        return rects.filter(rect=>rect.width>0 && rect.height>0).map(rect=>({
          selector,color,glyph:shape,label:node.textContent.trim().slice(0,44),
          x:rect.left,y:rect.top,width:rect.width,height:rect.height
        }));
      });
    });
    const style=await page.addStyleTag({content:".speak-deck .fitted-hit > *, .speak-deck .reply-reading-label, .speak-deck blockquote, .reading-footer .speak-placement { visibility:hidden !important; } .speak-deck .reading-action { color:transparent !important; outline:none !important; }"});
    const blank=await page.screenshot({scale:"css"});
    await style.evaluate(node=>node.remove());
    return page.evaluate(async ({samples,png})=>{
      const image=new Image();
      image.src="data:image/png;base64,"+png;
      await image.decode();
      const canvas=document.createElement("canvas");
      canvas.width=image.width;
      canvas.height=image.height;
      const ctx=canvas.getContext("2d",{willReadFrequently:true});
      ctx.drawImage(image,0,0);
      const luminance=rgb=>rgb.reduce((sum,channel,i)=>{
        const srgb=channel/255;
        return sum+[.2126,.7152,.0722][i]*(srgb<=.04045?srgb/12.92:((srgb+.055)/1.055)**2.4);
      },0);
      return samples.map(({selector,color,glyph,label,x,y,width,height})=>{
        const foreground=luminance(color.match(/[0-9.]+/g).slice(0,3).map(Number));
        const data=ctx.getImageData(Math.ceil(x),Math.ceil(y),Math.max(1,Math.floor(width)-1),Math.max(1,Math.floor(height)-1)).data;
        let minimum=21;
        for(let i=0;i<data.length;i+=4) {
          const background=luminance([data[i],data[i+1],data[i+2]]);
          const ratio=(Math.max(foreground,background)+.05)/(Math.min(foreground,background)+.05);
          minimum=Math.min(minimum,ratio);
        }
        return {selector,label,minimum:Number(minimum.toFixed(2)),required:glyph?3:4.5};
      });
    },{samples,png:blank.toString("base64")});
  }

  const records=[];
  let spec;
  for (const [width,height] of [[320,700],[375,812],[390,844],[430,932],[440,956],[489,1062]]) {
    await page.setViewportSize({width,height});
    await go({view:"reading"},"ui-06/screen.html");
    const reference=await page.evaluate(footprint);
    await go({view:"reading"});
    const rest=await page.evaluate(footprint);
    assert.equal(rest.command[2],width);
    assert.deepEqual(rest.canvas,[0,0,...rest.viewport]);
    if (width<=460) assert.deepEqual(rest.core.slice(2),reference.core.slice(2));
    assert.ok(rest.command[3]<reference.command[3]);
    assert.ok(rest.stockChassis && !rest.fittedChassis && rest.storyVisible && !rest.turnVisible && rest.headerFits);
    assert.equal(rest.stock,5);
    if(width===390) await capture("default");
    await open();
    const mounted=await page.evaluate(footprint);
    spec=await page.evaluate(()=>window.GenesisFittedAssets.parts);
    assert.deepEqual(mounted.canvas,[0,0,...mounted.viewport]);
    assert.ok(Math.abs(mounted.command[1]+mounted.command[3]-height)<.08);
    assert.equal(mounted.board[2],width);
    assert.equal(mounted.stock,0);
    assert.ok(mounted.fittedChassis && !mounted.stockChassis && mounted.storyVisible && !mounted.turnVisible && mounted.headerFits);
    assert.ok(mounted.storyHeight>215);
    assert.equal(mounted.targets.length,7);
    assert.ok(mounted.targets.every(rect=>rect[2]>=44 && rect[3]>=44),JSON.stringify(mounted.targets));
    assert.ok(mounted.safeBottom>=10-.055,mounted.safeBottom);
    assert.ok(Math.abs(mounted.reader[1]+mounted.reader[3]+8-mounted.board[1])<.08);
    assert.ok(Math.abs(mounted.core[0]+mounted.core[2]/2-width/2)<.6);
    const overlap=mounted.targets.some((a,i)=>mounted.targets.slice(i+1).some(b=>
      Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0])>.06 &&
      Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1])>.06));
    assert.equal(overlap,false);
    for (const entry of mounted.native) {
      const part=spec.find(part=>part.slug===entry.part);
      const scale=width/390;
      const [x,y,w,h]=part.protected;
      const [nx,ny,nw,nh]=entry.box;
      assert.ok(nx>=x*scale-1 && nx+nw<=(x+w)*scale+1 &&
        ny>=mounted.board[1]+y*scale-1 && ny+nh<=mounted.board[1]+(y+h)*scale+1,
        JSON.stringify({entry,protected:part.protected,width}));
    }
    records.push({width,height,rest,mounted});
    await page.evaluate(()=>document.activeElement.blur());
    if (width===390) {
      await capture("speak");
      await capture("assembly",".fitted-board");
      await capture("assembly-3x",".fitted-board","device");
    }
    if (width===320) await capture("speak-320");
    if (width===440) await capture("speak-440");
    await back();
    assert.equal(await page.evaluate(()=>document.activeElement.textContent),"Speak");
    assert.deepEqual(await page.evaluate(footprint),rest);
  }

  await page.setViewportSize({width:390,height:844});
  await go({view:"build",safe:"34"});
  await role(/Activate sequence 2/,false).click();
  const plan=get("#plan-scroll");
  await plan.evaluate(node=>{node.scrollTop=100;});
  const beforeScroll=await plan.evaluate(node=>node.scrollTop);
  await open();
  assert.ok((await page.evaluate(footprint)).safeBottom>=34-.055);
  const published=await page.evaluate(()=>window.WorkspaceFixture.dialogue);
  const publishedId=Object.fromEntries(published.map(row=>[row.approach,row.id]));
  const placements=await get(".fitted-hit[data-reply-id]").evaluateAll(nodes=>Object.fromEntries(nodes.map(node=>[node.dataset.position,node.dataset.replyId])));
  assert.deepEqual(placements,{"left-1":publishedId.investigative,"right-1":publishedId.assertive,
    "left-2":publishedId.defiant,"right-2":publishedId.empathetic,"left-3":publishedId.calming});
  for(const reply of published) {
    await get('.fitted-hit[data-reply-id="'+reply.id+'"]').focus();
    assert.equal(await get("#focused-reply blockquote").textContent(),reply.text);
  }
  await role("Read all 5 replies").click();
  assert.deepEqual(await get(".reply-list-text").allTextContents(),published.map(row=>row.text));
  await capture("all-replies");
  await role("Show fitted controls").click();
  assert.equal(await get("#focused-reply blockquote").textContent(),published[4].text);
  await page.keyboard.press("Escape");
  assert.equal(await page.evaluate(()=>document.activeElement.textContent),"Speak");
  assert.equal(await plan.evaluate(node=>node.scrollTop),beforeScroll);
  await open();

  await get('.fitted-hit[data-reply-id="'+publishedId.assertive+'"]').click();
  assert.match(await get("#draft-count").textContent(),/15/);
  await role("Add reply").click();
  assert.match(await get("#draft-count").textContent(),/16/);
  assert.equal(await get("#step-local-1 .original-words").textContent(),published[1].text);
  assert.equal(await get("#step-local-1").evaluate(node=>node.closest(".sequence-group").querySelector(".sequence-title strong").textContent),"Return to the barn");

  const editor=get("#configure");
  await open();
  await role("Configure selected reply").click();
  assert.equal(await editor.locator(".config-quote blockquote").textContent(),published[1].text);
  assert.equal(await editor.locator("#config-words").getAttribute("readonly"),"");
  assert.equal(await get("#speak-instrument").evaluate(node=>node.inert),true);
  await capture("configure");
  await page.keyboard.press("Escape");
  await editor.waitFor({state:"hidden"});
  await role("Write your own line").click();
  const words="  Wick, hold the light low.\nWait for me. ";
  await editor.getByLabel("Original line").fill(words);
  await get(".speech-placement > summary").click();
  await editor.getByLabel("Destination sequence").selectOption("g1");
  await editor.getByLabel("Position").selectOption("s7");
  await editor.locator(".config-condition summary").click();
  await editor.getByLabel("Observable fact").fill("Wick raises the lantern");
  await capture("own-words");
  await page.keyboard.press("Escape");
  await editor.waitFor({state:"hidden"});
  await back();
  await role("Narrative").click();
  await get("#turn-anchor").click();
  await open();
  await role("Write your own line").click();
  assert.equal(await editor.getByLabel("Original line").inputValue(),words);
  assert.equal(await editor.getByLabel("Position").inputValue(),"s7");
  assert.equal(await editor.getByLabel("Observable fact").inputValue(),"Wick raises the lantern");
  await editor.getByRole("button",{name:"Add reply",exact:true}).click();
  assert.equal(await get("#step-local-2 .original-words").textContent(),words);

  await go();
  for (const {name,first,second,verb,count,file} of [
    {name:"Act",first:"Holster the blaster pistol",second:"Signal Wick to stay close",
      verb:"Add to turn",count:5,file:"act"},
    {name:"Skill",first:"Inspect the welding equipment on the cart",second:"Study the sealed door of Silo Three",
      verb:"Add to turn",count:4,file:"skill"},
    {name:"Move",first:"Stay at the shed door",second:"To the door of Silo Three",
      verb:"Add move",count:5,file:"move"}
  ]) {
    await go();
    await role(name).click();
    const view=await page.evaluate(footprint);
    assert.equal(view.stock,0);
    assert.ok(view.fittedChassis && !view.stockChassis && view.storyVisible && !view.turnVisible);
    assert.equal(view.targets.length,count);
    assert.ok(view.targets.every(rect=>rect[2]>=44 && rect[3]>=44));
    assert.equal(await get(".fitted-board").getAttribute("data-positions"),"4");
    assert.equal(await get(".contextual-preview strong").textContent(),first);
    await role(second).click();
    assert.equal(await get(".contextual-preview strong").textContent(),second);
    await page.evaluate(()=>document.activeElement.blur());
    await capture(file);
    await role(verb).click();
    assert.equal(await get("#step-local-1 summary h4").textContent(),second);
    assert.ok(!(await page.evaluate(footprint)).storyVisible);
    assert.ok((await page.evaluate(footprint)).turnVisible);
    assert.ok((await page.evaluate(footprint)).headerFits);
    if (name==="Move") await capture("sequencer");
    await role("Narrative").click();
    assert.ok((await page.evaluate(footprint)).storyVisible);
    assert.ok(!(await page.evaluate(footprint)).turnVisible);
  }
  await role("Skill").click();
  await role("Configure").click();
  assert.ok(await editor.isVisible());
  await page.keyboard.press("Escape");
  await editor.waitFor({state:"hidden"});
  assert.ok(await get(".contextual-deck").isVisible());
  await page.waitForFunction(()=>document.activeElement.matches(".contextual-deck .fitted-core"));
  await page.keyboard.press("Escape");
  await page.waitForFunction(()=>document.activeElement.textContent==="Skill");

  await role("Act").click();
  await role("Write an intention").click();
  await role("Write").click();
  assert.ok(await editor.isVisible());
  await page.keyboard.press("Escape");
  await editor.waitFor({state:"hidden"});
  await back();

  await page.setViewportSize({width:430,height:932});
  await go();
  await page.evaluate(()=>{
    const host=document.createElement("div");
    host.id="test-dense-board";
    host.style.cssText="position:absolute;inset:0 0 auto;z-index:9;background:#152024";
    document.querySelector("main").append(host);
    window.GenesisDialogueStudy.renderCommand({
      container:host,id:"act",title:"Nearby activities",
      rows:window.WorkspaceFixture.options.slice(0,8),choose(){},back(){}
    });
  });
  const dense=get("#test-dense-board");
  await dense.locator('.fitted-board[data-positions="8"]').waitFor();
  const denseTargets=dense.locator(".fitted-hit");
  assert.equal(await denseTargets.count(),9);
  const heights=await denseTargets.evaluateAll(nodes=>nodes.map(node=>node.getBoundingClientRect().height));
  assert.ok(heights.every(height=>height>=44),JSON.stringify(heights));
  await page.setViewportSize({width:320,height:700});
  await dense.locator('.fitted-board[data-positions="6"]').waitFor();
  assert.equal(await denseTargets.count(),7);
  await dense.getByRole("button",{name:"Page 2"}).click();
  assert.equal(await denseTargets.count(),3);
  await dense.getByRole("button",{name:"All options ↗"}).click();
  assert.equal(await dense.locator(".reply-list-row").count(),8);

  await page.setViewportSize({width:320,height:700});
  await go({tray:"speak",text:"200"});
  assert.ok(await get(".speak-reply-list").isVisible());
  assert.deepEqual(await get(".reply-list-text").allTextContents(),published.map(row=>row.text));
  await get(".reply-list-row").last().scrollIntoViewIfNeeded();
  await capture("enlarged-320");

  await page.setViewportSize({width:390,height:844});
  const grade=[];
  const contrast={};
  for(const theme of ["default","cool","warm","mono"]) {
    await go({tray:"speak",theme});
    grade.push(await get(".environment").evaluate(node=>getComputedStyle(node).filter));
    contrast[theme]=await measuredContrast();
    for (const sample of contrast[theme]) {
      assert.ok(sample.minimum>=sample.required,JSON.stringify({theme,...sample}));
    }
    await capture("theme-"+theme,".fitted-board");
  }
  assert.equal(new Set(grade).size,1);
  for(const layer of ["housing","bevel","material","well","trim","illumination","focus","selection","native"]) {
    await go({tray:"speak",layer});
    if(layer!=="native") {
      const shown=await get('.fitted-art > [data-plane="'+layer+'"]').first().evaluate(node=>getComputedStyle(node).visibility);
      assert.equal(shown,"visible");
    }
    if(["material","bevel","illumination","native"].includes(layer)) await capture("layer-"+layer,".fitted-board");
  }

  await page.setViewportSize({width:1100,height:920});
  await go({},"ui-06.1/index.html");
  const portrait=page.frameLocator("#portrait-frame");
  await portrait.getByRole("button",{name:"Speak",exact:true}).waitFor();
  await get("#surface").selectOption("act");
  await portrait.locator('.contextual-deck[data-command="act"]').waitFor();
  await get("#surface").selectOption("sequencer");
  await portrait.locator("#sequencer").waitFor();
  assert.equal(await get(".endpoint-pair img").count(),2);
  await capture("comparison",".endpoint-pair");
  await get("#geometry-count").selectOption("8");
  await get("#geometry-kind").selectOption("registration");
  assert.match(await get("#geometry-image").getAttribute("src"),/8-registration/);
  await get("#wireframe").selectOption("6");
  assert.match(await get("#wireframe-image").getAttribute("src"),/core\/wireframe/);
  assert.deepEqual(errors,[]);
  await context.close();
  return {engine,version:browser.version(),records,placements,contrast,verifiedFlows:["fitted reply","published configuration","custom speech","fitted Act, Skill and Move", "dedicated Sequencer"]};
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
        console.log(engine+" "+browser.version()+" · fitted geometry, native ink and Speak workflows passed");
      } finally {
        await browser.close();
      }
    }
    await fs.writeFile(path.join(evidence,"browser-metrics.json"),JSON.stringify(results,null,2)+"\n");
  } finally {
    server.close();
  }
})().catch(error=>{console.error(error);process.exitCode=1;});
