// PF-001 verification-only overlay; not runtime or campaign integration.
function buildOverlay(source){
 function replace(a,b){if(source.split(a).length!==2)throw Error("overlay anchor mismatch "+a.slice(0,90));source=source.replace(a,b)}
 replace('if (a.conds.prone) { delete a.conds.prone;','if (a.conds.prone && !a.conds.grappled && a.budget.movement_ft >= 15) { delete a.conds.prone;');
 replace('if (r.not_grappled_by_me && T.conds.grappled && T.conds.grappled.by === actorId) why.push({ code: "ALREADY_GRAPPLED", text: "You already hold it." });','if (r.not_grappled_by_me && T.conds.grappled) why.push({ code: T.conds.grappled.by === actorId ? "ALREADY_GRAPPLED" : "PF001_OTHER_HOLD", text: "Target already has a holder; no silent transfer." });');
 replace('if (pid === "move" && proj.conds.grappled) why.push({ code: "GRAPPLED", text: "Grappled: your speed is 0." });',`if (pid === "move" && proj.conds.grappled) why.push({ code: "GRAPPLED", text: "Grappled: your speed is 0." });
    if (pid === "draw_sidearm" && proj.conds.grappling) why.push({code:"PF001_OCCUPIED_HAND",text:"The grip occupies the offhand."});
    if (p.pf001) {
      var pt = s.actors[step.target], pc = pt && pt.conds.pf001_control;
      if (p.pf001.held && (!proj.conds.grappling || proj.conds.grappling.target !== step.target || !pt || !pt.conds.grappled || pt.conds.grappled.by !== actorId)) why.push({code:"PF001_NEEDS_OWN_HOLD",text:"Requires your existing reciprocal hold."});
      if (p.pf001.prone && !(pt && pt.conds.prone)) why.push({code:"PF001_NEEDS_PRONE",text:"Requires prone target."});
      if (p.pf001.control && (!pc || pc.by !== actorId)) why.push({code:"PF001_NEEDS_CONTROL",text:"Requires established control."});
      if (p.pf001.noControl && pc) why.push({code:"PF001_CONTROL_EXISTS",text:"Use an authorized transition instead."});
      if (p.pf001.transition && (!["ground","restraint"].includes(step.mode) || (pc && pc.mode === step.mode) || (step.mode === "ground" && !(pt && pt.conds.prone)) || a.profiles.indexOf(step.mode === "ground" ? "pf001_ground" : "pf001_restraint") < 0)) why.push({code:"PF001_INVALID_TRANSITION",text:"Select a distinct learned and eligible control mode."});
      if (p.pf001.martial && !Number.isInteger(a.pf001_martial_bonus)) why.push({code:"PF001_NO_MARTIAL_MAPPING",text:"Fixture lacks explicit martial modifier."});
      if (p.pf001.rest && !((a.resources[pid] || {}).current > 0)) why.push({code:"PF001_REST_LIMIT",text:"No uses remaining."});
    }`);
 replace('if (pid === "grapple") proj.conds.grappling = { by: actorId };','if (pid === "grapple" || pid === "pf001_compound") proj.conds.grappling = { by: actorId, target: step.target };');
 replace('if (p.resolution.actor_bonus != null) am = p.resolution.actor_bonus;',`if (p.resolution.actor_bonus != null) am = p.resolution.actor_bonus;
    if (p.pf001 && p.pf001.martial) am = A.pf001_martial_bonus;`);
 replace('var win = a.total > t.total;','var win = a.total > t.total;');
 replace('var r_ = execStep_(s, ctrl, actorId, step); checkGrapples(s); return r_;',`var r_ = execStep_(s, ctrl, actorId, step); checkGrapples(s); pf001Cleanup(s); return r_;`);
 replace('function execStep(s, ctrl, actorId, step) {',`function pf001Cleanup(s) {
    Object.keys(s.actors).forEach(function(id) {
      var a = s.actors[id], c = a.conds.pf001_control, g = a.conds.grappled;
      if (c && (!g || g.by !== c.by || !s.actors[c.by] || (c.mode === "ground" && !a.conds.prone))) delete a.conds.pf001_control;
    });
  }
  function execStep(s, ctrl, actorId, step) {`);
 replace('a.budget = proj.budget; a.fp = proj.fp; a.reaction_left = proj.reaction_left;','a.budget = proj.budget; a.fp = proj.fp; a.reaction_left = proj.reaction_left;\n    if (p.pf001 && p.pf001.rest) a.resources[step.pid].current--;');
 replace('else if (eff === "grappled") { T.conds.grappled = { by: actorId };',`else if (eff === "pf001_prone") { T.conds.prone = {by:actorId}; log(s,actorId,"Target is prone.",{ev:"pf001_prone",actor:actorId,target:step.target,pid:step.pid}); }
        else if (eff === "pf001_control") { T.conds.pf001_control = {by:actorId,mode:p.pf001.transition ? step.mode : p.pf001.mode}; log(s,actorId,"Control established.",{ev:"pf001_control",actor:actorId,target:step.target,pid:step.pid,mode:T.conds.pf001_control.mode}); }
        else if (eff === "pf001_compound") { T.conds.grappled = {by:actorId}; a.conds.grappling = {target:step.target}; T.conds.prone = {by:actorId}; log(s,actorId,"Hold and prone established.",{ev:"pf001_compound",actor:actorId,target:step.target,pid:step.pid}); }
        else if (eff === "grappled") { T.conds.grappled = { by: actorId };`);
 replace('if (A.conds.prone) dis.push("attacking from the ground");','if (A.conds.prone) dis.push("attacking from the ground");\n    if (A.conds.pf001_control && A.conds.pf001_control.mode === "restraint" && A.conds.pf001_control.by !== defender && p.resolution.melee && !A.conds.prone) dis.push("positional restraint");');
 replace('if (E.reaction_left < 1 || E.down) continue;','if (E.reaction_left < 1 || E.down || (E.conds.pf001_control && E.conds.pf001_control.mode === "ground" && E.conds.pf001_control.by !== actorId)) continue;');
 replace('checkGrapples(s);\n    var ender = current(s);','checkGrapples(s); pf001Cleanup(s);\n    var ender = current(s);');
 return source;
}

