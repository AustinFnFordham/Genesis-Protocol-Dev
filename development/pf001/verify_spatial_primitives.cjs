// PF-001 opt-in spatial primitives. Design pilot only, no campaign authority.
function createSpatial(){
 const clone=x=>JSON.parse(JSON.stringify(x)),cell=p=>`${p.x},${p.y}`,int=Number.isSafeInteger,point=p=>p&&int(p.x)&&int(p.y),positive=n=>int(n)&&n>0;
 const fail=(code,detail=null)=>({ok:false,code,detail});
 const adjacent=(a,b)=>Math.max(Math.abs(a.x-b.x),Math.abs(a.y-b.y))===1;
 function footprint(a){let cells=[];for(let x=a.x;x<a.x+a.w;x++)for(let y=a.y;y<a.y+a.h;y++)cells.push({x,y});return cells}
 function distance(g,a,b){if(a===b)return 0;const A=g.actors[a],B=g.actors[b];if(!A||!B)throw Error("unknown spatial actor");return Math.min(...footprint(A).flatMap(p=>footprint(B).map(q=>5*Math.max(Math.abs(p.x-q.x),Math.abs(p.y-q.y)))))}
 function valid(g){
  if(!g||g.schema!=="pf001-spatial/1"||!positive(g.width)||!positive(g.height)||g.width>100||g.height>100||!g.actors||!g.terrain)return fail("BAD_SCENE");
  const used=new Set();for(const [id,a] of Object.entries(g.actors)){
   if(!point(a)||!positive(a.w)||!positive(a.h)||a.w>g.width||a.h>g.height||a.x<0||a.y<0||a.x+a.w>g.width||a.y+a.h>g.height||!int(a.speed)||a.speed<0||a.speed%5||!int(a.debt)||a.debt<0||a.debt%5||!int(a.reach)||a.reach<5||a.reach%5)return fail("BAD_ACTOR",id);
   for(const p of footprint(a)){const k=cell(p);if(g.terrain[k]==="wall"||used.has(k))return fail("OCCUPIED_OR_BLOCKED",id);used.add(k)}
  }
  for(const [k,v] of Object.entries(g.terrain)){const [x,y]=k.split(",").map(Number);if(!int(x)||!int(y)||cell({x,y})!==k||x<0||y<0||x>=g.width||y>=g.height||!["wall","difficult"].includes(v))return fail("BAD_TERRAIN",k)}
  return {ok:true}
 }
 function scene(width,height,actors,terrain={}){
  const g={schema:"pf001-spatial/1",width,height,terrain:clone(terrain),actors:Object.fromEntries(Object.entries(actors).map(([id,a])=>[id,{w:1,h:1,speed:30,debt:0,reach:5,...clone(a)}]))};const v=valid(g);if(!v.ok)throw Error(v.code+":"+v.detail);return g
 }
 function syncDistances(g){const out={},ids=Object.keys(g.actors).sort();for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++)out[`${ids[i]}|${ids[j]}`]=distance(g,ids[i],ids[j]);return out}
 function pathPlan(g,id,path,opts={}){
  const actor=g.actors[id];if(!actor||!Array.isArray(path)||!path.length||path.length>100||!path.every(point))return fail("BAD_PATH");
  const mode=opts.mode||"voluntary";if(!["voluntary","reaction","forced","controlled"].includes(mode))return fail("BAD_MODE");
  if(mode!=="forced"&&mode!=="controlled"&&(opts.immobile||actor.speed===0))return fail("IMMOBILE");
  if(mode==="reaction"&&path.length!==1)return fail("REACTION_DISTANCE");
  if(mode==="controlled"&&path.length!==1)return fail("CONTROL_DISTANCE");
  const dragged=opts.dragged||null;
  if(dragged&&(mode!=="voluntary"||dragged===id||!g.actors[dragged]||distance(g,id,dragged)>actor.reach))return fail("BAD_DRAG");
  let cur=clone(g),cost=0,discount=opts.dragDiscount||0;
  if(![0,5,10].includes(discount)||discount&&!dragged)return fail("BAD_DISCOUNT");
  const segments=[];for(const p of path){
   const prev=cur.actors[id];if(!adjacent(prev,p))return fail("NON_ADJACENT");
   const next=clone(cur),dx=p.x-prev.x,dy=p.y-prev.y;Object.assign(next.actors[id],{x:p.x,y:p.y});
   if(dragged){next.actors[dragged].x+=dx;next.actors[dragged].y+=dy;}
   if(dx&&dy){for(const [sx,sy] of [[dx,0],[0,dy]]){const mid=clone(cur);mid.actors[id].x+=sx;mid.actors[id].y+=sy;if(dragged){mid.actors[dragged].x+=sx;mid.actors[dragged].y+=sy;}if(!valid(mid).ok)return fail("CORNER_BLOCKED");}}
   const v=valid(next);if(!v.ok)return fail(v.code,v.detail);
   const terrainCost=footprint(next.actors[id]).some(c=>next.terrain[cell(c)]==="difficult")||dragged&&footprint(next.actors[dragged]).some(c=>next.terrain[cell(c)]==="difficult")?10:5;
   const base=mode==="forced"||mode==="controlled"?0:terrainCost;
   const extra=dragged?base:0,waive=Math.min(discount,extra);discount-=waive;
   const paid=base+extra-waive;cost+=paid;
   const exits=mode==="voluntary"||mode==="reaction"?Object.keys(cur.actors).filter(other=>other!==id&&other!==dragged&&distance(cur,id,other)<=cur.actors[other].reach&&distance(next,id,other)>cur.actors[other].reach&&!((opts.exempt||[]).includes(other))).sort():[];
   segments.push({from:{x:prev.x,y:prev.y},to:{x:p.x,y:p.y},cost:paid,exits,after:next});cur=next
  }
  if(mode==="voluntary"&&(!int(opts.budget)||opts.budget<cost))return fail("NO_MOVEMENT");
  if(mode==="reaction"&&(actor.debt+cost>actor.speed||opts.nextSpeed!==undefined&&actor.debt+cost>opts.nextSpeed))return fail("NO_DEBT_CAPACITY");
  if(mode==="controlled"&&(!opts.controller||!cur.actors[opts.controller]||distance(cur,id,opts.controller)>cur.actors[opts.controller].reach))return fail("CONTROL_REACH");
  if(mode==="reaction")cur.actors[id].debt+=cost;
  return {ok:true,cost,segments,after:cur}
 }
 function displacement(g,id,source,direction,feet){
  if(!g.actors[id]||!g.actors[source]||id===source||!["push","pull"].includes(direction)||!int(feet)||feet<=0||feet%5||feet>500)return fail("BAD_DISPLACEMENT");
  const a=g.actors[id],b=g.actors[source];
  // Single-cell cardinal or exact diagonal displacement only. Never guess arbitrary vector or multi-cell direction.
  if(a.w!==1||a.h!==1||b.w!==1||b.h!==1||a.x!==b.x&&a.y!==b.y&&Math.abs(a.x-b.x)!==Math.abs(a.y-b.y))return fail("AMBIGUOUS_DIRECTION");
  let dx=Math.sign(a.x-b.x),dy=Math.sign(a.y-b.y);if(direction==="pull"){dx=-dx;dy=-dy}
  let cur=clone(g),segments=[],stopped=null;for(let i=0;i<feet/5;i++){
   const p=cur.actors[id],v=pathPlan(cur,id,[{x:p.x+dx,y:p.y+dy}],{mode:"forced"});
   if(!v.ok){stopped=v.code;break}cur=v.after;segments.push(...v.segments)
  }
  return {ok:true,moved_ft:segments.length*5,stopped,after:cur,segments}
 }
 function startMovement(g,id,effectiveSpeed){
  if(!g.actors[id]||!int(effectiveSpeed)||effectiveSpeed<0||effectiveSpeed%5)throw Error("BAD_SPEED");
  const next=clone(g),a=next.actors[id],available=Math.max(0,effectiveSpeed-a.debt);a.debt=0;return {after:next,available}
 }
 function inspectHolds(g,actors){
  const breaks=[];for(const [id,a] of Object.entries(actors)){const target=a.conds?.grappling?.target;if(!target)continue;const b=actors[target];if(!b||a.down||b.down||a.sidearm?.held||b.conds?.grappled?.by!==id||!g.actors[id]||!g.actors[target]||distance(g,id,target)>g.actors[id].reach)breaks.push({holder:id,target})}return breaks
 }
 function transfer(g,actors,holder,target,receiver,consent,success){
  const a=actors[holder],b=actors[target],c=actors[receiver];
  if(!a||!b||!c||new Set([holder,target,receiver]).size!==3||a.side!==c.side||a.side===b.side||a.down||b.down||c.down||a.conds?.grappling?.target!==target||b.conds?.grappled?.by!==holder||c.conds?.grappling||c.conds?.grappled||c.sidearm?.held||!Number.isInteger(c.pf001_martial_bonus)||!(a.budget?.main>=1)||!(c.reaction_left>=1)||consent!==true||distance(g,holder,target)>g.actors[holder].reach||distance(g,holder,receiver)>5||distance(g,receiver,target)>g.actors[receiver].reach)return fail("HANDOFF_INELIGIBLE");
  const out=clone(actors);out[holder].budget.main--;out[receiver].reaction_left--;if(success===true){delete out[holder].conds.grappling;out[receiver].conds.grappling={target};out[target].conds.grappled={by:receiver};delete out[target].conds.pf001_control}return {ok:true,actors:out,success:success===true}
 }
 return {scene,valid,distance,syncDistances,pathPlan,displacement,startMovement,inspectHolds,transfer}
}

