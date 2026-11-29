// PF-001 early progression mechanics, verification-only source overlay.
function earlyOverlay(source,core){
 source=core.buildOverlay(source);
 function rep(a,b){if(source.split(a).length!==2)throw Error("early overlay anchor mismatch "+a.slice(0,100));source=source.replace(a,b)}
 rep('if (step.drag) c.movement_ft *= ((s.catalog.ruleset.grapple_drag || {}).movement_multiplier || 2);',`if (step.drag) { var baseMovement = c.movement_ft; c.movement_ft *= ((s.catalog.ruleset.grapple_drag || {}).movement_multiplier || 2); if (step.pf001Modifier === "pf001_controlled_drag") c.movement_ft -= Math.min(5, Math.max(0,c.movement_ft-baseMovement)); }`);
 rep('if (p.pf001) {\n      var pt',`if (step.pf001Modifier) {
      var mod = step.pf001Modifier, modTarget = s.actors[step.target];
      if (!["pf001_balance_break","pf001_controlled_drag","pf001_grip_break"].includes(mod) || a.profiles.indexOf(mod)<0 || !((a.resources[mod]||{}).current>0) || proj.used["pf001_modifier:"+mod]) why.push({code:"PF001_MODIFIER_UNAVAILABLE",text:"Modifier not learned, expended or unsupported."});
      if (mod==="pf001_balance_break" && (pid!=="pf001_shove" || !proj.conds.grappling || proj.conds.grappling.target!==step.target || !modTarget || !modTarget.conds.grappled || modTarget.conds.grappled.by!==actorId)) why.push({code:"PF001_BAD_MODIFIER_CONTEXT",text:"Balance Break modifies a legal Shove against your held target."});
      if (mod==="pf001_controlled_drag" && (pid!=="move" || !step.drag || !proj.conds.grappling || cost.movement_ft<=0)) why.push({code:"PF001_BAD_MODIFIER_CONTEXT",text:"Controlled Drag requires real drag movement."});
      if (mod==="pf001_grip_break" && pid!=="escape_grapple") why.push({code:"PF001_BAD_MODIFIER_CONTEXT",text:"Grip Break modifies Escape Grapple."});
    }
    if (pid==="grapple" && actorId!=="aero" && !Number.isInteger(a.pf001_martial_bonus)) why.push({code:"PF001_NO_MARTIAL_MAPPING",text:"No authorized actor-specific grapple modifier."});
    if (p.pf001) {
      var pt`);
 rep('if (p.pf001.prone && !(pt && pt.conds.prone))',`if ((pid==="pf001_throw"||pid==="pf001_shove") && pt && pt.conds.prone) why.push({code:"PF001_ALREADY_PRONE",text:"Prone-only action has no new result."});
      if (p.pf001.prone && !(pt && pt.conds.prone))`);
 rep('if (step.augment) proj.used["cap:augment"] = 1;\n    if (p.resolution','if (step.augment) proj.used["cap:augment"] = 1;\n    if (step.pf001Modifier) proj.used["pf001_modifier:"+step.pf001Modifier]=1;\n    if (p.resolution');
 rep('function contest(s, actorId, targetId, p) {','function contest(s, actorId, targetId, p, modifier) {');
 rep('if (p.pf001 && p.pf001.martial) am = A.pf001_martial_bonus;','if ((p.pf001 && p.pf001.martial) || (p.id==="grapple" && Number.isInteger(A.pf001_martial_bonus))) am = A.pf001_martial_bonus;');
 rep('adv: !!(A.advantage_on && A.advantage_on[ask]), kind: "contest"','adv: !!(A.advantage_on && A.advantage_on[ask]), extra: modifier==="pf001_balance_break"?[{label:"Balance Break",sides:4}]:[], kind: "contest"');
 rep('if (p.pf001 && p.pf001.rest) a.resources[step.pid].current--;','if (p.pf001 && p.pf001.rest) a.resources[step.pid].current--;\n    if (step.pf001Modifier) { a.resources[step.pf001Modifier].current--; a.used["pf001_modifier:"+step.pf001Modifier]=1; }');
 rep('var gid = a.conds.grappled.by, G = s.actors[gid], gp = (G.profiles.indexOf("grapple") >= 0 && profile(s, "grapple").resolution.actor_bonus != null) ? profile(s, "grapple").resolution.actor_bonus : (G.skills.athletics || 0);',`var gid = a.conds.grappled.by, G = s.actors[gid], gp = Number.isInteger(G.pf001_martial_bonus)?G.pf001_martial_bonus:((G.id==="aero" && G.profiles.indexOf("grapple") >= 0 && profile(s,"grapple").resolution.actor_bonus != null) ? profile(s,"grapple").resolution.actor_bonus : (G.skills.athletics || 0));`);
 rep('kind: "contest", vs: { type: "opposed", target: gid }','extra: step.pf001Modifier==="pf001_grip_break"?[{label:"Grip Break",sides:4}]:[], kind: "contest", vs: { type: "opposed", target: gid }');
 rep('var eg = rollDice(s, gid, "holds against the escape (grapple check)"',`var grip=false;
      if (!G.down && G.profiles.includes("pf001_secure_grip") && ((G.resources.pf001_secure_grip||{}).current>0)) { grip=decide(s,ctrl,gid,"pf001_retention_modifier",["pf001_secure_grip"],{attacker:actorId,defender:gid,depth:0})==="pf001_secure_grip"; if(grip)G.resources.pf001_secure_grip.current--; }
      var eg = rollDice(s, gid, "holds against the escape (grapple check)"`);
 rep('kind: "contest", vs: { type: "opposed_against", target: actorId, value: ea.total }','extra: grip?[{label:"Secure Grip",sides:4}]:[], kind: "contest", vs: { type: "opposed_against", target: actorId, value: ea.total }');
 rep('if (esc_) { delete a.conds.grappled; if (G.conds.grappling && G.conds.grappling.target === actorId) delete G.conds.grappling; log(s, actorId, a.name + " breaks the hold.", { ev: "release", actor: gid, target: actorId, why: "escaped" }); }',`if (esc_) { delete a.conds.grappled; if (G.conds.grappling && G.conds.grappling.target === actorId) delete G.conds.grappling; log(s, actorId, a.name + " breaks the hold.", { ev: "release", actor: gid, target: actorId, why: "escaped" }); pf001Cleanup(s); pf001Counter(s,ctrl,actorId,gid,"pf001_flow_reversal","pf001_after_escape"); }`);
 rep('function execStep(s, ctrl, actorId, step) {',`function pf001Counter(s,ctrl,actorId,target,pid,trigger) {
    var a=s.actors[actorId], p=profile(s,pid); if(!p || !a.profiles.includes(pid))return false;
    var step={pid:pid,target:target}, av=availability(s,actorId,pid,step,project(s,actorId));
    if(!av.ok)return false;
    var choice=decide(s,ctrl,actorId,trigger,[pid],{attacker:target,defender:actorId,depth:1});
    if(choice!==pid)return false;
    var proj=project(s,actorId); spend(proj,av.cost); a.budget=proj.budget; a.fp=proj.fp; a.reaction_left=proj.reaction_left; a.resources[pid].current--;
    var win=contest(s,actorId,target,p);
    if(win){s.actors[target].conds.grappled={by:actorId};a.conds.grappling={target:target};log(s,actorId,"Counter-grapple established.",{ev:"grapple",actor:actorId,target:target,pid:pid});}
    return win;
  }
  function execStep(s, ctrl, actorId, step) {`);
 rep('var win = contest(s, actorId, step.target, p);','var win = contest(s, actorId, step.target, p, step.pf001Modifier);');
 rep('} else if (step.pid === "feint") log(s, step.target, T.name + " reads the feint and does not commit.");','} else if (step.pid === "feint") log(s, step.target, T.name + " reads the feint and does not commit.");\n      else if(step.pid==="grapple") pf001Counter(s,ctrl,step.target,actorId,"pf001_counterhold","pf001_after_failed_grapple");');
 return source
}

