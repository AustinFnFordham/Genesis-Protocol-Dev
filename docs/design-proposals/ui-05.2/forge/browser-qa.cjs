const assert = require('node:assert/strict');
const { spawn } = require('node:child_process');
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { setTimeout: wait } = require('node:timers/promises');

(async () => {
  const temp = require('node:os').tmpdir();
  const profile = await fs.mkdtemp(path.join(temp, 'cdp-'));
  const edge = spawn('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', [
    '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
    '--disable-extensions', '--remote-debugging-port=0', '--user-data-dir=' + profile, 'about:blank'
  ], { stdio: 'ignore', windowsHide: true });
  let ws;
  try {
    let port;
    for (let retry = 0; retry < 80 && !port; retry++) {
      try {
        port = (await fs.readFile(path.join(profile, 'DevToolsActivePort'), 'utf-8')).split('\n')[0];
      } catch {
        await wait(100);
      }
    }
    assert.ok(port, 'Edge launched with a debug port');
    const tabs = await (await fetch('http://127.0.0.1:' + port + '/json/list')).json();
    ws = new WebSocket(tabs.find(tab => tab.type === 'page').webSocketDebuggerUrl);
    await new Promise((resolve, reject) => {
      ws.addEventListener('open', resolve, { once: true });
      ws.addEventListener('error', reject, { once: true });
    });
    let counter = 0;
    const send = (method, params = {}) => new Promise((resolve, reject) => {
      const id = ++counter;
      const onMessage = event => {
        const response = JSON.parse(event.data);
        if (response.id !== id) return;
        ws.removeEventListener('message', onMessage);
        if (response.error) reject(response.error);
        else resolve(response.result);
      };
      ws.addEventListener('message', onMessage);
      ws.send(JSON.stringify({ id, method, params }));
    });
    const evaluate = async expression => {
      const data = await send('Runtime.evaluate', { expression, returnByValue: true });
      if (data.exceptionDetails) throw new Error(data.exceptionDetails.exception.description);
      return data.result.value;
    };
    await send('Page.enable');
    const demo=pathToFileURL(path.resolve('screen.html')).href;
    const before=pathToFileURL(path.resolve('../ui-05.1/screen.html')).href;
    const evidence=path.resolve('evidence');
    const views=['reading','dialogue','writing','proposals','sequencer','review','revision'];
    const themes=['default','cool','warm','mono'];
    const checks=[];
    const failures=[];
    const ratio=(value, label) => { if (!value) failures.push(label); };
    async function ready(base, params, waitForImages=true) {
      const url=base+'?'+new URLSearchParams(params);
      await send('Page.navigate',{url});
      for(let i=0;i<100;i++){
        if(await evaluate('location.href')===url && await evaluate('document.readyState')==='complete') break;
        await wait(30);
      }
      assert.equal(await evaluate('location.href'),url);
      if (!waitForImages) return;
      const decoded=await send('Runtime.evaluate',{
        expression:'Promise.all([...document.images].map(i=>i.decode().catch(()=>i.src))).then(r=>r.filter(Boolean))',
        awaitPromise:true, returnByValue:true
      });
      assert.deepEqual(decoded.result.value,[]);
    }
    async function capture(name, directory=evidence) {
      const shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});
      await fs.writeFile(path.join(directory,name+'.png'),Buffer.from(shot.data,'base64'));
    }
    const dimensions=(width,height,dpr=1)=>send('Emulation.setDeviceMetricsOverride',{
      width,height,deviceScaleFactor:dpr,mobile:true
    });
    const fixtures=view=>({view,case:view==='sequencer'?'complex':view==='revision'?'revision':'interpreted'});
    const geometry = ("(" + (() => {
  const rect=e=>e.getBoundingClientRect();
  const get=selector=>document.querySelector(selector);
  const flatten=e=>{ const r=rect(e); return [r.x,r.y,r.width,r.height].map(v=>Math.round(v*100)/100); };
  const keyNodes=[...document.querySelectorAll(".instrument-key")];
  const core=get(".core-hit");
  const all=[...keyNodes,core];
  const overlaps = all.flatMap((item,i)=>all.slice(i+1).map(other=>[rect(item),rect(other)]))
    .filter(([a,b])=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>.25 && Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>.25).length;
  const keyErrors=[];
  for (const node of keyNodes) {
    const key=rect(node), words=rect(node.querySelector(".key-label")), ink=rect(node.querySelector(".key-native"));
    const scale=Math.min(key.width/108,key.height/60), ox=key.left+(key.width-108*scale)/2, oy=key.top+(key.height-60*scale)/2;
    const label=node.textContent;
    if(key.width<44||key.height<44) keyErrors.push(label+' target <44');
    const large=document.querySelector(".adaptive-pad").dataset.text==="large";
    if(large ? (words.left<ink.left-1 || words.right>ink.right+1 || words.top<ink.top || words.bottom>ink.bottom) :
       (words.left < ox+16*scale-1 || words.right > ox+91*scale+1 ||
       ink.top < oy+9*scale-1 || ink.bottom > oy+50*scale+1)) keyErrors.push(label+" outside registered well");
  }
  const height=innerHeight;
  const buttonBottom=Math.max(...all.map(node=>rect(node).bottom));
  return {
    bottom:rect(get(".assembly")).bottom, command:[rect(get(".command")).height,rect(get(".command")).top],
    body:flatten(get(".world")), content:flatten(get(".bench-content") || get("#bench-content")),
    intent:flatten(get("#intent")), core:flatten(core),
    keys:keyNodes.map(flatten), labels:keyNodes.map(node=>node.textContent),
    safeBottom:Math.round((height-buttonBottom)*100)/100, keyErrors, overlaps
  };
}).toString() + ")()");

    if (process.argv.includes('--pixels')) {
      const pixelDir = process.env.GENESIS_CONSOLE_PIXEL_DIR;
      assert.ok(pixelDir, 'Set GENESIS_CONSOLE_PIXEL_DIR to an output folder');
      await fs.mkdir(pixelDir, {recursive: true});
      const snapshots = [];
      const sceneChecks = [
        ['reading', '.narrative-entry > p, .world-title h1, .bench-head h2, .telemetry strong, .resource-line span'],
        ['dialogue', '.spoken blockquote, .reply span'],
        ['sequencer', '.sequence-title strong, .action-read h4'],
        ['review', '.original-words, .action-read h4'],
        ['revision', '.warning-plate, .action-status'],
        ['character', '#character-title, .character-stats span, .character-port strong, .character-port small']
      ];
      await dimensions(390,844,2);
      for (const theme of themes) {
        for (const [view, sceneSelectors] of sceneChecks) {
          const overlay = Number(view === 'character');
          const stage = view === 'character' ? 'reading' : view;
          await ready(demo, {...fixtures(stage), overlay, theme});
          const selectors = sceneSelectors + (overlay ? '' : ', .core-hit .native-label, .key-label');
          const regions = await evaluate('(' + ((selectors) => {
            return [...document.querySelectorAll(selectors)].filter(node => node.checkVisibility()).map(node => {
              node.dataset.contrast = '';
              const range = document.createRange();
              range.selectNodeContents(node);
              const rect = range.getBoundingClientRect();
              const clip = node.closest('.bench-scroll, .character-access')?.getBoundingClientRect();
              const scale = devicePixelRatio;
              return {
                label: node.textContent.trim(),
                color: getComputedStyle(node).color.match(/\d+/g).map(Number).slice(0,3),
                bounds: [
                  Math.floor(Math.max(0, rect.left) * scale),
                  Math.floor(Math.max(0, rect.top, clip?.top ?? 0) * scale),
                  Math.ceil(Math.min(innerWidth, rect.right) * scale),
                  Math.ceil(Math.min(innerHeight, rect.bottom, clip?.bottom ?? innerHeight) * scale)
                ]
              };
            }).filter(({bounds:[left,top,right,bottom]}) => right - left > 14 && bottom - top > 22);
          }).toString() + ')(' + JSON.stringify(selectors) + ')');
          const name = theme + '-' + view;
          await capture(name + '-ink', pixelDir);
          await evaluate("document.querySelectorAll('[data-contrast]').forEach(e => { e.style.webkitTextFillColor = 'transparent'; e.style.textShadow = 'none'; })");
          await capture(name + '-background', pixelDir);
          snapshots.push({name, theme, view, regions});
        }
      }
      await fs.writeFile(path.join(pixelDir,'contrast-geometry.json'), JSON.stringify(snapshots));
      const stages = Object.keys(require('./manifest.json').keyDerivatives).flatMap(family =>
        Object.values(require('./manifest.json').keyDerivatives[family]).map(entry => entry.path)
      );
      await dimensions(1080, 360, 2);
      await send('Emulation.setDefaultBackgroundColorOverride', {color:{r:0,g:0,b:0,a:0}});
      const renderExports = 'document.body.innerHTML = ""; document.documentElement.setAttribute("style","background:none"); ' +
        'document.body.setAttribute("style","margin:0; background:none; display:grid;grid-template-columns:repeat(5,216px)");' +
        '(' + ((paths) => {
          for (const file of paths) {
            const image = new Image(216, 120);
            image.src = new URL(file, location.href);
            document.body.append(image);
          }
        }).toString() + ')(' + JSON.stringify(stages) + ')';
      await evaluate(renderExports);
      await send('Runtime.evaluate',{awaitPromise:true,expression:'Promise.all([...document.images].map(i=>i.decode()))'});
      await capture('registered-planes',pixelDir);
      console.log('Saved '+snapshots.length+' rendered ink/background pairs and 15 transparent-layer tiles.');
      return;
    }


    await dimensions(390,844);
    for(const view of views){
      await ready(demo,fixtures(view));
      await capture(view);
    }
    await ready(demo,{view:'reading',overlay:'1'});
    await capture('character');
    for(const [width,height] of [[320,700],[375,812],[390,844],[430,932]]){
      for(const text of [100,200]){
        await dimensions(width,height);
        for(const view of views){
          const params={...fixtures(view),text};
          await ready(before,params);
          const old=await evaluate("document.querySelector('.command').getBoundingClientRect().height");
          await ready(demo,params);
          const g=await evaluate(geometry);
          checks.push({width,height,text,view,old,...g});
          ratio(Math.abs(g.bottom-height)<.04 && g.command[0]<=old+.03,'console footprint/edge '+JSON.stringify({width,text,view,old,g}));
          ratio(g.overlaps===0 && g.keyErrors.length===0 && g.safeBottom>=22.95,'console collision/registration '+JSON.stringify({width,text,view,g}));
        }
      }
    }
    await dimensions(390,844);
    const comparison=[];
    for(const theme of themes) {
      await ready(demo,{view:'reading',case:'interpreted',theme});
      comparison.push({theme,...await evaluate(geometry)});
      await capture('theme-'+theme);
    }
    for(const entry of comparison) {
      for(const prop of ['command','core','keys','body','intent','content','safeBottom']) {
        assert.deepEqual(entry[prop],comparison[0][prop],entry.theme+' '+prop);
      }
    }
    await ready(demo,{view:'reading',safe:'34'});
    const modeled=await evaluate(geometry);
    ratio(modeled.safeBottom>=34 && modeled.keyErrors.length===0 && Math.abs(modeled.bottom-844)<.04,'modeled 34px '+JSON.stringify(modeled));
    await ready(demo,{view:'reading'});
    const interaction=await evaluate(("(" + (() => {
  const pad=document.querySelector("#threshold");
  const key=name=>[...document.querySelectorAll(".instrument-key")].find(b=>b.textContent===name);
  const rest=[...document.querySelectorAll(".instrument-key")].map(b=>b.textContent);
  key("Skill").click();
  const skill=[...document.querySelectorAll(".action-meta span")].map(x=>x.textContent);
  key("Move").click();
  const move=[...document.querySelectorAll(".action-meta span")].map(x=>x.textContent);
  key("Speak").click();
  const dialogue=pad.dataset.view;
  key("Write").click();
  const writing=pad.dataset.view;
  const input=document.querySelector("#intent");
  input.value="Speak plainly, then wait.";
  document.querySelector(".core-hit").click();
  key("Steps").click();
  document.querySelector(".core-hit").click();
  const review=pad.dataset.view;
  const submit=document.querySelector(".core-hit").getAttribute("aria-label");
  document.querySelector(".core-hit").click();
  const blocked=pad.dataset.view;
  const draft=document.querySelector("[data-original]").textContent;
  const trigger=document.querySelector("#avatar"), dialog=document.querySelector("dialog");
  trigger.click();
  const avatar=dialog.open&&document.activeElement.id==="close-character";
  const sections=dialog.querySelectorAll("li").length;
  dialog.close();
  const closed=!dialog.open;
  trigger.click();
  return {rest,dialogue,writing,review,submit,blocked,draft,skill,move,avatar,sections,closed};
}).toString() + ")()"));
    assert.deepEqual(interaction,{
      rest:['Speak','Act','Skill','Move'],dialogue:'dialogue',writing:'writing',
      review:'review',submit:'Submit Plan · visual specimen',blocked:'review',
      draft:'Speak plainly, then wait.',skill:['Inspect','Assess'],move:['Movement'],
      avatar:true,sections:6,closed:true,
    });
    await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await wait(50);
    assert.equal(await evaluate("document.activeElement.id"),'avatar');
    await ready(demo,{view:'dialogue',lighting:'off'});
    assert.equal(await evaluate("getComputedStyle(document.querySelector('.core-hit [data-layer=emission]')).opacity"),'0');
    await ready(demo,{view:'dialogue',lighting:'all'});
    assert.equal(await evaluate("getComputedStyle(document.querySelector('.core-hit [data-layer=emission]')).opacity"),'0.85');
    await dimensions(320,700);
    await ready(demo,{view:'reading',text:200,overlay:1});
    const overlay=await evaluate("({inside:document.querySelector('dialog').getBoundingClientRect().bottom<700, label:getComputedStyle(document.querySelector('.character-port-ink')).fontSize})");
    assert.ok(overlay.inside);
    await capture('character-large-320');
    await dimensions(390,844,2);
    await ready(demo,fixtures('sequencer'));
    await capture('sequencer-2x');

    const explorer = pathToFileURL(path.resolve('index.html')).href;
    await dimensions(1240, 1000);
    await ready(explorer, {}, false);
    const explorerCheck = await evaluate('(' + (() => {
      const view = document.querySelector('#view');
      const size = document.querySelector('#size');
      const layer = document.querySelector('#layer');
      const change = node => node.dispatchEvent(new Event('change'));
      view.value = 'character';
      change(view);
      size.value = '320x700';
      change(size);
      layer.value = 'emission';
      change(layer);
      const frame = document.querySelector('#portrait-frame');
      return {
        layer: [...document.querySelectorAll('#key-study img')].map(img => img.dataset.keyLayer),
        width: frame.width,
        overlay: new URL(frame.src).searchParams.get('overlay'),
        states: document.querySelectorAll('#state-study [data-key-state]').length,
        palettes: document.querySelectorAll('.theme-card').length
      };
    }).toString() + ')()');
    assert.deepEqual(explorerCheck,{layer:['emission','emission','emission'],width:'320',overlay:'1',states:20,palettes:4});
    await dimensions(390,844);
    await ready(demo,{view:'writing'});
    const expanded = await evaluate('(' + (() => {
      const button = document.querySelector('#console-expand');
      button.click();
      const opened = button.getAttribute('aria-expanded');
      const openLabel = button.textContent;
      const focused = document.activeElement.id;
      button.click();
      return [opened, openLabel, focused, button.getAttribute('aria-expanded'), button.textContent];
    }).toString() + ')()');
    assert.deepEqual(expanded,['true','Fold','intent','false','Expand']);


    await fs.writeFile(path.join(evidence,'browser-metrics.json'),JSON.stringify({checks,comparison,modeled,interaction,overlay,explorerCheck,expanded,failures},null,2)+'\n');
    if(failures.length) throw new Error(failures.slice(0,6).join('\n')+'\nTotal failures: '+failures.length);
    console.log('Verified '+checks.length+' viewport/state pairs and '+comparison.length+' exact-geometry theme comparisons.');
  } finally {
    ws?.close();
    edge.kill();
  }
})().catch(error=>{ console.error(error); process.exitCode=1; });
