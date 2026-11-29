// PF-001 linked mechanics and acquired refinements, verification-only.
function linkedOverlay(source,core,early,combined,advanced){
 source=advanced.advancedOverlay(source,core,early,combined);
 function rep(a,b){if(source.split(a).length!==2)throw Error("linked anchor mismatch: "+a);source=source.replace(a,b)}
 rep('a.used = {};\n    ["dodging"', 'a.used = {}; delete a.conds.pf001_guarded_release;\n    ["dodging"');
 rep('if (step.augment) c.fp = (c.fp || 0) + 1;','if (step.augment || step.pf001Modifier==="pf001_force_assisted_escape") c.fp = (c.fp || 0) + 1;');
 rep('["pf001_balance_break","pf001_controlled_drag","pf001_grip_break"].includes(mod)','["pf001_balance_break","pf001_controlled_drag","pf001_grip_break","pf001_defensive_recovery","pf001_force_assisted_escape","pf001_guarded_release"].includes(mod)');
 rep('if (mod==="pf001_grip_break" && pid!=="escape_grapple")',`if (mod==="pf001_defensive_recovery" && (pid!=="escape_grapple" || !proj.conds.pf001_control || proj.conds.pf001_control.by!==proj.conds.grappled?.by)) why.push({code:"PF001_CONTROL_REQUIRED",text:"Defensive Recovery requires dependent control against you."});
      if (mod==="pf001_guarded_release" && (pid!=="release_grapple" || !proj.conds.grappling || !s.actors[proj.conds.grappling.target] || s.actors[proj.conds.grappling.target].side===a.side)) why.push({code:"PF001_HOSTILE_RELEASE_REQUIRED",text:"Requires voluntary release of a hostile held creature."});
      if (mod==="pf001_force_assisted_escape" && (pid!=="escape_grapple" || !s.switches.force_augmentation || !a.profiles.includes("force_augment") || !(a.pf001_force_discipline_rank>=3) || proj.used["cap:augment"] || step.augment)) why.push({code:"PF001_FORCE_ESCAPE_DENIED",text:"Requires authorized Force augmentation, Force discipline R3 and an unused augmentation opportunity."});
      if (mod==="pf001_grip_break" && pid!=="escape_grapple")`);
 rep('if (step.pf001Skill) {\n      var skill',`if (step.pf001Refinement) {
      var refinements={pf001_ref_grip_break_r5:"pf001_grip_break",pf001_ref_defensive_recovery_r5:"pf001_defensive_recovery",pf001_ref_guarded_release_r5:"pf001_guarded_release",pf001_ref_balance_break_r5:"pf001_balance_break",pf001_ref_controlled_drag_r5:"pf001_controlled_drag",pf001_ref_force_assisted_escape_r15:"pf001_force_assisted_escape"};
      if (refinements[step.pf001Refinement]!==step.pf001Modifier || !a.profiles.includes(step.pf001Refinement))why.push({code:"PF001_REFINEMENT_DENIED",text:"Refinement not acquired or incompatible with chosen base activation."});
    }
    if (step.pf001Skill) {
      var skill`);
 rep('Math.min(5, Math.max(0,c.movement_ft-baseMovement))','Math.min(step.pf001Refinement==="pf001_ref_controlled_drag_r5"?10:5, Math.max(0,c.movement_ft-baseMovement))');
 rep('if (step.augment) proj.used["cap:augment"] = 1;','if (step.augment || step.pf001Modifier==="pf001_force_assisted_escape") proj.used["cap:augment"] = 1;');
 rep('if (step.augment) a.used["cap:augment"] = 1;','if (step.augment || step.pf001Modifier==="pf001_force_assisted_escape") a.used["cap:augment"] = 1;');
 rep('function contest(s, actorId, targetId, p, modifier, ctrl, alternateSkill) {','function contest(s, actorId, targetId, p, modifier, ctrl, alternateSkill, refinement) {');
 rep('modifier==="pf001_balance_break"?[{label:"Balance Break",sides:4}]','modifier==="pf001_balance_break"?[{label:"Balance Break",sides:refinement==="pf001_ref_balance_break_r5"?6:4}]');
 rep('pf001_skill:alternateSkill||null','pf001_skill:alternateSkill||null,pf001_refinement:refinement||null');
 rep('contest(s, actorId, step.target, p, step.pf001Modifier,ctrl,step.pf001Skill);','contest(s, actorId, step.target, p, step.pf001Modifier,ctrl,step.pf001Skill,step.pf001Refinement);');
 rep('a.used.pf001_release_target=hg; delete a.conds.grappling;',`a.used.pf001_release_target=hg;
      if(step.pf001Modifier==="pf001_guarded_release")a.conds.pf001_guarded_release={against:hg,bonus:step.pf001Refinement==="pf001_ref_guarded_release_r5"?2:1};
      delete a.conds.grappling;`);
 rep('extra: step.pf001Modifier==="pf001_grip_break"?[{label:"Grip Break",sides:4}]:[]',`extra: step.pf001Modifier==="pf001_grip_break"?[{label:"Grip Break",sides:step.pf001Refinement==="pf001_ref_grip_break_r5"?6:4}]:step.pf001Modifier==="pf001_defensive_recovery"?[{label:"Defensive Recovery",sides:step.pf001Refinement==="pf001_ref_defensive_recovery_r5"?6:4}]:step.pf001Modifier==="pf001_force_assisted_escape"?[{label:"Force-Assisted Escape",sides:step.pf001Refinement==="pf001_ref_force_assisted_escape_r15"?6:4}]:[]`);
 rep('var opts=ids.filter(function(id){return a.profiles.includes(id)&&((a.resources[id]||{}).current>0);});',`var opts=ids.filter(function(id){return a.profiles.includes(id)&&((a.resources[id]||{}).current>0);});
    if(kind==="pf001_retention_modifier"&&opts.includes("pf001_secure_grip")&&a.profiles.includes("pf001_ref_secure_grip_r5"))opts.push("pf001_ref_secure_grip_r5");
    if(kind==="pf001_retention_modifier"&&opts.includes("pf001_perfect_hold")&&a.profiles.includes("pf001_ref_perfect_hold_r5"))opts.push("pf001_ref_perfect_hold_r5");`);
 rep('if(chosen){a.resources[chosen].current--;return chosen;}return null;',`if(chosen){var parent=chosen==="pf001_ref_secure_grip_r5"?"pf001_secure_grip":chosen==="pf001_ref_perfect_hold_r5"?"pf001_perfect_hold":chosen;a.resources[parent].current--;return chosen;}return null;`);
 rep('grip==="pf001_perfect_hold"?"Perfect Hold":"Secure Grip",sides:grip==="pf001_perfect_hold"?6:4',`["pf001_perfect_hold","pf001_ref_perfect_hold_r5"].includes(grip)?"Perfect Hold":"Secure Grip",sides:grip==="pf001_ref_perfect_hold_r5"?8:grip==="pf001_perfect_hold"||grip==="pf001_ref_secure_grip_r5"?6:4`);
 rep('pf001_retention_modifier:grip||null','pf001_retention_modifier:grip||null,pf001_modifier:step.pf001Modifier||null,pf001_refinement:step.pf001Refinement||null');
 rep('var ad = hasAdv(s, attacker, defender, p, { dodged: dodged });',`var guard=D.conds.pf001_guarded_release, guardBonus=guard&&guard.against===attacker&&p.resolution.melee?guard.bonus:0;
    if(guardBonus)delete D.conds.pf001_guarded_release;
    var effectiveAC=D.ac+guardBonus;
    var ad = hasAdv(s, attacker, defender, p, { dodged: dodged });`);
 rep('target: defender, value: D.ac, adv:', 'target: defender, value: effectiveAC, adv:');
 rep('crit || r.total >= D.ac','crit || r.total >= effectiveAC');
 if(source.split('r.total < D.ac + bonus').length!==3)throw Error('parry anchors');source=source.split('r.total < D.ac + bonus').join('r.total < effectiveAC + bonus'); // source has two occurrences on same line, use below correction if needed
 rep('counter: ctx.counter, augment: !!opts.augment','counter: ctx.counter, augment: !!opts.augment,pf001_guard_bonus:guardBonus');
 rep('if (l.nat === 20 || l.nat === 1) return;','if (l.nat === 20 || l.nat === 1 || l.pf001_guard_bonus) return;');
 return source
}

