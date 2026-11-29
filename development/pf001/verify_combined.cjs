// PF-001 combined fixture adapter, player-safe state map, and seeded scenario sensitivity.
function combinedOverlay(source,core,early){
 source=early.earlyOverlay(source,core);
 function rep(a,b){if(source.split(a).length!==2)throw Error("combined anchor mismatch");source=source.replace(a,b)}
 rep('{ ev: "drag", actor: actorId, target: dragged }','{ ev: "drag", actor: actorId, target: dragged, pid:"move", pf001_step:s._step, pf001_modifier:step.pf001Modifier||null }');
 rep('{ ev: "release", actor: actorId, target: hg, why: "released" }','{ ev: "release", actor: actorId, target: hg, why: "released", pid:"release_grapple", pf001_step:s._step }');
 return source
}

function adaptCombined(A,envelope){
 if(!envelope||envelope.kind!=="pf001_verified_fixture"||!envelope.complete||!envelope.committed||!envelope.verified||!envelope.turnId||!Array.isArray(envelope.receipts)||!Array.isArray(envelope.log))return [];
 const receipts=new Map();for(const r of envelope.receipts){if(!r.receipt||receipts.has(r.receipt))return [];receipts.set(r.receipt,r)}
 const allowed=new Set(["grapple","escape_grapple","pf001_shove","pf001_throw","pf001_ground","pf001_restraint","pf001_transition","pf001_compound","pf001_flow_reversal","pf001_counterhold"]);
 const extraMap={"Balance Break":"pf001_balance_break","Grip Break":"pf001_grip_break","Secure Grip":"pf001_secure_grip"};
 const seen=new Set(),out=[];
 function emit(res,actor,pid,role,success,technique){
  const p=envelope.evidence?.[res]?.[actor];if(!p||!["routine","meaningful","challenging"].includes(p.classification)||typeof p.context!=="string"||!p.context)return;
  if(role==="defender"&&p.retention!==true)return;
  if((pid==="move"||pid==="release_grapple")&&p.classification==="routine"&&!p.structuredPractice)return;
  const k=A.canonical([actor,res]);if(seen.has(k))return;seen.add(k);
  out.push({resolution:res,actor,owner:"grappling",pid,role,success,classification:p.classification,context:p.context,technique,source:"pf001_verified_fixture"});
 }
 for(const l of envelope.log){
  if(l.ev==="contest"&&allowed.has(l.pid)&&typeof l.receipt==="string"&&l.actor&&l.target&&l.actor!==l.target){
   const ids=l.receipt.split(",");if(ids.length!==2||ids[0]===ids[1])continue;
   const a=receipts.get(ids[0]),b=receipts.get(ids[1]);if(!a||!b||a.actor!==l.actor||b.actor!==l.target||a.total!==l.a||b.total!==l.t||l.win!==(l.a>l.t)||a.authority!=="atomic"||b.authority!=="atomic")continue;
   const res=A.canonical([envelope.turnId,...ids]),mods=(r)=>{const arr=(r.extra||[]).filter(x=>Object.hasOwn(extraMap,x.label));if(arr.length!==1||!Number.isInteger(arr[0].value)||arr[0].value<1||arr[0].value>4)return null;return extraMap[arr[0].label]};
   const am=mods(a);if((am==="pf001_balance_break"&&l.pid!=="pf001_shove")||(am==="pf001_grip_break"&&l.pid!=="escape_grapple")||am==="pf001_secure_grip")continue;
   emit(res,l.actor,l.pid,"initiator",l.win,am||(l.pid.startsWith("pf001_")&&l.pid!=="pf001_shove"?l.pid:null));
   if(l.pid==="escape_grapple"){let bm=mods(b);emit(res,l.target,l.pid,"defender",!l.win,bm==="pf001_secure_grip"?bm:null)}
  }else if((l.ev==="drag"&&l.pid==="move"||l.ev==="release"&&l.why==="released"&&l.pid==="release_grapple")&&Number.isInteger(l.pf001_step)&&l.pf001_step>=0&&l.actor&&l.target&&l.actor!==l.target){
   const res=A.canonical([envelope.turnId,"step",l.pf001_step]);
   emit(res,l.actor,l.pid,"initiator",true,l.ev==="drag"&&l.pf001_modifier==="pf001_controlled_drag"?"pf001_controlled_drag":null);
  }
 }
 return out
}