function candidateCatalog(c){
 const make=(name,opts,effect,cost={main:1})=>({name,status:"sandbox_proposal",source:"PF-001 noncanonical fixture candidate",cost,requires:{target:"enemy",reach_ft:5,max_size_over:1,...(opts.initiate?{offhand_free:true,not_grappled_by_me:true}:{})},resolution:{type:"contest",actor_skill:"athletics",target_skill:"athletics_or_acrobatics"},effect:{on_success:effect},pf001:opts});
 Object.assign(c.profiles,{
 pf001_shove:make("Shove (prone only)",{},"pf001_prone"),
 pf001_throw:make("Controlled Throw",{held:true,martial:true,rest:true},"pf001_prone"),
 pf001_ground:make("Ground Transition",{held:true,prone:true,noControl:true,mode:"ground",martial:true,rest:true},"pf001_control"),
 pf001_restraint:make("Protective Restraint",{held:true,noControl:true,mode:"restraint",martial:true,rest:true},"pf001_control"),
 pf001_transition:make("Control Transition",{held:true,control:true,transition:true,martial:true,rest:true},"pf001_control"),
 pf001_compound:make("Compound Maneuvers",{initiate:true,martial:true,rest:true},"pf001_compound",{main:1,bonus:1})
 });
 return c
}

function loadEngine(source){const m={exports:{}};Function("module","exports",source)(m,m.exports);return m.exports}

