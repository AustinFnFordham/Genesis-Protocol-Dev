// PF-001 advanced mechanics fixture, not runtime integration.
function advancedOverlay(source,core,early,combined){
 source=combined.combinedOverlay(source,core,early);
 function rep(a,b){if(source.split(a).length!==2)throw Error("advanced anchor mismatch: "+a);source=source.replace(a,b)}
 // Reject noninteger dice even when supplied by a fixture.
 rep('if (!(r.value >= 1 && r.value <= r.sides))','if (!Number.isInteger(r.value) || !Number.isInteger(r.sides) || !(r.value >= 1 && r.value <= r.sides))');
 rep('if (p.pf001) {\n      var pt',`if (step.pf001Skill) {
      var skill=step.pf001Skill;
      if (step.pf001Modifier || !p.pf001 || !p.pf001.martial || !["pf001_throw","pf001_ground","pf001_restraint","pf001_transition","pf001_compound","pf001_sweep"].includes(pid) || !["athletics","acrobatics"].includes(skill) || !Number.isInteger(a.skills[skill]) || a.skills[skill]===a.pf001_martial_bonus || !a.profiles.includes("pf001_adaptive_grappler") || !((a.resources.pf001_adaptive_grappler||{}).current>0) || proj.used.pf001_adaptive_grappler) why.push({code:"PF001_SUBSTITUTION_DENIED",text:"Needs learned Adaptive Grappler and a distinct approved physical skill."});
    }
    if (pid==="pf001_sweep") {
      var g=proj.conds.grappled, c=proj.conds.pf001_control, h=s.actors[step.target];
      if(!g||g.by!==step.target||!c||c.by!==step.target||c.mode!=="ground"||!proj.conds.prone||!h||h.conds.grappling?.target!==actorId||h.conds.grappled||proj.conds.grappling) why.push({code:"PF001_SWEEP_NEEDS_RECIPROCAL_GROUND",text:"Needs ground control against you and a legal reciprocal hold."});
    }
    if(pid==="pf001_blade_transition") {
      if(proj.used.pf001_release_target!==step.target||proj.conds.grappling||!a.profiles.includes("saber_strike")) why.push({code:"PF001_RELEASE_REQUIRED",text:"Requires your voluntary release of this hostile this turn, and a learned compatible strike."});
    }
    if (p.pf001) {
      var pt`);
 rep('if (pid === "release_grapple") delete proj.conds.grappling;',`if (pid === "release_grapple" && proj.conds.grappling) {proj.used.pf001_release_target=proj.conds.grappling.target;delete proj.conds.grappling;}
    if(pid==="pf001_blade_transition")delete proj.used.pf001_release_target;
    if(step.pf001Skill)proj.used.pf001_adaptive_grappler=1;`);
 rep('function contest(s, actorId, targetId, p, modifier) {','function contest(s, actorId, targetId, p, modifier, ctrl, alternateSkill) {');
 rep('if ((p.pf001 && p.pf001.martial) || (p.id==="grapple" && Number.isInteger(A.pf001_martial_bonus))) am = A.pf001_martial_bonus;',`if ((p.pf001 && p.pf001.martial) || (p.id==="grapple" && Number.isInteger(A.pf001_martial_bonus))) am = A.pf001_martial_bonus;
    if(alternateSkill){ask=alternateSkill;am=A.skills[alternateSkill];}`);
 rep('extra: modifier==="pf001_balance_break"?[{label:"Balance Break",sides:4}]:[]','extra: modifier==="pf001_balance_break"?[{label:"Balance Break",sides:4}]:modifier==="pf001_counter_mastery"?[{label:"Counter Mastery",sides:4}]:[]');
 rep('var win = a.total > t.total;',`var originalPair=a.receipt+","+t.receipt, reroll=null;
    if(a.total>t.total && ["grapple","pf001_compound","pf001_flow_reversal","pf001_counterhold","pf001_sweep"].includes(p.id) && ctrl && pf001UseChoice(s,ctrl,targetId,actorId,"pf001_failed_grapple_defense",["pf001_uncatchable"])) {
      var old=t; t=rollDice(s,targetId,"Uncatchable (replacement defense)",old.formula,{adv:old.mode==="advantage",dis:old.mode==="disadvantage",kind:"contest_reroll",vs:{type:"opposed_against",target:actorId,value:a.total}});
      reroll={technique:"pf001_uncatchable",actor:targetId,original:old.receipt,replacement:t.receipt,opposing:a.receipt};
    }
    var win = a.total > t.total;`);
 rep('pid: p.id || null, a: a.total, t: t.total, win: win','pid: p.id || null, a: a.total, t: t.total, win: win, pf001_original_pair:originalPair, pf001_reroll:reroll, pf001_modifier:modifier||null, pf001_skill:alternateSkill||null');
 rep('function pf001Counter(s,ctrl,actorId,target,pid,trigger) {',`function pf001UseChoice(s,ctrl,actorId,other,kind,ids){
    var a=s.actors[actorId];if(!a||a.down)return null;
    var opts=ids.filter(function(id){return a.profiles.includes(id)&&((a.resources[id]||{}).current>0);});
    if(!opts.length)return null;
    var chosen=decide(s,ctrl,actorId,kind,opts,{attacker:other,defender:actorId,depth:1});
    if(chosen){a.resources[chosen].current--;return chosen;}return null;
  }
  function pf001Counter(s,ctrl,actorId,target,pid,trigger) {`);
 rep('var win=contest(s,actorId,target,p);','var boost=pf001UseChoice(s,ctrl,actorId,target,"pf001_counter_modifier",["pf001_counter_mastery"]);var win=contest(s,actorId,target,p,boost,ctrl);');
 rep('if (step.pf001Modifier) { a.resources[step.pf001Modifier].current--; a.used["pf001_modifier:"+step.pf001Modifier]=1; }',`if (step.pf001Modifier) { a.resources[step.pf001Modifier].current--; a.used["pf001_modifier:"+step.pf001Modifier]=1; }
    if(step.pf001Skill){a.resources.pf001_adaptive_grappler.current--;a.used.pf001_adaptive_grappler=1;}`);
 rep('var hg = a.conds.grappling.target; delete a.conds.grappling;',`var hg = a.conds.grappling.target; a.used.pf001_release_target=hg; delete a.conds.grappling;`);
 rep('var grip=false;\n      if (!G.down && G.profiles.includes("pf001_secure_grip") && ((G.resources.pf001_secure_grip||{}).current>0)) { grip=decide(s,ctrl,gid,"pf001_retention_modifier",["pf001_secure_grip"],{attacker:actorId,defender:gid,depth:0})==="pf001_secure_grip"; if(grip)G.resources.pf001_secure_grip.current--; }',`var grip=pf001UseChoice(s,ctrl,gid,actorId,"pf001_retention_modifier",["pf001_secure_grip","pf001_perfect_hold"]);`);
 rep('extra: grip?[{label:"Secure Grip",sides:4}]:[]','extra: grip?[{label:grip==="pf001_perfect_hold"?"Perfect Hold":"Secure Grip",sides:grip==="pf001_perfect_hold"?6:4}]:[]');
 rep('var esc_ = ea.total > eg.total;',`var epair=ea.receipt+","+eg.receipt, ereroll=null;
      if(ea.total>eg.total && !grip && pf001UseChoice(s,ctrl,gid,actorId,"pf001_failed_retention",["pf001_adaptive_grip"])) {
        var oldg=eg;eg=rollDice(s,gid,"Adaptive Grip (replacement retention)",oldg.formula,{kind:"contest_reroll",vs:{type:"opposed_against",target:actorId,value:ea.total}});
        ereroll={technique:"pf001_adaptive_grip",actor:gid,original:oldg.receipt,replacement:eg.receipt,opposing:ea.receipt};
      } else if(ea.total<=eg.total && !step.pf001Modifier && pf001UseChoice(s,ctrl,actorId,gid,"pf001_failed_escape",["pf001_masterful_escape"])){
        var olde=ea;ea=rollDice(s,actorId,"Masterful Escape (replacement escape)",olde.formula,{kind:"contest_reroll",vs:{type:"opposed_against",target:gid,value:eg.total}});
        ereroll={technique:"pf001_masterful_escape",actor:actorId,original:olde.receipt,replacement:ea.receipt,opposing:eg.receipt};
      }
      var esc_ = ea.total > eg.total;`);
 rep('pid: "escape_grapple", a: ea.total, t: eg.total, win: esc_','pid: "escape_grapple", a: ea.total, t: eg.total, win: esc_, pf001_original_pair:epair,pf001_reroll:ereroll,pf001_retention_modifier:grip||null');
 rep('if (step.pid === "pounce") { setDistance(s, actorId, step.target, 5); }','if (step.pid === "pounce") { setDistance(s, actorId, step.target, 5); }\n      if(step.pid==="pf001_blade_transition")delete a.used.pf001_release_target;');
 rep('var win = contest(s, actorId, step.target, p, step.pf001Modifier);','var win = contest(s, actorId, step.target, p, step.pf001Modifier,ctrl,step.pf001Skill);');
 rep('else if (eff === "pf001_prone")','else if (eff === "pf001_sweep") { delete a.conds.grappled;delete a.conds.pf001_control;delete T.conds.grappling; a.conds.grappling={target:step.target};T.conds.grappled={by:actorId}; if(T.conds.prone)T.conds.pf001_control={by:actorId,mode:"ground"};log(s,actorId,"Reciprocal hold established.",{ev:"pf001_sweep",actor:actorId,target:step.target,pid:step.pid}); }\n        else if (eff === "pf001_prone")');
 return source
}