function playerStateMap(E,s,viewer){
 const v=E.playerProjection(s,viewer),nodes=[],relations=[];
 for(const [id,p] of Object.entries(v.actors)){
  const a=s.actors[id],c=a.conds.pf001_control,g=a.conds.grappled;
  nodes.push({id,name:p.name,posture:a.down?"down":a.conds.prone?"prone":"standing",hold:g?"held":a.conds.grappling?"holding":"free",control:c&&g&&c.by===g.by&&(c.mode!=="ground"||a.conds.prone)?c.mode:null,budget:p.budget,reaction:p.reaction_left});
  if(g&&Object.hasOwn(v.actors,g.by)&&s.actors[g.by]?.conds.grappling?.target===id)relations.push({from:g.by,to:id,type:"hold"});
  if(c&&g&&c.by===g.by&&Object.hasOwn(v.actors,c.by)&&s.actors[c.by]?.conds.grappling?.target===id&&(c.mode!=="ground"||a.conds.prone))relations.push({from:c.by,to:id,type:c.mode});
 }
 return {canonical:false,round:v.round,current:v.current&&Object.hasOwn(v.actors,v.current)?v.current:null,viewer,nodes,relations}
}

function fixture(E,C,S,core,early,sc="duelist",seed=7,atomic=true,learn=true){
 const copy=x=>JSON.parse(JSON.stringify(x));let s=E.newState(early.earlyCatalog(copy(C),core),copy(S),sc,{seed,atomic});let A=s.actors.aero;A.pf001_martial_bonus=5;
 if(learn)for(const id of Object.keys(s.catalog.profiles).filter(x=>x.startsWith("pf001_"))){A.profiles.push(id);if(s.catalog.profiles[id].pf001.rest)A.resources[id]={max:1,current:1,recovery:"short_rest"}}
 return s
}