function earlyCatalog(c,core){
 c=core.candidateCatalog(c);
 for(const [id,name] of [["pf001_secure_grip","Secure Grip"],["pf001_balance_break","Balance Break"],["pf001_controlled_drag","Controlled Drag"],["pf001_grip_break","Grip Break"]])c.profiles[id]={name,status:"sandbox_proposal",source:"PF-001 verification-only",cost:{},trigger:"pf001_modifier_only",requires:{},pf001:{rest:true}};
 for(const [id,name,trigger] of [["pf001_flow_reversal","Flow Reversal","pf001_after_escape"],["pf001_counterhold","Counterhold","pf001_after_failed_grapple"]])c.profiles[id]={name,status:"sandbox_proposal",source:"PF-001 verification-only",cost:{reaction:1},trigger,requires:{target:"enemy",reach_ft:5,offhand_free:true,not_grappled_by_me:true,max_size_over:1},resolution:{type:"contest",actor_skill:"martial",target_skill:"athletics_or_acrobatics"},effect:{on_success:"grappled"},pf001:{martial:true,rest:true}};
 return c
}

function earlyChecks(E,C,S,core){
 const out=[],copy=x=>JSON.parse(JSON.stringify(x)),test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(){let s=E.newState(earlyCatalog(copy(C),core),copy(S),"duelist",{seed:7,atomic:true});s.dist["aero|ilsa"]=5;let A=s.actors.aero;A.pf001_martial_bonus=5;for(const id of Object.keys(s.catalog.profiles).filter(k=>k.startsWith("pf001_"))){A.profiles.push(id);if(s.catalog.profiles[id].pf001.rest)A.resources[id]={max:1,current:1,recovery:"short_rest"}}return s}
 function held(by="aero"){let s=fresh(),target=by==="aero"?"ilsa":"aero";s.actors[by].conds.grappling={target};s.actors[target].conds.grappled={by};if(by==="ilsa")s.actors.ilsa.pf001_martial_bonus=2;return s}
 function play(s,actor,plan,dice=[],choicesByKind={}){let choices={},prompts=[];for(let i=0;i<60;i++){let r=E.resolveTurn(s,actor,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:dice[d.seq]??1})));continue}if(r.paused){prompts.push(r.paused);choices[r.paused.key]=choicesByKind[r.paused.kind]??null;continue}return {...r,prompts}}throw Error("resolution limit")}
 test("Balance Break is unavailable without own hold",()=>!E.validatePlan(fresh(),"aero",[{pid:"pf001_shove",target:"ilsa",pf001Modifier:"pf001_balance_break"}]).legal);
 test("Balance Break modifies shove with accepted extra d4 and consumes use",()=>{let r=play(held(),"aero",[{pid:"pf001_shove",target:"ilsa",pf001Modifier:"pf001_balance_break"}],[10,4,7]);return !!r.state.actors.ilsa.conds.prone&&r.state.actors.aero.resources.pf001_balance_break.current===0&&r.receipts[0].extra[0].value===4});
 test("unlearned modifier refused, no dice",()=>{let s=held();s.actors.aero.profiles=s.actors.aero.profiles.filter(x=>x!=="pf001_balance_break");return !E.validatePlan(s,"aero",[{pid:"pf001_shove",target:"ilsa",pf001Modifier:"pf001_balance_break"}]).legal});
 test("modifier-only profiles cannot be executed as standalone steps",()=>!E.validatePlan(fresh(),"aero",[{pid:"pf001_secure_grip"}]).legal);
 test("Controlled Drag saves five additional movement feet",()=>{let r=play(held(),"aero",[{pid:"move",dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag"}]);return r.state.actors.aero.budget.movement_ft===5&&!!r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.resources.pf001_controlled_drag.current===0});
 test("Controlled Drag does not authorize move without hold",()=>!E.validatePlan(fresh(),"aero",[{pid:"move",dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag"}]).legal);
 test("Controlled Drag cannot be reused in same projected plan",()=>{let s=held();s.actors.aero.budget.movement_ft=60;return !E.validatePlan(s,"aero",[{pid:"move",dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag"},{pid:"move",dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag"}]).legal});
 test("Secure Grip offers optional pre-retention choice",()=>{let s=E.endTurn(held());let r=play(s,"ilsa",[{pid:"escape_grapple"}],[10,8,4],{pf001_retention_modifier:"pf001_secure_grip"});return r.prompts.some(p=>p.kind==="pf001_retention_modifier")&&!!r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.resources.pf001_secure_grip.current===0&&r.state.actors.aero.reaction_left===1&&r.receipts[1].extra[0].value===4});
 test("declining Secure Grip preserves use",()=>{let r=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[10,8]);return !r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.resources.pf001_secure_grip.current===1});
 test("Grip Break adds d4 to escape without extra action",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_grip_break"}],[8,4,10],{pf001_after_escape:null});return !r.state.actors.aero.conds.grappled&&r.state.actors.aero.budget.main===0&&r.state.actors.aero.resources.pf001_grip_break.current===0&&r.receipts[0].extra[0].value===4});
 test("Flow Reversal after escape spends reaction and use, new hold",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,20,1],{pf001_after_escape:"pf001_flow_reversal"});return !!r.state.actors.ilsa.conds.grappled&&r.state.actors.ilsa.conds.grappled.by==="aero"&&!r.state.actors.aero.conds.grappled&&r.state.actors.aero.reaction_left===0&&r.state.actors.aero.resources.pf001_flow_reversal.current===0});
 test("failed Flow Reversal leaves escape intact",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,1,20],{pf001_after_escape:"pf001_flow_reversal"});return !r.state.actors.aero.conds.grappled&&!r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.reaction_left===0});
 test("Flow Reversal absent on failed escape",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[1,20],{pf001_after_escape:"pf001_flow_reversal"});return r.prompts.every(p=>p.kind!=="pf001_after_escape")&&!!r.state.actors.aero.conds.grappled});
 test("Flow Reversal absent when reaction spent",()=>{let s=held("ilsa");s.actors.aero.reaction_left=0;let r=play(s,"aero",[{pid:"escape_grapple"}],[20,1]);return r.prompts.every(p=>p.kind!=="pf001_after_escape")&&r.state.actors.aero.resources.pf001_flow_reversal.current===1});
 test("Flow Reversal absent when offhand occupied",()=>{let s=held("ilsa");s.actors.aero.sidearm.held=true;let r=play(s,"aero",[{pid:"escape_grapple"}],[20,1]);return r.prompts.every(p=>p.kind!=="pf001_after_escape")});
 test("Flow Reversal cannot be manually submitted as turn step",()=>!E.validatePlan(fresh(),"aero",[{pid:"pf001_flow_reversal",target:"ilsa"}]).legal);
 test("Counterhold triggers only on failed initiating grapple and no recursive counter",()=>{let s=fresh();s.actors.ilsa.profiles.push("grapple");s.actors.ilsa.pf001_martial_bonus=2;s=E.endTurn(s);let r=play(s,"ilsa",[{pid:"grapple",target:"aero"}],[1,20,20,1],{pf001_after_failed_grapple:"pf001_counterhold"});return r.prompts.filter(p=>p.kind==="pf001_after_failed_grapple").length===1&&r.state.actors.ilsa.conds.grappled?.by==="aero"&&r.state.actors.aero.reaction_left===0&&r.state.actors.aero.resources.pf001_counterhold.current===0});
 test("NPC with grapple but missing actor-specific mapping refused",()=>{let s=fresh();s.actors.ilsa.profiles.push("grapple");s=E.endTurn(s);return !E.validatePlan(s,"ilsa",[{pid:"grapple",target:"aero"}]).legal});
 test("short rest restores early uses without restoring reaction",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,20,1],{pf001_after_escape:"pf001_flow_reversal"}),n=E.rest(r.state,"aero","short_rest");return n.actors.aero.resources.pf001_flow_reversal.current===1&&n.actors.aero.reaction_left===0});
 test("Flow Reversal replay identical, including accepted rolls",()=>{let a=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,20,1],{pf001_after_escape:"pf001_flow_reversal"}),b=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,20,1],{pf001_after_escape:"pf001_flow_reversal"});return JSON.stringify(a)===JSON.stringify(b)});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=earlyOverlay(src['engine.js'],core),E=core.loadEngine(overlay),C=JSON.parse(src['catalog.json']),S=JSON.parse(src['scenarios.json']);const result={regression:core.runSources({...src,'engine.js':overlay}),core:core.checks(E,C,S),early:earlyChecks(E,C,S,core)};console.log(JSON.stringify(result,null,2));if(result.regression.some(x=>x.exitCode!==0)||[...result.core,...result.early].some(x=>!x.pass))process.exitCode=1;}
module.exports={earlyOverlay,earlyCatalog,earlyChecks};
