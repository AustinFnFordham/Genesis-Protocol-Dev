// PF-001 opt-in spatial bridge over existing resolver; no runtime deployment.
function spatialOverlay(source,core,early,combined,advanced,linked,evidence){
 source=evidence.evidenceOverlay(source,core,early,combined,advanced,linked);
 function rep(a,b){if(source.split(a).length!==2)throw Error("spatial anchor "+a);source=source.replace(a,b)}
 rep('function distance(s, a, b) { if (a === b) return 0;', 'function distance(s, a, b) { if (s.spatial) return SP.distance(s.spatial,a,b); if (a === b) return 0;');
 rep('function setDistance(s, a, b, v) { s.dist[key(a, b)] = Math.max(5, v); }','function setDistance(s, a, b, v) { if(s.spatial)throw Error("SPATIAL_POSITION_REQUIRED"); s.dist[key(a, b)] = Math.max(5, v); }');
 rep('a.budget = budgetFor(s);   // a new turn restores the actor\'s own budget',`a.budget = budgetFor(s);   // a new turn restores the actor's own budget
    if(s.spatial){var m=SP.startMovement(s.spatial,a.id,a.conds.grappled||a.down?0:s.spatial.actors[a.id].speed);s.spatial=m.after;a.budget.movement_ft=m.available;}`);
 rep('dist: clone(s.dist), melee_attacked:', 'dist: clone(s.dist), spatial:s.spatial?clone(s.spatial):null, melee_attacked:');
 rep('function costOf(s, actorId, pid, step, proj) {',`function spatialMovePlan(s,id,step,proj,prepaid){
    if(step.dest!=="path"||step.target!==undefined||!Array.isArray(step.path))return {ok:false,code:"EXPLICIT_PATH_REQUIRED"};
    var dragged=step.drag&&proj.conds.grappling?proj.conds.grappling.target:null;
    if(step.drag&&(!dragged||!s.actors[dragged]||s.actors[dragged].down||s.actors[dragged].conds.grappling||s.actors[dragged].conds.grappled?.by!==id && s.actors[id].conds.grappling?.target===dragged))return {ok:false,code:"INVALID_DRAG_RELATION"};
    if(step.pf001Modifier==="pf001_controlled_drag"&&!dragged)return {ok:false,code:"NEEDS_DRAG"};
    return SP.pathPlan(proj.spatial,id,step.path,{mode:"voluntary",budget:prepaid?Number.MAX_SAFE_INTEGER:proj.budget.movement_ft,immobile:!!proj.conds.grappled||!!proj.down,dragged,dragDiscount:step.pf001Modifier==="pf001_controlled_drag"?(step.pf001Refinement==="pf001_ref_controlled_drag_r5"?10:5):0});
  }
  function costOf(s, actorId, pid, step, proj) {`);
 rep('var p = profile(s, pid), c = Object.assign({}, p.cost || {});','var p = profile(s, pid), c = Object.assign({}, p.cost || {});\n    if(s.spatial&&pid==="move"){var sm=spatialMovePlan(s,actorId,step,proj,false);return {movement_ft:sm.ok?sm.cost:0};}');
 rep('var cost = costOf(s, actorId, pid, step, proj);',`var cost = costOf(s, actorId, pid, step, proj);
    if(s.spatial&&pid==="move"){var sm=spatialMovePlan(s,actorId,step,proj,false);if(!sm.ok)why.push({code:sm.code,text:"Spatial path is not currently legal."});}
    if(s.spatial&&["pounce","recover_weapon","minor_telekinesis","blade_bind","controlled_takedown","npc_bind"].includes(pid))why.push({code:"SPATIAL_EFFECT_PENDING",text:"This location-changing or loose-object effect has no spatial implementation."});`);
 rep('if (pid === "move" && step.target) {','if(s.spatial&&pid==="move"){var sm=spatialMovePlan(s,actorId,step,proj,true);if(!sm.ok)throw Error("PROJECTED_PATH_CHANGED");proj.spatial=sm.after;proj.dist=SP.syncDistances(sm.after);}\n    else if (pid === "move" && step.target) {');
 rep('if (step.drag && gt) { proj.dist[key(actorId, gt)] = 5; }','if (step.drag && gt) { if(!s.spatial)proj.dist[key(actorId, gt)] = 5; }');
 rep('function doMove(s, ctrl, actorId, step) {','function doMove(s, ctrl, actorId, step) {\n    if(s.spatial)return spatialDoMove(s,ctrl,actorId,step);');
 rep('function doMove(s, ctrl, actorId, step) {',`function spatialDoMove(s,ctrl,id,step){
    var a=s.actors[id],plan=spatialMovePlan(s,id,step,project(s,id),true);
    if(!plan.ok)throw Error("PREPAID_PATH_CHANGED:"+plan.code);
    var dragged=step.drag&&a.conds.grappling?a.conds.grappling.target:null,paid=0;
    if(a.conds.grappling&&!dragged){var target=a.conds.grappling.target;delete a.conds.grappling;if(s.actors[target]?.conds.grappled?.by===id)delete s.actors[target].conds.grappled;pf001Cleanup(s);log(s,id,"Hold released for movement.",{ev:"release",actor:id,target:target,why:"moved"});}
    for(var seg of plan.segments){
      var candidates=enemiesOf(s,id).filter(function(e){return e!==dragged&&visibleTo(s,e,id);}).sort();
      for(var e of candidates){
        var enemy=s.actors[e];if(enemy.down||enemy.reaction_left<1||enemy.conds.pf001_control?.mode==="ground"&&enemy.conds.pf001_control.by!==id)continue;
        var attacks=enemy.profiles.filter(function(pid){
          var p=profile(s,pid),req=p?.requires||{},reach=req.reach_ft||5;
          if(!p?.resolution?.melee||p.resolution.type!=="attack"||p.trigger||req.condition||req.after_melee_attack_this_turn||p.pf001||distance(s,e,id)>reach||SP.distance(seg.after,e,id)<=reach)return false;
          if(req.weapon_kind&&(!enemy.weapon?.held||enemy.weapon.kind!==req.weapon_kind)||req.held&&!enemy.weapon?.held||req.ignited&&enemy.weapon?.kind==="lightsaber"&&!enemy.weapon.ignited||req.offhand_free&&(enemy.sidearm?.held||enemy.conds.grappling))return false;
          return true;
        });
        if(!attacks.length)continue;
        var choice=decide(s,ctrl,e,"opportunity_attack",attacks.slice(0,1),{attacker:id,defender:e,depth:0});
        if(choice){enemy.reaction_left--;log(s,e,"Opportunity attack before movement.",{ev:"spatial_oa",actor:e,target:id});attack(s,ctrl,e,id,choice,{depth:1});checkGrapples(s);pf001Cleanup(s);}
        if(a.down||a.conds.grappled||dragged&&a.conds.grappling?.target!==dragged){a.budget.movement_ft+=plan.cost-paid;return true;}
      }
      // Revalidate actual geometry, not stale segment snapshots. Existing reaction effects cannot teleport.
      var next=clone(s.spatial);for(var moved of [id,dragged].filter(Boolean)){next.actors[moved].x=seg.after.actors[moved].x;next.actors[moved].y=seg.after.actors[moved].y;}
      if(!SP.valid(next).ok){a.budget.movement_ft+=plan.cost-paid;return true;}
      s.spatial=next;s.dist=SP.syncDistances(next);paid+=seg.cost;
      log(s,id,"Moves 5 ft.",{ev:"spatial_step",actor:id,from:seg.from,to:seg.to,cost:seg.cost,pf001_step:s._step});
      if(dragged)log(s,id,"Drags held target 5 ft.",{ev:"drag",actor:id,target:dragged,pid:"move",pf001_step:s._step,pf001_modifier:step.pf001Modifier||null,pf001_refinement:step.pf001Refinement||null});
      checkGrapples(s);pf001Cleanup(s);
      Object.keys(s.actors).forEach(function(t){var f=s.actors[t].conds.feinted;if(f&&distance(s,f.by,t)>5)delete s.actors[t].conds.feinted;});
    }
    return true;
  }
  function doMove(s, ctrl, actorId, step) {`);
 // One evidence event per completed declared drag, not a different log row per cell.
 rep('if(dragged)log(s,id,"Drags held target 5 ft.",{ev:"drag",actor:id,target:dragged,pid:"move",pf001_step:s._step,pf001_modifier:step.pf001Modifier||null,pf001_refinement:step.pf001Refinement||null});','');
 rep('var dragged=step.drag&&a.conds.grappling?a.conds.grappling.target:null,paid=0;','var dragged=step.drag&&a.conds.grappling?a.conds.grappling.target:null,paid=0,movedCount=0;\n    function recordDrag(){if(dragged&&movedCount)log(s,id,"Drags held target.",{ev:"drag",actor:id,target:dragged,pid:"move",pf001_step:s._step,pf001_modifier:step.pf001Modifier||null,pf001_refinement:step.pf001Refinement||null,moved_ft:movedCount*5});}');
 if(source.split('a.budget.movement_ft+=plan.cost-paid;return true;').length!==3)throw Error("refund anchors");
 source=source.split('a.budget.movement_ft+=plan.cost-paid;return true;').join('a.budget.movement_ft+=plan.cost-paid;recordDrag();return true;');
 rep('paid+=seg.cost;','paid+=seg.cost;movedCount++;');
 rep('    return true;\n  }\n  function doMove(s, ctrl, actorId, step) {','    recordDrag();return true;\n  }\n  function doMove(s, ctrl, actorId, step) {');
 return source
}