function combinedChecks(src,core,early,progress,offers){
 const E=core.loadEngine(combinedOverlay(src.engine,core,early)),C=JSON.parse(src.catalog),S=JSON.parse(src.scenarios),idx=JSON.parse(src.index),out=[],copy=x=>JSON.parse(JSON.stringify(x));
 const test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 // Adapter tests do not hash or award; canonicalization is identical for these arrays.
 const A=progress.grapplingAuthority(()=>{throw Error("hash not used in adapter checks")});
 function fresh(){let s=fixture(E,C,S,core,early);s.dist["aero|ilsa"]=5;return s}
 function held(by="aero"){let s=fresh(),t=by==="aero"?"ilsa":"aero";s.actors[by].conds.grappling={target:t};s.actors[t].conds.grappled={by};s.actors.ilsa.pf001_martial_bonus=2;return s}
 function play(s,who,plan,values=[],choicesByKind={}){const choices={};for(let i=0;i<50;i++){let r=E.resolveTurn(s,who,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:values[d.seq]??1})));continue}if(r.paused){choices[r.paused.key]=choicesByKind[r.paused.kind]??null;continue}return r}throw Error("resolution limit")}
 function envelope(r,turnId="t1",classification="meaningful"){let evidence={};for(const l of r.log){if(l.ev==="contest"){let k=A.canonical([turnId,...l.receipt.split(",")]);evidence[k]={[l.actor]:{classification,context:"encounter1"},[l.target]:{classification,context:"encounter1",retention:true}}}else if(Number.isInteger(l.pf001_step)){let k=A.canonical([turnId,"step",l.pf001_step]);evidence[k]={[l.actor]:{classification,context:"encounter1"}}}}return {kind:"pf001_verified_fixture",complete:true,committed:true,verified:true,turnId,log:r.log,receipts:r.receipts,evidence}}
 const reversal=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,20,1],{pf001_after_escape:"pf001_flow_reversal"});
 test("escape and actual reaction are distinct accepted resolutions",()=>{let a=adaptCombined(A,envelope(reversal));return a.filter(x=>x.actor==="aero").length===2&&a.some(x=>x.technique==="pf001_flow_reversal")});
 test("automatic release after escape earns no second standalone award",()=>adaptCombined(A,envelope(reversal)).every(e=>e.pid!=="release_grapple"));
 const grip=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[10,8,4],{pf001_retention_modifier:"pf001_secure_grip"});
 test("Secure Grip credits actual holder only once, practice from accepted bonus",()=>{let a=adaptCombined(A,envelope(grip));return a.filter(x=>x.actor==="aero").length===1&&a.find(x=>x.actor==="aero")?.technique==="pf001_secure_grip"});
 const drag=play(held(),"aero",[{pid:"move",dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag"}]);
 test("meaningful verified drag credits stable step identity",()=>adaptCombined(A,envelope(drag)).some(e=>e.technique==="pf001_controlled_drag"));
 test("routine unstructured drag does not grant XP",()=>adaptCombined(A,envelope(drag,"t2","routine")).length===0);
 const rel=play(held(),"aero",[{pid:"release_grapple"}]);
 test("meaningful voluntary release is distinct, routine release excluded",()=>adaptCombined(A,envelope(rel)).length===1&&adaptCombined(A,envelope(rel,"t2","routine")).length===0);
 test("duplicated drag log row still awards once",()=>{let x=envelope(drag);x.log=[...x.log,...x.log];return adaptCombined(A,x).length===1});
 test("noncomplete turn cannot route early evidence",()=>adaptCombined(A,{...envelope(reversal),complete:false}).length===0);
 test("duplicate receipt identity fails closed",()=>{let x=envelope(reversal);x.receipts=[...x.receipts,x.receipts[0]];return adaptCombined(A,x).length===0});
 test("state map shows legal hold and dependent control, no enemy budget",()=>{let s=held();s.actors.ilsa.conds.prone={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"ground"};let m=playerStateMap(E,s,"aero");return m.relations.length===2&&m.nodes.find(n=>n.id==="ilsa")?.budget===null&&m.nodes.find(n=>n.id==="ilsa")?.control==="ground"});
 test("state map does not identify hidden actor or hidden relation endpoint",()=>{let s=held();s.actors.ilsa.conds.hidden=true;let m=playerStateMap(E,s,"aero");return !JSON.stringify(m).includes("ilsa")&&m.relations.length===0});
 test("state map after release retains prone but no relation",()=>{let s=held();s.actors.ilsa.conds.prone={by:"aero"};s.actors.ilsa.conds.pf001_control={by:"aero",mode:"ground"};s=play(s,"aero",[{pid:"release_grapple"}]).state;let m=playerStateMap(E,s,"aero");return m.relations.length===0&&m.nodes.find(n=>n.id==="ilsa")?.posture==="prone"});
 const O=offers.buildOfferPilot(idx),ids=["secure_grip","balance_break","controlled_drag"].map(x=>"candidate.maneuver."+x),proof={allowed:ids,baseEvidence:ids,techniqueRanks:{},laneUnits:{},matchingAliases:[],externalAuthorized:[],preference:{}};
 test("all three tested R3 fixture mechanics form a real candidate pool",()=>O.offer(O.advance(O.newState(),3),3,proof,1).offer.choices.length===3);
 test("one blocked source rule reduces R3 offer to two",()=>{let p={...proof,allowed:ids.filter(x=>!x.endsWith("balance_break"))};return O.offer(O.advance(O.newState(),3),3,p,1).offer.choices.length===2});
 return out
}

function simulate(src,core,early){
 const E=core.loadEngine(combinedOverlay(src.engine,core,early)),C=JSON.parse(src.catalog),S=JSON.parse(src.scenarios),copy=x=>JSON.parse(JSON.stringify(x));
 const policies=["base_hold","specialist_no_rest","specialist_short_rest"],count=40,maxRounds=6,out=[];
 function choosePlayer(s,foe,specialist){
  const a=s.actors.aero,t=s.actors[foe],p=[];
  if(a.conds.grappled){p.push({pid:"escape_grapple",...(specialist&&a.resources.pf001_grip_break?.current?{pf001Modifier:"pf001_grip_break"}:{})});return p}
  if(a.conds.grappling?.target===foe){
   if(specialist){if(!t.conds.prone&&a.resources.pf001_throw?.current)p.push({pid:"pf001_throw",target:foe});else if(t.conds.prone&&!t.conds.pf001_control&&a.resources.pf001_ground?.current)p.push({pid:"pf001_ground",target:foe});else if(!t.conds.pf001_control&&a.resources.pf001_restraint?.current)p.push({pid:"pf001_restraint",target:foe})}return p
  }
  if(E.distance(s,"aero",foe)>5)p.push({pid:"move",dest:"close",target:foe});
  if(specialist&&a.resources.pf001_compound?.current)p.push({pid:"pf001_compound",target:foe});else p.push({pid:"grapple",target:foe});
  return p
 }
 function play(s,who,plan,specialist){
  const valid=[];for(const p of plan)if(E.validatePlan(s,who,[...valid,p]).legal)valid.push(p);
  let choices={};for(let i=0;i<40;i++){let r=E.resolveTurn(s,who,valid,choices);if(r.need_dice)throw Error("local fixture expected");if(r.paused){let p=r.paused,select=null;if(specialist&&p.actor==="aero"&&["pf001_retention_modifier","pf001_after_escape","pf001_after_failed_grapple"].includes(p.kind))select=p.options[0];choices[p.key]=select;continue}if(r.refused)throw Error("validated plan refused");return r.state}throw Error("reaction limit")
 }
 for(const sc of ["duelist","predator"])for(const policy of policies){
  let totals={runs:0,enemyTurns:0,heldEnemyStarts:0,proneEnemyStarts:0,controlledEnemyStarts:0,everHeld:0,everControlled:0,aeroDown:0,hpLost:0,enemyDamage:0,limitedUses:0};
  for(let seed=1;seed<=count;seed++){
   let carry=null;
   for(let encounter=0;encounter<2;encounter++){
    const specialist=policy!=="base_hold",s0=fixture(E,C,S,core,early,sc,seed+encounter*10000,false,specialist);let s=s0;
    if(carry)for(const [id,r] of Object.entries(carry))if(id.startsWith("pf001_")&&s.actors.aero.resources[id])s.actors.aero.resources[id]=copy(r);
    const startUses=Object.entries(s.actors.aero.resources).filter(([id])=>id.startsWith("pf001_")).reduce((n,[,r])=>n+r.current,0),foe=Object.keys(s.actors).find(x=>x!=="aero");let everHeld=false,everControlled=false;
    for(let i=0;i<maxRounds*2&&!s.over;i++){
      let who=E.current(s);if(who===foe){totals.enemyTurns++;let t=s.actors[foe];if(t.conds.grappled?.by==="aero"){totals.heldEnemyStarts++;everHeld=true;if(t.conds.prone)totals.proneEnemyStarts++;if(t.conds.pf001_control?.by==="aero"){totals.controlledEnemyStarts++;everControlled=true}}}
      let plan=who==="aero"?choosePlayer(s,foe,specialist):E.npcPlan(s,who);s=play(s,who,plan,specialist);if(!s.over)s=E.endTurn(s)
    }
    totals.runs++;totals.everHeld+=+everHeld;totals.everControlled+=+everControlled;totals.aeroDown+=+s.actors.aero.down;totals.hpLost+=s.actors.aero.hp_max-s.actors.aero.hp;totals.enemyDamage+=s.actors[foe].hp_max-s.actors[foe].hp;
    totals.limitedUses+=startUses-Object.entries(s.actors.aero.resources).filter(([id])=>id.startsWith("pf001_")).reduce((n,[,r])=>n+r.current,0);
    if(policy==="specialist_short_rest")s=E.rest(s,"aero","short_rest");carry=s.actors.aero.resources
   }
  }
  out.push({scenario:sc,policy,...totals,heldPct:+(totals.heldEnemyStarts/totals.enemyTurns*100).toFixed(1),controlledPct:+(totals.controlledEnemyStarts/totals.enemyTurns*100).toFixed(1),averageHpLost:+(totals.hpLost/totals.runs).toFixed(2)})
 }
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),progress=require('./verify_progression.cjs'),offers=require('./verify_offers.cjs');const files={"engine":"development/combat_slice/engine.js","catalog":"development/combat_slice/catalog.json","scenarios":"development/combat_slice/scenarios.json","index":"Contracts/workstreams/Genesis_Grappling_Candidate_Index_v1.0.json"};const src=Object.fromEntries(Object.entries(files).map(([n,p])=>[n,fs.readFileSync(path.join(__dirname,'../../',p),'utf8')]));const checks=combinedChecks(src,core,early,progress,offers),simulations=simulate(src,core,early);console.log(JSON.stringify({checks,simulations},null,2));if(checks.some(x=>!x.pass))process.exitCode=1;}
module.exports={combinedOverlay,adaptCombined,playerStateMap,combinedChecks,simulate};
