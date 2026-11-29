// PF-001 wall line-of-effect and scoped spatial projection. Not a visibility engine or production API.
function effectGeometry(SP){
 function cells(a){let out=[];for(let x=a.x;x<a.x+a.w;x++)for(let y=a.y;y<a.y+a.h;y++)out.push({x,y});return out}
 function ray(g,a,b){
  let x=a.x,y=a.y,dx=Math.abs(b.x-x),dy=Math.abs(b.y-y),sx=Math.sign(b.x-x),sy=Math.sign(b.y-y),ix=0,iy=0;
  const wall=(x,y)=>g.terrain[`${x},${y}`]==="wall";
  while(ix<dx||iy<dy){
   const cx=ix<dx?(2*ix+1)*dy:Infinity,cy=iy<dy?(2*iy+1)*dx:Infinity;
   if(cx===cy){if(wall(x+sx,y)||wall(x,y+sy))return false;x+=sx;y+=sy;ix++;iy++}
   else if(cx<cy){x+=sx;ix++}else{y+=sy;iy++}
   if(wall(x,y))return false;
  }
  return true
 }
 function lineOfEffect(g,a,b,maxFeet=Infinity){
  if(!g.actors[a]||!g.actors[b]||!SP.valid(g).ok)return false;
  return cells(g.actors[a]).some(p=>cells(g.actors[b]).some(q=>5*Math.max(Math.abs(p.x-q.x),Math.abs(p.y-q.y))<=maxFeet&&ray(g,p,q)));
 }
 return {...SP,lineOfEffect}
}

function wallOverlay(source,core,early,combined,advanced,linked,evidence,bridge,reactions){
 source=reactions.reactionOverlay(source,core,early,combined,advanced,linked,evidence,bridge);
 function rep(a,b){if(source.split(a).length!==2)throw Error("wall anchor "+a);source=source.replace(a,b)}
 rep('function distance(s, a, b) {','function spatialEffect(s,a,b,reach){return !s.spatial||SP.lineOfEffect(s.spatial,a,b,reach);}\n  function distance(s, a, b) {');
 rep('if (r.max_range_ft && d > r.max_range_ft)','if(s.spatial&&!(SP.lineOfEffect(proj.spatial,actorId,t,r.reach_ft||r.range_ft||r.max_range_ft||Infinity)))why.push({code:"LINE_OF_EFFECT_BLOCKED",text:"No authorized line of effect."});\n        if (r.max_range_ft && d > r.max_range_ft)');
 rep('if (r.reach_ft && distance(s, defenderId, ctx.attacker) > r.reach_ft) return false;','if (r.reach_ft && distance(s, defenderId, ctx.attacker) > r.reach_ft) return false;\n      if(s.spatial&&ctx.attacker&&r.reach_ft&&!spatialEffect(s,defenderId,ctx.attacker,r.reach_ft))return false;');
 rep('distance(s, defender, id) <= dp.resolution.redirect_range_ft;','distance(s, defender, id) <= dp.resolution.redirect_range_ft && spatialEffect(s,defender,id,dp.resolution.redirect_range_ft);');
 rep('distance(s, actorId, id) <= R.radius_ft;','distance(s, actorId, id) <= R.radius_ft && spatialEffect(s,actorId,id,R.radius_ft);');
 rep('distance(s,e,id)>reach||SP.distance(seg.after,e,id)<=reach','distance(s,e,id)>reach||!SP.lineOfEffect(s.spatial,e,id,reach)||SP.distance(seg.after,e,id)<=reach');
 rep('distance(s, id, g.target) > 5 ? "out_of_reach"','(distance(s, id, g.target) > 5 || !spatialEffect(s,id,g.target,5)) ? "out_of_reach"');
 // A drag or pivot that promises a preserved hold must preserve line of effect at every resulting step.
 rep('return SP.pathPlan(proj.spatial,id,step.path,','var route=SP.pathPlan(proj.spatial,id,step.path,');
 rep('dragDiscount:step.pf001Modifier==="pf001_controlled_drag"?(step.pf001Refinement==="pf001_ref_controlled_drag_r5"?10:5):0});','dragDiscount:step.pf001Modifier==="pf001_controlled_drag"?(step.pf001Refinement==="pf001_ref_controlled_drag_r5"?10:5):0});if(route.ok&&dragged&&route.segments.some(seg=>!SP.lineOfEffect(seg.after,id,dragged,5)))return {ok:false,code:"HOLD_PATH_BLOCKED"};return route;');
 rep('if(plan.ok)opts[pid+":"+dest.x+","+dest.y]','if(plan.ok&&(!superior||SP.lineOfEffect(plan.after,id,other,5)))opts[pid+":"+dest.x+","+dest.y]');
 rep('if(!next.ok)return false;','if(!next.ok||superior&&!SP.lineOfEffect(next.after,id,other,5))return false;');
 // Budget represents remaining allowance, while grappled is a separate mobility restriction.
 rep('a.conds.grappled||a.down?0:s.spatial.actors[a.id].speed','a.down?0:s.spatial.actors[a.id].speed');
 rep('if (pid === "grapple" || pid === "pf001_compound") proj.conds.grappling = { by: actorId, target: step.target };','if (pid === "grapple" || pid === "pf001_compound") proj.conds.grappling = { by: actorId, target: step.target };if(s.spatial&&pid==="escape_grapple"){delete proj.conds.grappled;delete proj.conds.pf001_control;}');
 return source
}