function checks(E,C,S){
 const results=[];const test=(name,f)=>{try{if(!f())throw Error("false");results.push({name,pass:true})}catch(e){results.push({name,pass:false,error:String(e)})}};
 const copy=x=>JSON.parse(JSON.stringify(x));
 function fresh(){const s=E.newState(candidateCatalog(copy(C)),copy(S),"duelist",{seed:7});s.dist["aero|ilsa"]=5;s.actors.aero.pf001_martial_bonus=5;for(const id of Object.keys(s.catalog.profiles).filter(x=>x.startsWith("pf001_"))){s.actors.aero.profiles.push(id);if(s.catalog.profiles[id].pf001.rest)s.actors.aero.resources[id]={max:1,current:1,recovery:"short_rest"}}return s}
 function held(){let s=fresh();s.actors.aero.conds.grappling={target:"ilsa"};s.actors.ilsa.conds.grappled={by:"aero"};return s}
 function scripted(s,who,steps,values){s=copy(s);s.rng.mode="atomic";s.tape=[];s.rng.n=0;for(let i=0;i<40;i++){const r=E.resolveTurn(s,who,steps,{});if(!r.need_dice)return r;const ds=r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:values[d.seq]??1}));s=E.acceptDice(s,ds)}throw Error("dice limit")}
 const run=(s,pid,values=[20,1],extra={})=>scripted(s,"aero",[{pid,target:"ilsa",...extra}],values);
 test("held prone target does not auto-stand",()=>{const s=held();s.actors.ilsa.conds.prone={by:"aero"};return !!E.endTurn(s).actors.ilsa.conds.prone});
 test("unheld prone target preserves legal stand",()=>{const s=fresh();s.actors.ilsa.conds.prone={by:"aero"};const n=E.endTurn(s);return !n.actors.ilsa.conds.prone&&n.actors.ilsa.budget.movement_ft===15});
 test("third-party hold rejected before dice",()=>{const s=fresh();s.actors.ilsa.conds.grappled={by:"other"};return !E.validatePlan(s,"aero",[{pid:"grapple",target:"ilsa"}]).legal});
 test("draw sidearm rejected while gripping",()=>!E.validatePlan(held(),"aero",[{pid:"draw_sidearm"}]).legal);
 test("base grapple tie retains defender",()=>{let r=run(fresh(),"grapple",[10,10]);return !r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.budget.main===0});
 test("base grapple success established from actual resolver",()=>!!run(fresh(),"grapple").state.actors.ilsa.conds.grappled);
 test("shove success prone no damage",()=>{let r=run(fresh(),"pf001_shove");return !!r.state.actors.ilsa.conds.prone&&r.state.actors.ilsa.hp===20&&!r.state.actors.ilsa.conds.grappled});
 test("shove uses ordinary Athletics while throw uses mapped martial",()=>{let a=run(fresh(),"pf001_shove",[10,7]),b=run(held(),"pf001_throw",[10,7]);return !a.state.actors.ilsa.conds.prone&&!!b.state.actors.ilsa.conds.prone});
 test("throw requires existing reciprocal hold",()=>!E.validatePlan(fresh(),"aero",[{pid:"pf001_throw",target:"ilsa"}]).legal);
 test("failed throw spends main and rest use but retains hold",()=>{const r=run(held(),"pf001_throw",[1,20]);return !r.state.actors.ilsa.conds.prone&&!!r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.resources.pf001_throw.current===0&&r.state.actors.aero.budget.main===0});
 test("short rest restores expended use, not action",()=>{let s=run(held(),"pf001_throw",[1,20]).state,n=E.rest(s,"aero","short_rest");return n.actors.aero.resources.pf001_throw.current===1&&n.actors.aero.budget.main===0});
 test("unknown martial modifier rejects candidate",()=>{let s=held();delete s.actors.aero.pf001_martial_bonus;return !E.validatePlan(s,"aero",[{pid:"pf001_throw",target:"ilsa"}]).legal});
 test("ground control requires prone",()=>!E.validatePlan(held(),"aero",[{pid:"pf001_ground",target:"ilsa"}]).legal);
 test("ground control success is dependent and non-damaging",()=>{let s=held();s.actors.ilsa.conds.prone={by:"aero"};let r=run(s,"pf001_ground");return r.state.actors.ilsa.conds.pf001_control?.mode==="ground"&&r.state.actors.ilsa.hp===20});
 test("release clears control, retains prone",()=>{let s=held();s.actors.ilsa.conds.prone={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"ground"};let r=scripted(s,"aero",[{pid:"release_grapple"}],[]);return !r.state.actors.ilsa.conds.pf001_control&&!r.state.actors.ilsa.conds.grappled&&!!r.state.actors.ilsa.conds.prone});
 test("successful escape clears dependent control",()=>{let s=held();s.actors.ilsa.conds.prone={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"ground"};s=E.endTurn(s);let r=scripted(s,"ilsa",[{pid:"escape_grapple"}],[20,1]);return !r.state.actors.ilsa.conds.grappled&&!r.state.actors.ilsa.conds.pf001_control});
 test("escape tie retains hold and control",()=>{let s=held();s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};s=E.endTurn(s);let r=scripted(s,"ilsa",[{pid:"escape_grapple"}],[10,10]);return !!r.state.actors.ilsa.conds.grappled&&!!r.state.actors.ilsa.conds.pf001_control});
 test("restraint applies eligible melee disadvantage only against other target",()=>{let s=held();s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};s.actors.ally=copy(s.actors.aero);s.actors.ally.id="ally";let p=s.catalog.profiles.npc_blade;return E.hasAdv(s,"ilsa","ally",p,{}).dis.includes("positional restraint")&&!E.hasAdv(s,"ilsa","aero",p,{}).dis.includes("positional restraint")});
 test("control transition replaces, not stacks",()=>{let s=held();s.actors.ilsa.conds.prone={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"ground"};let r=run(s,"pf001_transition",[20,1],{mode:"restraint"});return r.state.actors.ilsa.conds.pf001_control?.mode==="restraint"});
 test("duplicate control blocked",()=>{let s=held();s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};return !E.validatePlan(s,"aero",[{pid:"pf001_restraint",target:"ilsa"}]).legal});
 test("compound successful consumes main+bonus and adds no damage",()=>{let r=run(fresh(),"pf001_compound");return !!r.state.actors.ilsa.conds.prone&&!!r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.budget.main===0&&r.state.actors.aero.budget.bonus===0&&r.state.actors.ilsa.hp===20});
 test("compound failed spends both and rest use, establishes neither",()=>{let r=run(fresh(),"pf001_compound",[1,20]);return !r.state.actors.ilsa.conds.prone&&!r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.budget.main===0&&r.state.actors.aero.budget.bonus===0&&r.state.actors.aero.resources.pf001_compound.current===0});
 test("compound rejects unavailable bonus",()=>{let s=fresh();s.actors.aero.budget.bonus=0;return !E.validatePlan(s,"aero",[{pid:"pf001_compound",target:"ilsa"}]).legal});
 test("grapple size gate applies to compound",()=>{let s=fresh();s.actors.ilsa.size="huge";return !E.validatePlan(s,"aero",[{pid:"pf001_compound",target:"ilsa"}]).legal});
 test("same fixed tape reproduces state and receipts",()=>JSON.stringify(run(fresh(),"pf001_compound"))===JSON.stringify(run(fresh(),"pf001_compound")));
 test("range break removes hold/control",()=>{let s=held();s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};s.dist["aero|ilsa"]=10;let n=E.endTurn(s);return !n.actors.ilsa.conds.grappled&&!n.actors.ilsa.conds.pf001_control});
 return results
}