function advancedCatalog(c,core,early){
 c=early.earlyCatalog(c,core);
 const marker=(name,rest="short_rest")=>({name,status:"sandbox_proposal",source:"PF-001 fixture",cost:{},trigger:"pf001_modifier_only",requires:{},pf001:{rest:true,recovery:rest}});
 for(const [id,name,rest] of [["adaptive_grip","Adaptive Grip"],["counter_mastery","Counter Mastery"],["uncatchable","Uncatchable","long_rest"],["perfect_hold","Perfect Hold","long_rest"],["adaptive_grappler","Adaptive Grappler","long_rest"],["masterful_escape","Masterful Escape","long_rest"]])c.profiles["pf001_"+id]=marker(name,rest);
 c.profiles.pf001_sweep={name:"Positional Sweep",status:"sandbox_proposal",source:"PF-001 fixture",cost:{main:1},requires:{target:"enemy",reach_ft:5,offhand_free:true,not_grappled_by_me:true,max_size_over:1},resolution:{type:"contest",actor_skill:"martial",target_skill:"athletics_or_acrobatics"},effect:{on_success:"pf001_sweep"},pf001:{martial:true,rest:true}};
 c.profiles.pf001_blade_transition={...JSON.parse(JSON.stringify(c.profiles.saber_strike)),name:"Blade Transition",status:"sandbox_proposal",source:"PF-001 saber fixture only",cost:{bonus:1},pf001:{rest:true}};
 return c
}