function linkedCatalog(c,core,early,advanced){
 c=advanced.advancedCatalog(c,core,early);
 for(const [id,name] of [["defensive_recovery","Defensive Recovery"],["guarded_release","Guarded Release"],["force_assisted_escape","Force-Assisted Escape"]])c.profiles["pf001_"+id]={name,status:"sandbox_proposal",source:"PF-001 linked fixture",trigger:"pf001_modifier_only",cost:{},requires:{},pf001:{rest:true}};
 const refs={grip_break_r5:"Grip Break refinement",defensive_recovery_r5:"Defensive Recovery refinement",guarded_release_r5:"Guarded Release refinement",balance_break_r5:"Measured Disruption",controlled_drag_r5:"Efficient Drag",force_assisted_escape_r15:"Force-Assisted Escape refinement",secure_grip_r5:"Steady Hold",perfect_hold_r5:"Perfect Timing"};
 for(const [id,name] of Object.entries(refs))c.profiles["pf001_ref_"+id]={name,status:"sandbox_proposal",source:"PF-001 refinement fixture; uses parent cooldown",trigger:"pf001_modifier_only",cost:{},requires:{},pf001:{refinement:true}};
 return c
}

function linkedChecks(E,C,S,core,early,advanced){
 const out=[],copy=x=>JSON.parse(JSON.stringify(x)),test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(){let s=E.newState(linkedCatalog(copy(C),core,early,advanced),copy(S),"duelist",{seed:7,atomic:true});s.dist["aero|ilsa"]=5;for(const id of ["aero","ilsa"]){let a=s.actors[id];a.pf001_martial_bonus=id==="aero"?5:2;if(id==="ilsa"){a.profiles.push("grapple");a.controller="player"}for(const p of Object.keys(s.catalog.profiles).filter(x=>x.startsWith("pf001_")&&!x.startsWith("pf001_ref_"))){a.profiles.push(p);a.resources[p]={max:1,current:1,recovery:s.catalog.profiles[p].pf001.recovery||"short_rest"}}}s.actors.aero.pf001_force_discipline_rank=3;return s}
 function held(by="aero",control=false){let s=fresh(),t=by==="aero"?"ilsa":"aero";s.actors[by].conds.grappling={target:t};s.actors[t].conds.grappled={by};if(control)s.actors[t].conds.pf001_control={by,mode:"restraint"};return s}
 function play(s,who,plan,dice=[],select={}){let choices={};for(let i=0;i<80;i++){let r=E.resolveTurn(s,who,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:dice[d.seq]??1})));continue}if(r.paused){choices[r.paused.key]=select[r.paused.kind]??null;continue}return r}throw Error("resolution limit")}
 const c=r=>r.log?.find(x=>x.ev==="contest");
 function grant(s,p){s.actors.aero.profiles.push(p);return s}
 test("Defensive Recovery requires actual control",()=>!E.validatePlan(held("ilsa"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_defensive_recovery"}]).legal);
 test("Defensive Recovery is one normal escape, clears hold and control",()=>{let r=play(held("ilsa",true),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_defensive_recovery"}],[8,4,10]);return c(r).win&&!r.state.actors.aero.conds.pf001_control&&!r.state.actors.aero.conds.grappled&&r.state.actors.aero.budget.main===0});
 test("Guarded Release consumes no action and applies temporary AC",()=>{let r=play(held(),"aero",[{pid:"release_grapple",pf001Modifier:"pf001_guarded_release"}]);return r.state.actors.aero.budget.main===1&&r.state.actors.aero.conds.pf001_guarded_release?.bonus===1&&r.state.actors.aero.resources.pf001_guarded_release.current===0});
 test("Guarded Release turns eligible hit into miss, consumed without changing base AC",()=>{let s=play(held(),"aero",[{pid:"release_grapple",pf001Modifier:"pf001_guarded_release"}]).state;s=E.endTurn(s);let r=play(s,"ilsa",[{pid:"npc_blade",target:"aero"}],[8]);return r.log.some(x=>x.ev==="miss")&&r.log.some(x=>x.pf001_guard_bonus===1)&&!r.state.actors.aero.conds.pf001_guarded_release&&r.state.actors.aero.ac===13&&r.state.actors.aero.hp===11});
 test("Guarded Release expires on own next turn",()=>{let s=play(held(),"aero",[{pid:"release_grapple",pf001Modifier:"pf001_guarded_release"}]).state;return !E.endTurn(E.endTurn(s)).actors.aero.conds.pf001_guarded_release});
 test("Force-Assisted Escape checks discipline and FP",()=>{let s=held("ilsa");s.actors.aero.pf001_force_discipline_rank=2;let p=[{pid:"escape_grapple",pf001Modifier:"pf001_force_assisted_escape"}];if(E.validatePlan(s,"aero",p).legal)return false;s.actors.aero.pf001_force_discipline_rank=3;s.actors.aero.fp=0;return !E.validatePlan(s,"aero",p).legal});
 test("Force-Assisted Escape costs 1FP, d4, shared augmentation cap",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_force_assisted_escape"}],[8,4,10]);return r.state.actors.aero.fp===2&&r.state.actors.aero.used["cap:augment"]===1&&r.receipts[0].extra[0].label==="Force-Assisted Escape"&&c(r).win});
 test("existing augmentation use blocks Force-Assisted Escape",()=>{let s=held("ilsa");s.actors.aero.used["cap:augment"]=1;return !E.validatePlan(s,"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_force_assisted_escape"}]).legal});
 test("unowned refinement refused",()=>!E.validatePlan(held("ilsa"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_grip_break",pf001Refinement:"pf001_ref_grip_break_r5"}]).legal);
 test("refinement cannot attach to unrelated base",()=>!E.validatePlan(grant(held("ilsa"),"pf001_ref_grip_break_r5"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_force_assisted_escape",pf001Refinement:"pf001_ref_grip_break_r5"}]).legal);
 test("Grip Break R5 replaces d4 by d6 without second use pool",()=>{let s=grant(held("ilsa"),"pf001_ref_grip_break_r5"),r=play(s,"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_grip_break",pf001Refinement:"pf001_ref_grip_break_r5"}],[5,6,10]);return r.receipts[0].extra[0].value===6&&r.state.actors.aero.resources.pf001_grip_break.current===0&&!r.state.actors.aero.resources.pf001_ref_grip_break_r5});
 test("Defensive Recovery R5 uses d6",()=>{let r=play(grant(held("ilsa",true),"pf001_ref_defensive_recovery_r5"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_defensive_recovery",pf001Refinement:"pf001_ref_defensive_recovery_r5"}],[5,6,10]);return r.receipts[0].extra[0].value===6});
 test("Guarded Release R5 changes only conditional AC bonus",()=>{let r=play(grant(held(),"pf001_ref_guarded_release_r5"),"aero",[{pid:"release_grapple",pf001Modifier:"pf001_guarded_release",pf001Refinement:"pf001_ref_guarded_release_r5"}]);return r.state.actors.aero.conds.pf001_guarded_release.bonus===2&&r.state.actors.aero.ac===13});
 test("Balance Break R5 uses d6 in actual shove",()=>{let r=play(grant(held(),"pf001_ref_balance_break_r5"),"aero",[{pid:"pf001_shove",target:"ilsa",pf001Modifier:"pf001_balance_break",pf001Refinement:"pf001_ref_balance_break_r5"}],[10,6,7]);return r.receipts[0].extra[0].value===6&&c(r).win});
 test("Efficient Drag waives ten extra feet, not base cost",()=>{let r=play(grant(held(),"pf001_ref_controlled_drag_r5"),"aero",[{pid:"move",dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag",pf001Refinement:"pf001_ref_controlled_drag_r5"}]);return r.state.actors.aero.budget.movement_ft===10});
 test("Force-Assisted Escape R15 replaces d4 by d6, same FP",()=>{let r=play(grant(held("ilsa"),"pf001_ref_force_assisted_escape_r15"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_force_assisted_escape",pf001Refinement:"pf001_ref_force_assisted_escape_r15"}],[5,6,10]);return r.receipts[0].extra[0].value===6&&r.state.actors.aero.fp===2});
 test("Steady Hold spends Secure Grip use, no separate cooldown",()=>{let s=E.endTurn(grant(held(),"pf001_ref_secure_grip_r5")),r=play(s,"ilsa",[{pid:"escape_grapple"}],[10,8,6],{pf001_retention_modifier:"pf001_ref_secure_grip_r5"});return r.receipts[1].extra[0].value===6&&r.state.actors.aero.resources.pf001_secure_grip.current===0});
 test("Perfect Timing spends Perfect Hold use, d8",()=>{let s=E.endTurn(grant(held(),"pf001_ref_perfect_hold_r5")),r=play(s,"ilsa",[{pid:"escape_grapple"}],[10,8,8],{pf001_retention_modifier:"pf001_ref_perfect_hold_r5"});return r.receipts[1].extra[0].value===8&&r.state.actors.aero.resources.pf001_perfect_hold.current===0});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),advanced=require('./verify_advanced_grapple.cjs'),src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=linkedOverlay(src['engine.js'],core,early,combined,advanced),E=core.loadEngine(overlay),C=JSON.parse(src['catalog.json']),S=JSON.parse(src['scenarios.json']);const result={regression:core.runSources({...src,'engine.js':overlay}),core:core.checks(E,C,S),early:early.earlyChecks(E,C,S,core),advanced:advanced.advancedChecks(E,C,S,core,early),linked:linkedChecks(E,C,S,core,early,advanced)};console.log(JSON.stringify(result,null,2));if(result.regression.some(r=>r.exitCode!==0)||[...result.core,...result.early,...result.advanced,...result.linked].some(x=>!x.pass))process.exitCode=1;}
module.exports={linkedOverlay,linkedCatalog,linkedChecks};