function spatialChecks(S){
 const tests=[],test=(name,f)=>{try{if(!f())throw Error("false");tests.push({name,pass:true})}catch(e){tests.push({name,pass:false,error:String(e)})}};
 const g=()=>S.scene(10,10,{a:{x:2,y:2},b:{x:3,y:2},c:{x:2,y:3},d:{x:6,y:2,w:2,h:2}},{"4,2":"wall","1,2":"difficult"});
 test("derived symmetric distances and footprint reach",()=>{let s=g();return S.distance(s,"a","b")===5&&S.distance(s,"b","a")===5&&S.distance(s,"b","d")===15&&S.syncDistances(s)["a|b"]===5});
 test("reject overlaps during scene initialization",()=>{try{S.scene(5,5,{a:{x:1,y:1},b:{x:1,y:1}});return false}catch(e){return true}});
 test("reject out of bounds and wall",()=>!S.pathPlan(g(),"b",[{x:4,y:2}],{budget:30}).ok);
 test("reject occupied space including large footprint",()=>!S.pathPlan(g(),"a",[{x:3,y:2}],{budget:30}).ok&&!S.pathPlan(g(),"d",[{x:5,y:2},{x:4,y:2}],{budget:30}).ok);
 test("diagonal costs five; teleport and corner-cut denied",()=>S.pathPlan(g(),"a",[{x:1,y:1}],{budget:30}).cost===5&&!S.pathPlan(g(),"a",[{x:0,y:2}],{budget:30}).ok&&!S.pathPlan(g(),"a",[{x:3,y:1}],{budget:30}).ok);
 test("difficult terrain doubles actual movement cost",()=>S.pathPlan(g(),"a",[{x:1,y:2}],{budget:10}).cost===10);
 test("budget failure leaves original untouched",()=>{let s=g(),old=JSON.stringify(s);return !S.pathPlan(s,"a",[{x:1,y:2}],{budget:5}).ok&&JSON.stringify(s)===old});
 test("withdrawal changes each distance according to geometry",()=>{let s=g(),v=S.pathPlan(s,"a",[{x:2,y:1}],{budget:30});return v.ok&&S.distance(v.after,"a","b")===5&&S.distance(v.after,"a","c")===10&&S.distance(v.after,"a","d")===20});
 test("real reach exits detected per segment",()=>S.pathPlan(g(),"a",[{x:1,y:1}],{budget:30}).segments[0].exits.join()==="b,c");
 test("reach stays engaged if moving from one cell to another within extended reach",()=>{let s=g();s.actors.b.reach=10;return !S.pathPlan(s,"a",[{x:1,y:1}],{budget:30}).segments[0].exits.includes("b")});
 test("reaction exemption is target specific",()=>S.pathPlan(g(),"a",[{x:1,y:1}],{mode:"reaction",exempt:["b"]}).segments[0].exits.join()==="c");
 test("reaction movement books next turn debt and not current budget",()=>{let s=g(),r=S.pathPlan(s,"a",[{x:1,y:2}],{mode:"reaction"});return r.ok&&r.cost===10&&r.after.actors.a.debt===10&&s.actors.a.debt===0});
 test("debt prevents oversubscription and zero-speed movement",()=>{let s=g();s.actors.a.debt=25;return !S.pathPlan(s,"a",[{x:1,y:2}],{mode:"reaction"}).ok&&!S.pathPlan(s,"a",[{x:2,y:1}],{mode:"reaction",immobile:true}).ok});
 test("debt consumed once at next start and clamps reduced speed",()=>{let s=g();s.actors.a.debt=10;let r=S.startMovement(s,"a",5);return r.available===0&&r.after.actors.a.debt===0&&S.startMovement(r.after,"a",30).available===30});
 test("drag preserves offset and charges both movement costs",()=>{let r=S.pathPlan(g(),"a",[{x:2,y:1}],{budget:30,dragged:"b"});return r.ok&&r.cost===10&&r.after.actors.b.x===3&&r.after.actors.b.y===1&&S.distance(r.after,"a","b")===5});
 test("drag discount cannot waive base cost",()=>{let r=S.pathPlan(g(),"a",[{x:2,y:1}],{budget:5,dragged:"b",dragDiscount:10});return r.ok&&r.cost===5});
 test("drag is all or nothing at blocked segment",()=>{let s=g();s.terrain["3,1"]="wall";return !S.pathPlan(s,"a",[{x:2,y:1}],{budget:30,dragged:"b"}).ok});
 test("forced displacement stops at obstruction, no OA or debt",()=>{let s=g(),r=S.displacement(s,"b","a","push",10);return r.ok&&r.moved_ft===0&&r.stopped==="OCCUPIED_OR_BLOCKED"&&r.after.actors.b.debt===0});
 test("forced pull stops before occupied source",()=>{let s=S.scene(10,10,{a:{x:1,y:1},b:{x:4,y:1}}),r=S.displacement(s,"b","a","pull",20);return r.moved_ft===10&&r.after.actors.b.x===2&&r.segments.every(e=>!e.exits.length)});
 test("unsupported diagonal direction refuses rather than guessing",()=>!S.displacement(g(),"d","a","push",10).ok);
 test("controlled reposition pivots within ordinary reach, refuses exit",()=>{let s=g();return S.pathPlan(s,"b",[{x:3,y:1}],{mode:"controlled",controller:"a"}).ok&&!S.pathPlan(s,"b",[{x:4,y:1}],{mode:"controlled",controller:"a"}).ok});
 test("controlled reposition works with larger reach without movement debt",()=>{let s=g();s.actors.a.reach=10;let r=S.pathPlan(s,"b",[{x:3,y:1}],{mode:"controlled",controller:"a"});return r.ok&&r.cost===0&&r.after.actors.b.debt===0&&r.segments[0].exits.length===0});
 function actors(){return {a:{side:"party",budget:{main:1},conds:{grappling:{target:"b"}}},b:{side:"enemy",conds:{grappled:{by:"a"},prone:{by:"a"},pf001_control:{by:"a",mode:"ground"}}},c:{side:"party",reaction_left:1,pf001_martial_bonus:5,conds:{}}}}
 function team(){return S.scene(6,6,{a:{x:1,y:1},b:{x:2,y:1},c:{x:2,y:2,reach:5}})}
 test("hold break derived from geometry after forced movement",()=>{let s=g(),a=actors();s.terrain={};let r=S.displacement(s,"b","a","push",5);return S.inspectHolds(r.after,a).some(x=>x.holder==="a"&&x.target==="b")});
 test("handoff supports adjacent three medium actors and requires consent",()=>{let s=team(),a=actors();return S.transfer(s,a,"a","b","c",true,true).ok&&!S.transfer(s,a,"a","b","c",false,true).ok});
 test("handoff atomic transfer preserves prone and clears old control",()=>{let s=team();s.actors.a.reach=10; // receiver adjacency requires a true cardinal adjacent cell; use larger target
 s=S.scene(7,7,{a:{x:1,y:1},b:{x:2,y:1,h:2},c:{x:1,y:2}});let a=actors(),r=S.transfer(s,a,"a","b","c",true,true);return r.ok&&r.actors.c.conds.grappling.target==="b"&&r.actors.b.conds.grappled.by==="c"&&!r.actors.b.conds.pf001_control&&!!r.actors.b.conds.prone&&r.actors.a.budget.main===0&&r.actors.c.reaction_left===0&&a.a.budget.main===1});
 test("failed handoff spends both budgets, retains original hold and control",()=>{let s=S.scene(7,7,{a:{x:1,y:1},b:{x:2,y:1,h:2},c:{x:1,y:2}}),r=S.transfer(s,actors(),"a","b","c",true,false);return r.ok&&r.actors.a.conds.grappling.target==="b"&&r.actors.b.conds.pf001_control.by==="a"&&r.actors.a.budget.main===0&&r.actors.c.reaction_left===0});
 test("handoff refuses missing reaction, skill or consent",()=>{let s=S.scene(7,7,{a:{x:1,y:1},b:{x:2,y:1,h:2},c:{x:1,y:2}}),a=actors();a.c.reaction_left=0;return !S.transfer(s,a,"a","b","c",true,true).ok});
 test("snapshot roundtrip deterministic",()=>{let s=g(),r=S.pathPlan(s,"a",[{x:2,y:1}],{mode:"reaction"});return JSON.stringify(r)===JSON.stringify(S.pathPlan(JSON.parse(JSON.stringify(s)),"a",[{x:2,y:1}],{mode:"reaction"}))});
 return tests
}
if(require.main===module){const r=spatialChecks(createSpatial());console.log(JSON.stringify(r,null,2));if(r.some(x=>!x.pass))process.exitCode=1;}
module.exports={createSpatial,spatialChecks};