function runSources(src){
 const canonical=v=>v&&typeof v==="object"?Array.isArray(v)?v.map(canonical):Object.fromEntries(Object.keys(v).sort().map(k=>[k,canonical(v[k])])):v;
 const eq=(a,b)=>JSON.stringify(canonical(a))===JSON.stringify(canonical(b));
 const assert=(x,m)=>{if(!x)throw Error(m||"assertion failed")};
 Object.assign(assert,{ok:assert,equal:(a,b,m)=>assert(Object.is(a,b),m||`${a} !== ${b}`),notEqual:(a,b,m)=>assert(!Object.is(a,b),m),strictEqual:(a,b,m)=>assert(Object.is(a,b),m||`${a} !== ${b}`),deepEqual:(a,b,m)=>assert(eq(a,b),m||"deep equality failed"),deepStrictEqual:(a,b,m)=>assert(eq(a,b),m||"deep equality failed"),throws:(f,expected)=>{let e;try{f()}catch(x){e=x}assert(e,"expected throw");if(expected instanceof RegExp)assert(expected.test(String(e)),"wrong error")},doesNotThrow:f=>f()});
 const result=[];
 for(const name of ["test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs"]){
  const mods={};let logs=[],exitCode=null;
  const con={log:(...a)=>logs.push(a.join(" ")),error:(...a)=>logs.push(a.join(" "))};
  function load(n,isMain=false){n=n.split("/").pop();if(mods[n])return mods[n].exports;if(!(n in src))throw Error("unsupported module "+n);const m={exports:{}};mods[n]=m;if(n.endsWith(".json"))return m.exports=JSON.parse(src[n]);const req=p=>p.startsWith("assert")?assert:load(p);req.main=isMain?m:null;Function("module","exports","require","console","process","setTimeout",src[n])(m,m.exports,req,con,{exit:c=>{exitCode=c}},f=>f());return m.exports}
  try{load(name,true)}catch(e){logs.push("EXCEPTION "+String(e));exitCode=99}
  result.push({name,exitCode,summary:logs.slice(-1)[0],fails:logs.filter(l=>/^FAIL|EXCEPTION/.test(l))})
 }
 return result;
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path');const src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=buildOverlay(src['engine.js']);const baseline=runSources(src),regression=runSources({...src,'engine.js':overlay}),cases=checks(loadEngine(overlay),JSON.parse(src['catalog.json']),JSON.parse(src['scenarios.json']));console.log(JSON.stringify({baseline,regression,cases,pass:cases.filter(x=>x.pass).length,total:cases.length},null,2));if(cases.some(c=>!c.pass)||[...baseline,...regression].some(c=>c.exitCode!==0))process.exitCode=1;}
module.exports={buildOverlay,candidateCatalog,loadEngine,checks,runSources};