function visibleSpatial(E,s,viewer,knownCells){
 if(!s.spatial)return null;
 if(!Array.isArray(knownCells))throw Error("AUTHORIZED_CELL_SCOPE_REQUIRED");
 const v=E.playerProjection(s,viewer),g=s.spatial,known=new Set(knownCells.filter(p=>p&&Number.isInteger(p.x)&&Number.isInteger(p.y)&&p.x>=0&&p.y>=0&&p.x<g.width&&p.y<g.height).map(p=>`${p.x},${p.y}`));
 const actors=[];
 for(const id of Object.keys(v.actors)){const p=g.actors[id];if(!p)continue;const cells=[];for(let x=p.x;x<p.x+p.w;x++)for(let y=p.y;y<p.y+p.h;y++)if(id===viewer||known.has(`${x},${y}`))cells.push({x,y});if(cells.length)actors.push({id,name:v.actors[id].name,cells});}
 const terrain=[...known].sort().map(k=>{const [x,y]=k.split(",").map(Number);return {x,y,type:g.terrain[k]||"ordinary"}});
 return {schema:"pf001-visible-spatial/1",cell_ft:5,diagonal:"five_ft_no_corner_cut",actors,terrain,extent:null};
}

function wallChecks(E,SP,C,S,core,early,advanced,linked,bridge,reactions){
 const out=[],copy=x=>JSON.parse(JSON.stringify(x)),test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(terrain={},a={x:2,y:2},b={x:3,y:2}){let s=E.newState(reactions.reactionCatalog(copy(C),core,early,advanced,linked),copy(S),"duelist",{seed:7,atomic:true});s=bridge.attachScene(E,SP,s,SP.scene(10,10,{aero:a,ilsa:b},terrain));s.actors.aero.pf001_martial_bonus=5;s.actors.ilsa.controller="player";return s}
 function play(s,plan,values=[]){let choices={};for(let i=0;i<80;i++){let r=E.resolveTurn(s,"aero",plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({...d,value:values[d.seq]??1})));continue}if(r.paused){choices[r.paused.key]=null;continue}return r}throw Error("limit")}
 test("cardinal and diagonal wall ray blocks symmetrically",()=>{let g=SP.scene(10,10,{a:{x:1,y:1},b:{x:4,y:1},c:{x:3,y:3}},{"2,1":"wall"});return !SP.lineOfEffect(g,"a","b")&&!SP.lineOfEffect(g,"b","a")&&!SP.lineOfEffect(g,"a","c")});
 test("open diagonal line is allowed, difficult terrain not a wall",()=>{let g=SP.scene(10,10,{a:{x:1,y:1},b:{x:3,y:3}},{"2,2":"difficult"});return SP.lineOfEffect(g,"a","b")&&!SP.lineOfEffect(g,"a","b",5)});
 test("large footprint permits only an actual in-range unblocked cell pair",()=>{let g=SP.scene(10,10,{a:{x:1,y:1},b:{x:3,y:1,h:2}},{"2,1":"wall"});return !SP.lineOfEffect(g,"a","b",5)&&!SP.lineOfEffect(g,"a","b",10)});
 test("wall blocks adjacent diagonal melee before dice",()=>{let s=fresh({"3,2":"wall"},{x:2,y:2},{x:3,y:3}),r=E.resolveTurn(s,"aero",[{pid:"saber_strike",target:"ilsa"}],{});return !!r.refused&&r.refused.steps[0].reasons.some(x=>x.code==="LINE_OF_EFFECT_BLOCKED")});
 test("wall blocks ranged attack despite legal range",()=>{let s=fresh({"3,2":"wall"},{x:2,y:2},{x:4,y:2});s.actors.aero.sidearm.held=true;return !E.validatePlan(s,"aero",[{pid:"blaster_shot",target:"ilsa"}]).legal});
 test("Burst excludes wall-blocked target but includes open target",()=>{let s=fresh({"3,2":"wall"},{x:2,y:2},{x:3,y:3}),r=play(s,[{pid:"burst"}]);let open=play(fresh({}, {x:2,y:2},{x:3,y:3}),[{pid:"burst"}],[1,4]);return r.receipts.length===0&&open.receipts.some(x=>x.actor==="ilsa"&&x.kind==="save")});
 test("wall breaks invalid reciprocal hold before next turn",()=>{let s=fresh({"3,2":"wall"},{x:2,y:2},{x:3,y:3});s.actors.aero.conds.grappling={target:"ilsa"};s.actors.ilsa.conds.grappled={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};let n=E.endTurn(s);return !n.actors.ilsa.conds.grappled&&!n.actors.ilsa.conds.pf001_control});
 test("visible spatial projection with explicit cell scope conceals hidden actor and unknown wall",()=>{let s=fresh({"5,5":"wall"});s.actors.ilsa.conds.hidden=true;let v=visibleSpatial(E,s,"aero",[{x:2,y:2},{x:3,y:2}]);return !JSON.stringify(v).includes("ilsa")&&!v.terrain.some(x=>x.x===5&&x.y===5)&&v.extent===null});
 test("visible actor outside approved cell scope does not reveal coordinates",()=>{let s=fresh(),v=visibleSpatial(E,s,"aero",[{x:2,y:2}]);return v.actors.length===1&&v.actors[0].id==="aero"});
 test("projection requires explicit authorized cell scope",()=>{try{visibleSpatial(E,fresh(),"aero",null);return false}catch(e){return true}});
 test("drag path that would cross a wall between holder and target is rejected",()=>{let s=fresh({"2,4":"wall"},{x:2,y:2},{x:3,y:3});s.actors.aero.conds.grappling={target:"ilsa"};s.actors.ilsa.conds.grappled={by:"aero"};return E.validatePlan(s,"aero",[{pid:"move",dest:"path",path:[{x:2,y:3}],drag:true}]).steps[0].reasons.some(x=>x.code==="HOLD_PATH_BLOCKED")});
 test("Superior Control excludes pivots that would break the hold",()=>{let s=fresh({"2,1":"wall"});s.actors.aero.conds.grappling={target:"ilsa"};s.actors.ilsa.conds.grappled={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"restraint"};for(const p of ["pf001_superior_control","pf001_restraint"]){s.actors.aero.profiles.push(p);s.actors.aero.resources[p]={max:1,current:1,recovery:"short_rest"}}s=E.endTurn(s);let plan=[{pid:"escape_grapple"}],r=E.resolveTurn(s,"ilsa",plan,{});while(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({...d,value:d.seq===0?1:20})));r=E.resolveTurn(s,"ilsa",plan,{})}return r.paused?.kind==="pf001_spatial_retention"&&!r.paused.options.includes("pf001_superior_control:3,1")&&r.paused.options.length>0});
 test("escape unlocks remaining movement; failed escape cannot move",()=>{let s=fresh();s.actors.ilsa.conds.grappling={target:"aero"};s.actors.aero.conds.grappled={by:"ilsa"};s.actors.ilsa.pf001_martial_bonus=2;s.spatial.actors.aero.debt=5;s=E.endTurn(E.endTurn(s));const plan=[{pid:"escape_grapple"},{pid:"move",dest:"path",path:[{x:1,y:2}]}];let good=play(s,plan,[20,1]),bad=play(s,plan,[1,20]);return s.actors.aero.budget.movement_ft===25&&good.state.spatial.actors.aero.x===1&&good.state.actors.aero.budget.movement_ft===20&&bad.state.spatial.actors.aero.x===2&&bad.state.actors.aero.budget.movement_ft===25&&bad.log.some(x=>x.refused)});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),advanced=require('./verify_advanced_grapple.cjs'),linked=require('./verify_linked_grapple.cjs'),evidence=require('./verify_advanced_evidence.cjs'),bridge=require('./verify_spatial_engine.cjs'),reactions=require('./verify_spatial_reactions.cjs'),SP=effectGeometry(require('./verify_spatial_primitives.cjs').createSpatial()),src={};for(const n of ["engine.js","catalog.json","scenarios.json","test_engine.cjs","test_cc004.cjs","test_cc005b.cjs","test_cc007.cjs","predict.js","soul.js","campaign_overlay.js"])src[n]=fs.readFileSync(path.join(__dirname,'../combat_slice',n),'utf8');src['jedi_fundamentals.json']=fs.readFileSync(path.join(__dirname,'../../campaigns/starwars_litrpg/creator/jedi_fundamentals.json'),'utf8');const overlay=wallOverlay(src['engine.js'],core,early,combined,advanced,linked,evidence,bridge,reactions),E=bridge.loadSpatialEngine(overlay,SP),C=JSON.parse(src['catalog.json']),S=JSON.parse(src['scenarios.json']);const checks=wallChecks(E,SP,C,S,core,early,advanced,linked,bridge,reactions),prior=bridge.spatialEngineChecks(E,SP,C,S,core,early,advanced,linked),react=reactions.reactionChecks(E,SP,C,S,core,early,advanced,linked,bridge),regression=core.runSources({...src,'engine.js':overlay});console.log(JSON.stringify({checks,prior,react,regression},null,2));if([...checks,...prior,...react].some(t=>!t.pass)||regression.some(t=>t.exitCode!==0))process.exitCode=1;}
module.exports={effectGeometry,wallOverlay,visibleSpatial,wallChecks};
