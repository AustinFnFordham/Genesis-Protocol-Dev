// PF-001 spatially gated grappling reactions; isolated engine overlay.
function reactionOverlay(source,core,early,combined,advanced,linked,evidence,bridge){
 source=bridge.spatialOverlay(source,core,early,combined,advanced,linked,evidence);
 function rep(a,b){if(source.split(a).length!==2)throw Error("spatial reaction anchor: "+a);source=source.replace(a,b)}
 const begin=source.indexOf("      var candidates=enemiesOf(s,id)"),end=source.indexOf("      // Revalidate actual geometry",begin);
 if(begin<0||end<begin)throw Error("OA block not found");
 const block=source.slice(begin,end),helper=block.replace("e!==dragged&&visibleTo(s,e,id)","e!==dragged&&!exempt.includes(e)&&visibleTo(s,e,id)").replace("a.budget.movement_ft+=plan.cost-paid;recordDrag();return true;","return false;");
 if(helper===block||helper.includes("recordDrag"))throw Error("OA extraction failed");
 rep(block,"      if(!spatialOA(s,ctrl,id,seg,dragged,[])){a.budget.movement_ft+=plan.cost-paid;recordDrag();return true;}\n");
 rep("  function spatialDoMove(s,ctrl,id,step){",`  function spatialOA(s,ctrl,id,seg,dragged,exempt){var a=s.actors[id];
${helper}
    return true;
  }
  function pf001SpatialChoices(s,ctrl,id,other,kind){
    var a=s.actors[id];if(!s.spatial||!a||a.down||a.reaction_left<1)return false;
    var superior=kind==="pf001_spatial_retention",released=kind==="pf001_spatial_release",mover=superior?other:id,ma=s.actors[mover];
    if(!ma||ma.down)return false;
    if(superior){
      if(a.conds.grappling?.target!==other||ma.conds.grappled?.by!==id||ma.conds.pf001_control?.by!==id||!a.profiles.includes(ma.conds.pf001_control.mode==="ground"?"pf001_ground":"pf001_restraint"))return false;
    }else if(a.conds.grappled||a.conds.grappling||a.conds.prone)return false;
    var ids=superior?["pf001_superior_control"]:released?["pf001_clear_space","pf001_disengaging_release"]:["pf001_fluid_escape"],opts={},p=s.spatial.actors[mover];
    for(var pid of ids){
      var resource=pid==="pf001_disengaging_release"?"pf001_clear_space":pid;
      if(!a.profiles.includes(pid)||!a.profiles.includes(resource)||!((a.resources[resource]||{}).current>0))continue;
      for(var dx=-1;dx<=1;dx++)for(var dy=-1;dy<=1;dy++){
        if(!dx&&!dy)continue;var dest={x:p.x+dx,y:p.y+dy},exempt=pid==="pf001_fluid_escape"||pid==="pf001_disengaging_release"?[other]:[];
        var plan=SP.pathPlan(s.spatial,mover,[dest],{mode:superior?"controlled":"reaction",controller:superior?id:null,immobile:!!ma.conds.grappled&&!superior,exempt:exempt});
        if(plan.ok)opts[pid+":"+dest.x+","+dest.y]={pid,resource,dest,exempt,plan};
      }
    }
    var keys=Object.keys(opts).sort();if(!keys.length)return false;
    var chosen=decide(s,ctrl,id,kind,keys,{attacker:other,defender:id,depth:1});
    if(!chosen)return false;var o=opts[chosen];if(!o)throw Error("SPATIAL_CHOICE_NOT_OFFERED");
    a.reaction_left--;a.resources[o.resource].current--;
    if(!superior&&!spatialOA(s,ctrl,mover,o.plan.segments[0],null,o.exempt)){
      log(s,id,"Reaction movement interrupted.",{ev:"pf001_spatial_reaction",actor:id,target:other,pid:o.pid,moved_ft:0,pf001_step:s._step});
      return false;
    }
    var next=SP.pathPlan(s.spatial,mover,[o.dest],{mode:superior?"controlled":"reaction",controller:superior?id:null,immobile:!!ma.conds.grappled&&!superior,exempt:o.exempt});
    if(!next.ok)return false;
    s.spatial=next.after;s.dist=SP.syncDistances(s.spatial);
    log(s,id,"Spatial reaction resolves.",{ev:"pf001_spatial_reaction",actor:id,target:other,mover,pid:o.pid,moved_ft:5,debt:superior?0:next.cost,pf001_step:s._step});
    checkGrapples(s);pf001Cleanup(s);
    Object.keys(s.actors).forEach(function(t){var f=s.actors[t].conds.feinted;if(f&&distance(s,f.by,t)>5)delete s.actors[t].conds.feinted;});
    return true;
  }
  function spatialDoMove(s,ctrl,id,step){`);
 rep('pf001_refinement:step.pf001Refinement||null }); return true; }','pf001_refinement:step.pf001Refinement||null }); if(s.spatial){pf001Cleanup(s);pf001SpatialChoices(s,ctrl,actorId,hg,"pf001_spatial_release");} return true; }');
 rep('pf001Counter(s,ctrl,actorId,gid,"pf001_flow_reversal","pf001_after_escape"); }','pf001Counter(s,ctrl,actorId,gid,"pf001_flow_reversal","pf001_after_escape"); if(s.spatial)pf001SpatialChoices(s,ctrl,actorId,gid,"pf001_spatial_escape"); } else if(s.spatial)pf001SpatialChoices(s,ctrl,gid,actorId,"pf001_spatial_retention");');
 return source
}