function advancedChecks(E,C,S,core,early){
 const results=[],copy=x=>JSON.parse(JSON.stringify(x));
 function test(name,f){try{if(!f())throw Error("false");results.push({name,pass:true})}catch(e){results.push({name,pass:false,error:String(e)})}}
 function fresh(){let s=E.newState(advancedCatalog(copy(C),core,early),copy(S),"duelist",{seed:7,atomic:true});s.dist["aero|ilsa"]=5;for(const id of ["aero","ilsa"]){let a=s.actors[id];a.pf001_martial_bonus=id==="aero"?5:2;if(id==="ilsa"){a.profiles.push("grapple");a.controller="player"}for(const p of Object.keys(s.catalog.profiles).filter(x=>x.startsWith("pf001_"))){a.profiles.push(p);a.resources[p]={max:1,current:1,recovery:s.catalog.profiles[p].pf001.recovery||"short_rest"}}}return s}
 function held(by="aero",ground=false){let s=fresh(),t=by==="aero"?"ilsa":"aero";s.actors[by].conds.grappling={target:t};s.actors[t].conds.grappled={by};if(ground){s.actors[t].conds.prone={by};s.actors[t].conds.pf001_control={by,mode:"ground"}}return s}
 function play(s,who,plan,dice=[],select={}){let choices={},prompts=[];for(let i=0;i<80;i++){let r=E.resolveTurn(s,who,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:dice[d.seq]??1})));continue}if(r.paused){prompts.push(r.paused);choices[r.paused.key]=select[r.paused.kind]??null;continue}return {...r,prompts}}throw Error("resolution limit")}
 const contest=r=>r.log?.find(l=>l.ev==="contest");
 test("sweep success atomically reverses hold; preserves both postures",()=>{let r=play(held("ilsa",true),"aero",[{pid:"pf001_sweep",target:"ilsa"}],[20,1]);return r.state.actors.ilsa.conds.grappled?.by==="aero"&&!r.state.actors.aero.conds.grappled&&r.state.actors.aero.conds.prone&&!r.state.actors.ilsa.conds.prone&&!r.state.actors.ilsa.conds.pf001_control});
 test("sweep failure retains original ground control",()=>{let r=play(held("ilsa",true),"aero",[{pid:"pf001_sweep",target:"ilsa"}],[1,20]);return r.state.actors.aero.conds.pf001_control?.by==="ilsa"&&r.state.actors.aero.resources.pf001_sweep.current===0});
 test("sweep refused without ground control",()=>!E.validatePlan(held("ilsa"),"aero",[{pid:"pf001_sweep",target:"ilsa"}]).legal);
 test("sweep refused with occupied offhand",()=>{let s=held("ilsa",true);s.actors.aero.sidearm.held=true;return !E.validatePlan(s,"aero",[{pid:"pf001_sweep",target:"ilsa"}]).legal});
 test("blade transition only after voluntary same-target release",()=>{let s=held();return !E.validatePlan(s,"aero",[{pid:"pf001_blade_transition",target:"ilsa"}]).legal&&E.validatePlan(s,"aero",[{pid:"release_grapple"},{pid:"pf001_blade_transition",target:"ilsa"}]).legal});
 test("blade transition uses Bonus, normal attack and no Main",()=>{let r=play(held(),"aero",[{pid:"release_grapple"},{pid:"pf001_blade_transition",target:"ilsa"}],[15,4]);return r.log.some(l=>l.ev==="attack"&&l.pid==="pf001_blade_transition")&&r.state.actors.aero.budget.bonus===0&&r.state.actors.aero.budget.main===1&&r.state.actors.aero.resources.pf001_blade_transition.current===0&&!r.state.actors.ilsa.conds.grappled});
 test("blade transition rejects unlit saber",()=>{let s=held();s.actors.aero.weapon.ignited=false;return !E.validatePlan(s,"aero",[{pid:"release_grapple"},{pid:"pf001_blade_transition",target:"ilsa"}]).legal});
 test("adaptive grip rerolls holder only, original and replacement receipts",()=>{let r=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[15,1,20],{pf001_failed_retention:"pf001_adaptive_grip"}),c=contest(r);return r.receipts.length===3&&c.pf001_reroll?.opposing===r.receipts[0].receipt&&c.t===25&&!c.win&&r.state.actors.ilsa.conds.grappled&&r.state.actors.aero.resources.pf001_adaptive_grip.current===0});
 test("adaptive grip must use worse replacement too",()=>{let r=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[15,8,1],{pf001_failed_retention:"pf001_adaptive_grip"});return contest(r).t===6&&!r.state.actors.ilsa.conds.grappled});
 test("perfect hold adds accepted d6, excludes secure grip and reroll",()=>{let r=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[20,1,6],{pf001_retention_modifier:"pf001_perfect_hold",pf001_failed_retention:"pf001_adaptive_grip"});return r.receipts.length===2&&r.receipts[1].extra[0].value===6&&r.state.actors.aero.resources.pf001_secure_grip.current===1&&r.state.actors.aero.resources.pf001_adaptive_grip.current===1&&r.state.actors.aero.resources.pf001_perfect_hold.current===0});
 test("perfect hold restores only on long rest",()=>{let s=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[20,1,6],{pf001_retention_modifier:"pf001_perfect_hold"}).state;return E.rest(s,"aero","short_rest").actors.aero.resources.pf001_perfect_hold.current===0&&E.rest(s,"aero","long_rest").actors.aero.resources.pf001_perfect_hold.current===1});
 test("uncatchable rerolls only defender and denies original success",()=>{let r=play(fresh(),"aero",[{pid:"grapple",target:"ilsa"}],[10,1,20],{pf001_failed_grapple_defense:"pf001_uncatchable"}),c=contest(r);return c.a===15&&c.t===25&&!c.win&&c.pf001_reroll?.actor==="ilsa"&&!r.state.actors.ilsa.conds.grappled});
 test("uncatchable tie retains defender",()=>{let r=play(fresh(),"aero",[{pid:"grapple",target:"ilsa"}],[10,1,10],{pf001_failed_grapple_defense:"pf001_uncatchable"});return contest(r).a===contest(r).t&&!contest(r).win});
 test("uncatchable not offered if initiating attack already failed",()=>{let r=play(fresh(),"aero",[{pid:"grapple",target:"ilsa"}],[1,20],{pf001_failed_grapple_defense:"pf001_uncatchable"});return r.prompts.every(p=>p.kind!=="pf001_failed_grapple_defense")});
 test("counter mastery adds accepted d4 only after learned counter selected",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,7,4,9],{pf001_after_escape:"pf001_flow_reversal",pf001_counter_modifier:"pf001_counter_mastery"});return r.receipts.some(x=>x.extra?.some(e=>e.label==="Counter Mastery"&&e.value===4))&&r.state.actors.ilsa.conds.grappled?.by==="aero"&&r.state.actors.aero.reaction_left===0&&r.state.actors.aero.resources.pf001_counter_mastery.current===0});
 test("adaptive grappler uses explicit different skill and spends LR use",()=>{let s=held();s.actors.aero.skills.acrobatics=7;let r=play(s,"aero",[{pid:"pf001_throw",target:"ilsa",pf001Skill:"acrobatics"}],[10,11]);return contest(r).a===17&&contest(r).win&&r.state.actors.aero.resources.pf001_adaptive_grappler.current===0});
 test("adaptive grappler rejects unapproved mental skill",()=>!E.validatePlan(held(),"aero",[{pid:"pf001_throw",target:"ilsa",pf001Skill:"insight"}]).legal);
 test("adaptive grappler rejects duplicate or arbitrary base substitution",()=>{let s=held();s.actors.aero.skills.acrobatics=5;return !E.validatePlan(s,"aero",[{pid:"pf001_throw",target:"ilsa",pf001Skill:"acrobatics"}]).legal&&!E.validatePlan(fresh(),"aero",[{pid:"grapple",target:"ilsa",pf001Skill:"athletics"}]).legal});
 test("masterful escape rerolls escaper only",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[1,12,20],{pf001_failed_escape:"pf001_masterful_escape"});return contest(r).a===23&&contest(r).t===14&&contest(r).win&&r.receipts.length===3&&!r.state.actors.aero.conds.grappled});
 test("masterful escape cannot stack with grip break",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_grip_break"}],[1,1,20],{pf001_failed_escape:"pf001_masterful_escape"});return r.receipts.length===2&&r.state.actors.aero.resources.pf001_masterful_escape.current===1});
 test("fractional dice rejected before tape commit",()=>{try{E.acceptDice(fresh(),[{seq:0,sides:20,value:1.5}]);return false}catch(e){return true}});
 return results
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=advancedOverlay(src['engine.js'],core,early,combined),E=core.loadEngine(overlay),C=JSON.parse(src['catalog.json']),S=JSON.parse(src['scenarios.json']);const result={regression:core.runSources({...src,'engine.js':overlay}),core:core.checks(E,C,S),early:early.earlyChecks(E,C,S,core),advanced:advancedChecks(E,C,S,core,early)};console.log(JSON.stringify(result,null,2));if(result.regression.some(r=>r.exitCode!==0)||[...result.core,...result.early,...result.advanced].some(x=>!x.pass))process.exitCode=1;}
module.exports={advancedOverlay,advancedCatalog,advancedChecks};