function loadSpatialEngine(source,SP){const m={exports:{}};Function("module","exports","SP",source)(m,m.exports,SP);return m.exports}

function attachScene(E,SP,s,scene){
 if(!SP.valid(scene).ok||Object.keys(s.actors).sort().join()!==Object.keys(scene.actors).sort().join())throw Error("SCENE_ACTOR_MISMATCH");
 s=JSON.parse(JSON.stringify(s));s.spatial=JSON.parse(JSON.stringify(scene));s.dist=SP.syncDistances(s.spatial);for(const [id,a] of Object.entries(s.actors))a.budget.movement_ft=Math.min(a.budget.movement_ft,s.spatial.actors[id].speed);return s
}

function spatialEngineChecks(E,SP,C,S,core,early,advanced,linked){
 const out=[],copy=x=>JSON.parse(JSON.stringify(x)),test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(terrain={},a={x:2,y:2},b={x:3,y:2}){let s=E.newState(linked.linkedCatalog(copy(C),core,early,advanced),copy(S),"duelist",{seed:7,atomic:true});s=attachScene(E,SP,s,SP.scene(10,10,{aero:a,ilsa:b},terrain));s.actors.aero.pf001_martial_bonus=5;s.actors.ilsa.controller="player";for(const id of ["pf001_controlled_drag","pf001_ref_controlled_drag_r5","pf001_throw"]){s.actors.aero.profiles.push(id);if(!id.startsWith("pf001_ref"))s.actors.aero.resources[id]={max:1,current:1,recovery:"short_rest"}}return s}
 function held(){let s=fresh();s.actors.aero.conds.grappling={target:"ilsa"};s.actors.ilsa.conds.grappled={by:"aero"};return s}
 function move(path,extra={}){return {pid:"move",dest:"path",path,...extra}}
 function play(s,who,plan,values=[],choicesByKind={}){let choices={},prompts=[];for(let i=0;i<80;i++){let r=E.resolveTurn(s,who,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:values[d.seq]??1})));continue}if(r.paused){prompts.push(r.paused);choices[r.paused.key]=choicesByKind[r.paused.kind]??null;continue}return {...r,prompts}}throw Error("resolution limit")}
 test("spatial distance overrides inconsistent legacy cache",()=>{let s=fresh();s.dist["aero|ilsa"]=99;return E.distance(s,"aero","ilsa")===5});
 test("explicit path required, abstract movement refused",()=>!E.validatePlan(fresh(),"aero",[{pid:"move",dest:"withdraw"}]).legal);
 test("blocked path rejected before movement, no dice",()=>{let s=fresh({"2,1":"wall"}),r=E.resolveTurn(s,"aero",[move([{x:2,y:1}])],{});return !!r.refused&&r.state.spatial.actors.aero.y===2});
 test("moving within reach does not trigger opportunity attack",()=>{let r=play(fresh(),"aero",[move([{x:2,y:1}])]);return r.prompts.length===0&&r.state.spatial.actors.aero.y===1&&r.state.actors.aero.budget.movement_ft===25});
 test("exit reach pauses before movement, then decline commits",()=>{let s=fresh(),p=[move([{x:1,y:2}])],r=E.resolveTurn(s,"aero",p,{});return r.paused?.kind==="opportunity_attack"&&r.state.spatial.actors.aero.x===2&&play(s,"aero",p).state.spatial.actors.aero.x===1});
 test("accepted OA resolves through actual dice, spends reaction before moving",()=>{let r=play(fresh(),"aero",[move([{x:1,y:2}])],[1],{opportunity_attack:"npc_blade"});return r.receipts[0].actor==="ilsa"&&r.state.actors.ilsa.reaction_left===0&&r.state.spatial.actors.aero.x===1&&r.log.some(x=>x.ev==="spatial_oa")});
 test("OA downs mover, refunds untraversed path and leaves position",()=>{let s=fresh();s.actors.aero.hp=1;let r=play(s,"aero",[move([{x:1,y:2},{x:0,y:2}])],[20,8,8],{opportunity_attack:"npc_blade"});return r.state.actors.aero.down&&r.state.spatial.actors.aero.x===2&&r.state.actors.aero.budget.movement_ft===30});
 test("multi-step move updates distances for subsequent attack",()=>{let s=fresh({}, {x:1,y:2},{x:3,y:2});let p=[move([{x:2,y:2}]),{pid:"saber_strike",target:"ilsa"}],v=E.validatePlan(s,"aero",p);return v.legal&&play(s,"aero",p,[1]).log.some(x=>x.ev==="attack")});
 test("moving away invalidates subsequent out-of-reach attack during preview",()=>!E.validatePlan(fresh(),"aero",[move([{x:1,y:2}]),{pid:"saber_strike",target:"ilsa"}]).legal);
 test("drag preserves offset and hold; one evidence log per move",()=>{let r=play(held(),"aero",[move([{x:2,y:1},{x:2,y:0}],{drag:true})]);return r.state.spatial.actors.ilsa.x===3&&r.state.spatial.actors.ilsa.y===0&&r.state.actors.aero.budget.movement_ft===10&&r.log.filter(x=>x.ev==="drag").length===1&&r.state.actors.ilsa.conds.grappled.by==="aero"});
 test("drag refinement waives only additional cost",()=>{let r=play(held(),"aero",[move([{x:2,y:1},{x:2,y:0}],{drag:true,pf001Modifier:"pf001_controlled_drag",pf001Refinement:"pf001_ref_controlled_drag_r5"})]);return r.state.actors.aero.budget.movement_ft===20&&r.state.actors.aero.resources.pf001_controlled_drag.current===0});
 test("ordinary movement releases hold and dependent control",()=>{let s=held();s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};let r=play(s,"aero",[move([{x:2,y:1}])]);return !r.state.actors.ilsa.conds.grappled&&!r.state.actors.ilsa.conds.pf001_control});
 test("grappled actor cannot move",()=>{let s=fresh();s.actors.ilsa.conds.grappling={target:"aero"};s.actors.aero.conds.grappled={by:"ilsa"};return !E.validatePlan(s,"aero",[move([{x:2,y:1}])]).legal});
 test("difficult terrain cost and turn reset",()=>{let r=play(fresh({"2,1":"difficult"}),"aero",[move([{x:2,y:1}])]);return r.state.actors.aero.budget.movement_ft===20&&E.endTurn(E.endTurn(r.state)).actors.aero.budget.movement_ft===30});
 test("movement debt deducted on next own start once",()=>{let s=fresh();s.spatial.actors.aero.debt=10;s=E.endTurn(E.endTurn(s));return s.actors.aero.budget.movement_ft===20&&s.spatial.actors.aero.debt===0&&E.endTurn(E.endTurn(s)).actors.aero.budget.movement_ft===30});
 test("unsupported direct displacement profile fails closed",()=>{let s=fresh();s.actors.aero.profiles.push("pounce");return E.validatePlan(s,"aero",[{pid:"pounce",target:"ilsa"}]).steps[0].reasons.some(x=>x.code==="SPATIAL_EFFECT_PENDING")});
 test("same path, dice and choices replay identically",()=>{let p=[move([{x:1,y:2}])],s=fresh();return JSON.stringify(play(s,"aero",p,[1],{opportunity_attack:"npc_blade"}))===JSON.stringify(play(s,"aero",p,[1],{opportunity_attack:"npc_blade"}))});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),advanced=require('./verify_advanced_grapple.cjs'),linked=require('./verify_linked_grapple.cjs'),evidence=require('./verify_advanced_evidence.cjs'),SP=require('./verify_spatial_primitives.cjs').createSpatial(),src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=spatialOverlay(src['engine.js'],core,early,combined,advanced,linked,evidence),E=loadSpatialEngine(overlay,SP),checks=spatialEngineChecks(E,SP,JSON.parse(src['catalog.json']),JSON.parse(src['scenarios.json']),core,early,advanced,linked),regression=core.runSources({...src,'engine.js':overlay});console.log(JSON.stringify({checks,regression},null,2));if(checks.some(t=>!t.pass)||regression.some(t=>t.exitCode!==0))process.exitCode=1;}
module.exports={spatialOverlay,loadSpatialEngine,attachScene,spatialEngineChecks};