function reactionCatalog(c,core,early,advanced,linked){
 c=linked.linkedCatalog(c,core,early,advanced);
 for(const [id,name,trigger] of [["pf001_superior_control","Superior Control","pf001_spatial_retention"],["pf001_clear_space","Clear Space","pf001_spatial_release"],["pf001_disengaging_release","Disengaging Release","pf001_spatial_release"],["pf001_fluid_escape","Fluid Escape","pf001_spatial_escape"]])c.profiles[id]={name,status:"sandbox_proposal",source:"PF-001 spatial reaction fixture",cost:{reaction:1},trigger,requires:{},pf001:{rest:id!=="pf001_disengaging_release",spatial:true,shared_use:id==="pf001_disengaging_release"?"pf001_clear_space":id}};
 return c
}

function reactionChecks(E,SP,C,S,core,early,advanced,linked,bridge){
 const out=[],copy=x=>JSON.parse(JSON.stringify(x)),test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(third=false){let s=E.newState(reactionCatalog(copy(C),core,early,advanced,linked),copy(S),"duelist",{seed:7,atomic:true});s.actors.aero.pf001_martial_bonus=5;s.actors.ilsa.pf001_martial_bonus=2;s.actors.ilsa.controller="player";
 let positions={aero:{x:2,y:2},ilsa:{x:3,y:2}};
 if(third){s.actors.foe=copy(s.actors.ilsa);s.actors.foe.id="foe";s.actors.foe.name="Third foe";s.order.push("foe");positions.foe={x:3,y:3};}
 s=bridge.attachScene(E,SP,s,SP.scene(10,10,positions));for(const id of ["aero","ilsa"])for(const p of ["pf001_superior_control","pf001_clear_space","pf001_disengaging_release","pf001_fluid_escape","pf001_ground","pf001_restraint","pf001_flow_reversal"]){let a=s.actors[id];a.profiles.push(p);if(p!=="pf001_disengaging_release")a.resources[p]={max:1,current:1,recovery:"short_rest"}}
 return s}
 function held(by="aero",control=false,third=false){let s=fresh(third),t=by==="aero"?"ilsa":"aero";s.actors[by].conds.grappling={target:t};s.actors[t].conds.grappled={by};if(control){s.actors[t].conds.prone={by};s.actors[t].conds.pf001_control={by,mode:"ground"}}return s}
 function play(s,who,plan,values=[],pick={}){let choices={},prompts=[];for(let i=0;i<100;i++){let r=E.resolveTurn(s,who,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:values[d.seq]??1})));continue}if(r.paused){prompts.push(r.paused);let val=pick[r.paused.kind];choices[r.paused.key]=typeof val==="function"?val(r.paused):val??null;continue}return {...r,prompts}}throw Error("resolution limit")}
 test("Superior Control offers actual in-reach target pivot after failed escape",()=>{let r=play(E.endTurn(held("aero",true)),"ilsa",[{pid:"escape_grapple"}],[1,20],{pf001_spatial_retention:"pf001_superior_control:3,1"});return r.state.spatial.actors.ilsa.y===1&&r.state.actors.ilsa.conds.pf001_control.by==="aero"&&r.state.actors.aero.reaction_left===0&&r.state.actors.aero.resources.pf001_superior_control.current===0&&r.state.spatial.actors.ilsa.debt===0&&r.prompts.every(p=>p.kind!=="opportunity_attack")});
 test("Superior Control absent on ordinary hold without control",()=>{let r=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[1,20]);return r.prompts.every(p=>p.kind!=="pf001_spatial_retention")});
 test("Superior Control absent after successful escape",()=>{let r=play(E.endTurn(held("aero",true)),"ilsa",[{pid:"escape_grapple"}],[20,1]);return r.prompts.every(p=>p.kind!=="pf001_spatial_retention")});
 test("Clear Space after release spends reaction, SR use and books 5ft debt",()=>{let r=play(held(),"aero",[{pid:"release_grapple"}],[],{pf001_spatial_release:"pf001_clear_space:1,2"});return r.state.spatial.actors.aero.x===1&&r.state.spatial.actors.aero.debt===5&&r.state.actors.aero.budget.movement_ft===30&&r.state.actors.aero.reaction_left===0&&r.state.actors.aero.resources.pf001_clear_space.current===0&&r.prompts.some(p=>p.kind==="opportunity_attack")});
 test("Disengaging Release uses same cooldown and exempts released enemy only",()=>{let r=play(held("aero",false,true),"aero",[{pid:"release_grapple"}],[],{pf001_spatial_release:"pf001_disengaging_release:1,2"});let p=r.prompts.filter(p=>p.kind==="opportunity_attack");return p.length===1&&p[0].actor==="foe"&&r.state.actors.aero.resources.pf001_clear_space.current===0&&r.state.spatial.actors.aero.debt===5});
 test("Clear Space interrupted by downing OA consumes activation but no movement/debt",()=>{let s=held();s.actors.aero.hp=1;let r=play(s,"aero",[{pid:"release_grapple"}],[20,8,8],{pf001_spatial_release:"pf001_clear_space:1,2",opportunity_attack:"npc_blade"});return r.state.actors.aero.down&&r.state.spatial.actors.aero.x===2&&r.state.spatial.actors.aero.debt===0&&r.state.actors.aero.resources.pf001_clear_space.current===0&&!r.state.actors.ilsa.conds.grappled});
 test("Fluid Escape exempts former holder only, not third foe",()=>{let r=play(held("ilsa",false,true),"aero",[{pid:"escape_grapple"}],[20,1],{pf001_spatial_escape:"pf001_fluid_escape:1,2"});let p=r.prompts.filter(p=>p.kind==="opportunity_attack");return p.length===1&&p[0].actor==="foe"&&r.state.spatial.actors.aero.debt===5&&!r.state.actors.aero.conds.grappled});
 test("Flow Reversal and Fluid Escape compete for same reaction",()=>{let r=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,20,1],{pf001_after_escape:"pf001_flow_reversal"});return r.state.actors.aero.reaction_left===0&&r.prompts.every(p=>p.kind!=="pf001_spatial_escape")&&r.state.actors.aero.resources.pf001_fluid_escape.current===1});
 test("unavailable debt capacity prevents release movement prompt",()=>{let s=held();s.spatial.actors.aero.debt=30;return play(s,"aero",[{pid:"release_grapple"}]).prompts.every(p=>p.kind!=="pf001_spatial_release")});
 test("declined release reaction spends neither reaction nor use",()=>{let r=play(held(),"aero",[{pid:"release_grapple"}]);return r.state.actors.aero.reaction_left===1&&r.state.actors.aero.resources.pf001_clear_space.current===1&&r.state.spatial.actors.aero.debt===0});
 test("spatial reaction cannot be submitted as ordinary action",()=>!E.validatePlan(held(),"aero",[{pid:"pf001_clear_space"}]).legal);
 test("repeat pending spatial prompt retains exact accepted tape and option IDs",()=>{let s=held("ilsa"),p=[{pid:"escape_grapple"}],r=E.resolveTurn(s,"aero",p,{});while(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({...d,value:d.seq===0?20:1})));r=E.resolveTurn(s,"aero",p,{})}let choices={[r.paused.key]:null},a=E.resolveTurn(s,"aero",p,choices),b=E.resolveTurn(copy(s),"aero",p,choices);return a.paused?.kind==="pf001_spatial_escape"&&JSON.stringify(a)===JSON.stringify(b)});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),advanced=require('./verify_advanced_grapple.cjs'),linked=require('./verify_linked_grapple.cjs'),evidence=require('./verify_advanced_evidence.cjs'),bridge=require('./verify_spatial_engine.cjs'),SP=require('./verify_spatial_primitives.cjs').createSpatial(),src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=reactionOverlay(src['engine.js'],core,early,combined,advanced,linked,evidence,bridge),E=bridge.loadSpatialEngine(overlay,SP),C=JSON.parse(src['catalog.json']),S=JSON.parse(src['scenarios.json']),checks=reactionChecks(E,SP,C,S,core,early,advanced,linked,bridge),old=bridge.spatialEngineChecks(E,SP,C,S,core,early,advanced,linked),regression=core.runSources({...src,'engine.js':overlay});console.log(JSON.stringify({checks,old,regression},null,2));if([...checks,...old].some(t=>!t.pass)||regression.some(t=>t.exitCode!==0))process.exitCode=1;}
module.exports={reactionOverlay,reactionCatalog,reactionChecks};
