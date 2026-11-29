// PF-001 provider-neutral fixture backend contract; no network API or authoritative commit.
const candidateMap={
  "pf001_secure_grip": "secure_grip",
  "pf001_balance_break": "balance_break",
  "pf001_controlled_drag": "controlled_drag",
  "pf001_flow_reversal": "flow_reversal",
  "pf001_throw": "controlled_throw",
  "pf001_ground": "ground_transition",
  "pf001_counterhold": "counterhold",
  "pf001_restraint": "protective_restraint",
  "pf001_sweep": "positional_sweep",
  "pf001_adaptive_grip": "adaptive_grip",
  "pf001_transition": "control_transition",
  "pf001_blade_transition": "blade_transition",
  "pf001_counter_mastery": "counter_mastery",
  "pf001_compound": "compound_maneuvers",
  "pf001_uncatchable": "uncatchable",
  "pf001_perfect_hold": "perfect_hold",
  "pf001_adaptive_grappler": "adaptive_grappler",
  "pf001_grip_break": "grip_break",
  "pf001_masterful_escape": "masterful_escape",
  "pf001_defensive_recovery": "defensive_recovery",
  "pf001_guarded_release": "guarded_release",
  "pf001_force_assisted_escape": "force_assisted_escape"
},refinementMap={
  "pf001_ref_secure_grip_r5": "secure_grip.r5",
  "pf001_ref_perfect_hold_r5": "perfect_hold.r5",
  "pf001_ref_balance_break_r5": "balance_break.r5",
  "pf001_ref_controlled_drag_r5": "controlled_drag.r5",
  "pf001_ref_grip_break_r5": "grip_break.r5",
  "pf001_ref_defensive_recovery_r5": "defensive_recovery.r5",
  "pf001_ref_guarded_release_r5": "guarded_release.r5",
  "pf001_ref_force_assisted_escape_r15": "force_assisted_escape.r15"
};
function capabilityContract(s,viewer,index){
 const a=s.actors[viewer],known=new Set(index.entities.map(x=>x.id)),copy=x=>JSON.parse(JSON.stringify(x));
 const normalize=(id)=>{let p=s.catalog.profiles[id],candidate=candidateMap[id]?"candidate.maneuver."+candidateMap[id]:refinementMap[id]?"candidate.refinement."+refinementMap[id]:null;
 if(candidate&&!known.has(candidate))throw Error("unresolved candidate "+candidate);
 return {profile_id:id,candidate_id:candidate,canonical_urid:null,authority:p.status==="sheet"?"source_sheet":"sandbox_candidate",name:p.name,kind:p.pf001?.refinement?"refinement":p.trigger==="pf001_modifier_only"||id==="force_augment"?"modifier":p.trigger?"reaction":p.resolution?.type||"action",cost:copy(p.cost||{}),trigger:p.trigger||null,requires:copy(p.requires||{}),effect:p.effect?.on_success||p.effect?.sets||null,uses:a.resources[id]?copy(a.resources[id]):null,description:p.rules||null};
 };
 return [...new Set(a.profiles)].filter(id=>s.catalog.profiles[id]).map(normalize);
}

function createBackend(E,combined,index,initial,viewer,encounterId="pf001-encounter",restored=null){
 const copy=x=>JSON.parse(JSON.stringify(x)),canonical=x=>JSON.stringify(x,function(k,v){return v&&typeof v==="object"&&!Array.isArray(v)?Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])):v});
 let q=restored?copy(restored):{schema:"pf001-backend/1",encounterId,revision:0,turnNumber:1,state:copy(initial),pending:null,committed:null,commands:{}};
 if(q.schema!=="pf001-backend/1"||q.encounterId!==encounterId||!q.state.actors[viewer])throw Error("invalid trusted fixture snapshot");
 const turnId=()=>`${q.encounterId}:turn:${q.turnNumber}`;
 const visible=()=>E.playerProjection(q.state,viewer).actors;
 function response(ok,code,extra={}){return {ok,code,revision:q.revision,turn_id:turnId(),...extra}}
 const status=()=>q.pending?q.pending.prompt?"WAITING_FOR_CHOICE":q.pending.dice?"WAITING_FOR_DICE":"RESOLVING":q.committed?"COMMITTED":q.state.over?"ENDED":"READY";
 function safePrompt(){
  const p=q.pending?.prompt;if(!p||p.actor!==viewer)return null;
  const visibleIds=visible(),a=q.state.actors[viewer];let options=p.options.filter(id=>p.kind==="deflect_redirect"?Object.hasOwn(visibleIds,id):a.profiles.includes(id)||id==="pf001_ref_secure_grip_r5"||id==="pf001_ref_perfect_hold_r5");
  return {id:`${turnId()}:${q.pending.request_id}:${p.key}`,kind:p.kind,actor:viewer,options:options.map(id=>({id,name:q.state.catalog.profiles[id]?.name||visibleIds[id]?.name||id,cost:q.state.catalog.profiles[id]?.cost||{}})),decline_allowed:true};
 }
 function view(){
  const v=combined.playerStateMap(E,q.state,viewer),a=q.state.actors[viewer];
  return {schema:q.schema,canonical:false,encounter_id:q.encounterId,turn_id:turnId(),revision:q.revision,status:q.pending?.prompt&&q.pending.prompt.actor!==viewer?"WAITING_FOR_OTHER_ACTOR":status(),state_map:v,own:{hp:a.hp,hp_max:a.hp_max,fp:a.fp,fp_max:a.fp_max,budget:copy(a.budget),reaction:a.reaction_left},pending_choice:safePrompt(),capabilities:capabilityContract(q.state,viewer,index)};
 }
 function sanitizePlan(plan){
  if(!Array.isArray(plan)||plan.length>24)return null;
  const vis=visible(),a=q.state.actors[viewer],allowed=new Set(["pid","target","dest","drag","text","augment","mode","pf001Modifier","pf001Refinement","pf001Skill","object"]),steps=[];
  for(const raw of plan){
   if(!raw||typeof raw!=="object"||Array.isArray(raw)||Object.keys(raw).some(k=>!allowed.has(k))||typeof raw.pid!=="string"||!a.profiles.includes(raw.pid))return null;
   const p=q.state.catalog.profiles[raw.pid];if(!p||p.trigger||p.pf001?.refinement||raw.pid==="force_augment")return null;
   if(raw.target!==undefined&&(typeof raw.target!=="string"||!Object.hasOwn(vis,raw.target)))return null;
   if(raw.pid==="move"&&!["close","withdraw"].includes(raw.dest)||raw.dest!==undefined&&raw.pid!=="move"||raw.drag!==undefined&&(raw.pid!=="move"||typeof raw.drag!=="boolean")||raw.text!==undefined&&(raw.pid!=="speak"||typeof raw.text!=="string"||raw.text.length>2000)||raw.augment!==undefined&&(typeof raw.augment!=="boolean"||raw.pid!=="saber_strike")||raw.mode!==undefined&&(raw.pid!=="pf001_transition"||!["ground","restraint"].includes(raw.mode))||raw.object!==undefined&&(raw.pid!=="minor_telekinesis"||raw.object!=="own_weapon"))return null;
   for(const k of ["pf001Modifier","pf001Refinement"])if(raw[k]!==undefined&&(typeof raw[k]!=="string"||!a.profiles.includes(raw[k])))return null;
   if(raw.pf001Skill!==undefined&&!["athletics","acrobatics"].includes(raw.pf001Skill))return null;
   steps.push(copy(raw));
  }
  return steps;
 }
 function preview(plan){
  if(status()!=="READY"||E.current(q.state)!==viewer)return response(false,"NOT_ACTION_WINDOW");
  const steps=sanitizePlan(plan);if(!steps)return response(false,"INVALID_INTENT");
  const v=E.validatePlan(q.state,viewer,steps),rows=[];let risky=false;
  for(let i=0;i<steps.length;i++){let r=v.steps[i],p=q.state.catalog.profiles[steps[i].pid];rows.push({index:i,profile_id:steps[i].pid,legal_in_projection:!!r?.ok,cost:r?.cost||{},conditional_on_prior_resolution:risky,reason:r?.ok?null:"NOT_CURRENTLY_LEGAL"});risky=risky||!!p.resolution||steps[i].pid==="move";}
  return response(v.legal,v.legal?"PROJECTED_LEGAL":"PLAN_REJECTED",{steps:rows,notes:v.legal?E.comboJudge(q.state,viewer,steps).map(n=>({kind:n.kind,text:n.text})):[],warning:"Projection is not a guaranteed outcome; steps revalidate against actual resolved state."});
 }
 function opportunities(){
  if(status()!=="READY"||E.current(q.state)!==viewer)return [];
  let a=q.state.actors[viewer],vis=visible(),rows=[],seen=new Set();
  function add(step){
   const k=canonical(step);if(seen.has(k)||!sanitizePlan([step]))return;seen.add(k);
   const v=E.validatePlan(q.state,viewer,[step]),r=v.steps[0];rows.push({id:k,step,available:v.legal,cost:r?.cost||{},reason:v.legal?null:"NOT_CURRENTLY_LEGAL"});
  }
  for(const id of [...new Set(a.profiles)]){
   const p=q.state.catalog.profiles[id];if(!p||p.trigger||p.pf001?.refinement||id==="force_augment")continue;
   if(id==="move"){
    add({pid:id,dest:"withdraw"});for(const t of Object.keys(vis).filter(t=>t!==viewer))add({pid:id,target:t,dest:"close"});
    if(a.conds.grappling){add({pid:id,dest:"withdraw",drag:true});if(a.profiles.includes("pf001_controlled_drag"))add({pid:id,dest:"withdraw",drag:true,pf001Modifier:"pf001_controlled_drag"})}
   }else if(id==="speak")add({pid:id,text:""});else if(id==="minor_telekinesis")add({pid:id,object:"own_weapon"});else if(["enemy","beast"].includes(p.requires?.target)){for(const t of Object.keys(vis).filter(t=>vis[t].side!==a.side)){if(id==="pf001_transition"){for(const mode of ["ground","restraint"])add({pid:id,target:t,mode})}else{add({pid:id,target:t});if(id==="pf001_shove"&&a.profiles.includes("pf001_balance_break"))add({pid:id,target:t,pf001Modifier:"pf001_balance_break"});if(p.pf001?.martial&&a.profiles.includes("pf001_adaptive_grappler"))for(const pf001Skill of ["athletics","acrobatics"])add({pid:id,target:t,pf001Skill})}}}
   else{add({pid:id});if(id==="escape_grapple")for(const mod of ["pf001_grip_break","pf001_defensive_recovery","pf001_force_assisted_escape"])if(a.profiles.includes(mod))add({pid:id,pf001Modifier:mod});if(id==="release_grapple"&&a.profiles.includes("pf001_guarded_release"))add({pid:id,pf001Modifier:"pf001_guarded_release"})}
  }
  // Refinements are alternate presentations of the same activation, never separate actions.
  const refs={pf001_grip_break:"pf001_ref_grip_break_r5",pf001_defensive_recovery:"pf001_ref_defensive_recovery_r5",pf001_guarded_release:"pf001_ref_guarded_release_r5",pf001_balance_break:"pf001_ref_balance_break_r5",pf001_controlled_drag:"pf001_ref_controlled_drag_r5",pf001_force_assisted_escape:"pf001_ref_force_assisted_escape_r15"};
  for(const row of rows.slice()){const ref=refs[row.step.pf001Modifier];if(ref&&a.profiles.includes(ref))add({...row.step,pf001Refinement:ref})}
  return rows;
 }
 function command(body,type){
  if(!body||body.encounter_id!==q.encounterId||typeof body.request_id!=="string"||!body.request_id||body.request_id.length>128)return response(false,"INVALID_COMMAND");
  const k=canonical([viewer,body.request_id]),finger=canonical([type,body]);
  if(Object.hasOwn(q.commands,k)){const c=q.commands[k];return c.fingerprint===finger?response(true,"DUPLICATE",{original:c.outcome}):response(false,"REQUEST_ID_CONFLICT")}
  if(body.turn_id!==turnId()||body.expected_revision!==q.revision)return response(false,"STALE_REVISION");
  return {k,finger}
 }
 function remember(cmd,outcome){q.commands[cmd.k]={fingerprint:cmd.finger,outcome};return response(true,outcome)}
 function run(){
  const p=q.pending,r=E.resolveTurn(p.base,p.actor,p.plan,p.choices);
  if(r.refused){q.pending=null;return "PLAN_REJECTED"} // preflight rejected: no commit
  if(r.paused){p.prompt=copy(r.paused);p.dice=null;return "WAITING_FOR_CHOICE"}
  if(r.need_dice){p.prompt=null;p.dice=copy(r.need_dice);return "WAITING_FOR_DICE"}
  q.state=copy(r.state);q.committed={turn_id:turnId(),request_id:p.request_id,log:copy(r.log||[]),receipts:copy(r.receipts||[])};q.pending=null;return "COMMITTED"
 }
 function submit(body){
  const c=command(body,"submit");if(!c.k)return c;
  if(Object.keys(body).some(k=>!["encounter_id","turn_id","expected_revision","request_id","actor","plan"].includes(k))||body.actor!==viewer)return response(false,"INVALID_INTENT");
  const v=preview(body.plan);if(!v.ok)return v;
  q.pending={request_id:body.request_id,actor:viewer,base:copy(q.state),plan:sanitizePlan(body.plan),choices:{},prompt:null,dice:null};q.revision++;
  return remember(c,run());
 }
 function choose(body){
  const c=command(body,"choose");if(!c.k)return c;
  const p=safePrompt();if(Object.keys(body).some(k=>!["encounter_id","turn_id","expected_revision","request_id","actor","prompt_id","choice"].includes(k))||body.actor!==viewer||!p||body.prompt_id!==p.id||!(body.choice===null||p.options.some(o=>o.id===body.choice)))return response(false,"INVALID_CHOICE");
  q.pending.choices[q.pending.prompt.key]=body.choice;q.revision++;return remember(c,run());
 }
 // Server-internal fixture authority only. Not exposed as a player operation.
 function acceptAuthorityDice(expectedRevision,rolls){
  if(expectedRevision!==q.revision||!q.pending?.dice||!Array.isArray(rolls))return response(false,"NO_MATCHING_DICE_REQUEST");
  const need=q.pending.dice.dice;if(rolls.length!==need.length||rolls.some((r,i)=>r.seq!==need[i].seq||r.sides!==need[i].sides||!Number.isInteger(r.value)||r.value<1||r.value>r.sides))return response(false,"INVALID_DICE_BATCH");
  try{const next=E.acceptDice(q.pending.base,rolls);q.pending.base=next;q.revision++;return response(true,run())}catch(e){return response(false,"DICE_BATCH_CONFLICT")}
 }
 function advanceAuthority(expectedRevision){
  if(expectedRevision!==q.revision||q.pending||!q.committed)return response(false,"NO_COMMITTED_TURN");
  q.state=E.endTurn(q.state);q.committed=null;q.turnNumber++;q.revision++;return response(true,"TURN_ADVANCED")
 }
 // Private fixture tools are separate from player API. Never serve snapshot/raw ledger to players.
 return {view,opportunities,preview,submit,choose,authority:{acceptDice:acceptAuthorityDice,advance:advanceAuthority,needDice:()=>copy(q.pending?.dice||null),snapshot:()=>copy(q),committed:()=>copy(q.committed)}}
}

function backendChecks(src,core,early,combined,advanced,linked,evidence){
 const E=core.loadEngine(evidence.evidenceOverlay(src.engine,core,early,combined,advanced,linked)),C=JSON.parse(src.catalog),S=JSON.parse(src.scenarios),idx=JSON.parse(src.index),out=[],copy=x=>JSON.parse(JSON.stringify(x));
 const test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(){let s=E.newState(linked.linkedCatalog(copy(C),core,early,advanced),copy(S),"duelist",{seed:7,atomic:true});s.dist["aero|ilsa"]=5;let A=s.actors.aero;A.pf001_martial_bonus=5;A.pf001_force_discipline_rank=3;for(const id of Object.keys(s.catalog.profiles).filter(x=>x.startsWith("pf001_"))){A.profiles.push(id);if(!id.startsWith("pf001_ref_"))A.resources[id]={max:1,current:1,recovery:s.catalog.profiles[id].pf001.recovery||"short_rest"}}return s}
 const backend=s=>createBackend(E,combined,idx,s,"aero");
 function cmd(b,id,plan){const v=b.view();return {encounter_id:v.encounter_id,turn_id:v.turn_id,expected_revision:v.revision,request_id:id,actor:"aero",plan}}
 function choose(b,id,choice){let v=b.view();return b.choose({encounter_id:v.encounter_id,turn_id:v.turn_id,expected_revision:v.revision,request_id:id,actor:"aero",prompt_id:v.pending_choice.id,choice})}
 function dice(b,values){for(let i=0;i<50;i++){let d=b.authority.needDice();if(!d)return;const r=b.authority.acceptDice(b.view().revision,d.dice.map(x=>({seq:x.seq,sides:x.sides,value:values[x.seq]??1})));if(!r.ok)throw Error(r.code)}throw Error("dice limit")}
 test("all 30 candidate profile crosswalks resolve to saved candidate index",()=>{let rows=capabilityContract(fresh(),"aero",idx).filter(x=>x.candidate_id);return rows.length===30&&rows.every(x=>x.canonical_urid===null)});
 test("opportunities contain legal grapple and never standalone reaction",()=>{let b=backend(fresh()),o=b.opportunities();return o.some(x=>x.step.pid==="grapple"&&x.available)&&!o.some(x=>["riposte","parry","pf001_flow_reversal"].includes(x.step.pid))});
 test("hidden actor IDs and opportunities not exposed",()=>{let s=fresh();s.actors.ilsa.conds.hidden=true;let b=backend(s);return !JSON.stringify(b.view()).includes("ilsa")&&!JSON.stringify(b.opportunities()).includes("ilsa")});
 test("guessed hidden target rejected generically",()=>{let s=fresh();s.actors.ilsa.conds.hidden=true;let b=backend(s);return b.preview([{pid:"grapple",target:"ilsa"}]).code==="INVALID_INTENT"});
 test("conditional projected release is not a guaranteed consequence",()=>{let b=backend(fresh()),p=b.preview([{pid:"grapple",target:"ilsa"},{pid:"release_grapple"}]);return p.ok&&p.steps[1].conditional_on_prior_resolution});
 test("failed grapple causes release step to be refused without free grant",()=>{let b=backend(fresh());b.submit(cmd(b,"c1",[{pid:"grapple",target:"ilsa"},{pid:"release_grapple"}]));dice(b,[1,20]);let c=b.authority.committed();return !!c&&c.log.some(x=>x.refused)&&!c.log.some(x=>x.ev==="release")});
 test("no client-provided dice, state or XP fields accepted",()=>{let b=backend(fresh());return b.submit({...cmd(b,"c1",[{pid:"grapple",target:"ilsa"}]),dice:[20,1]}).code==="INVALID_INTENT"&&b.view().revision===0});
 test("wrong actor cannot submit",()=>{let b=backend(fresh());return b.submit({...cmd(b,"c1",[]),actor:"ilsa"}).code==="INVALID_INTENT"});
 test("stale revision refuses without mutation",()=>{let b=backend(fresh());return b.submit({...cmd(b,"c1",[]),expected_revision:1}).code==="STALE_REVISION"&&b.view().revision===0});
 test("duplicate submit reuses pending action not new dice",()=>{let b=backend(fresh()),c=cmd(b,"c1",[{pid:"grapple",target:"ilsa"}]);let r=b.submit(c),d=b.submit(c);return r.code==="WAITING_FOR_DICE"&&d.code==="DUPLICATE"&&b.view().revision===1});
 test("same request ID different plan conflicts",()=>{let b=backend(fresh()),c=cmd(b,"c1",[{pid:"grapple",target:"ilsa"}]);b.submit(c);return b.submit({...c,plan:[]}).code==="REQUEST_ID_CONFLICT"});
 test("invalid authority dice batch refuses without state change",()=>{let b=backend(fresh());b.submit(cmd(b,"c1",[{pid:"grapple",target:"ilsa"}]));let d=b.authority.needDice();return b.authority.acceptDice(b.view().revision,d.dice.map(x=>({...x,value:1.5}))).code==="INVALID_DICE_BATCH"});
 test("no second submit while dice pending",()=>{let b=backend(fresh());b.submit(cmd(b,"c1",[{pid:"grapple",target:"ilsa"}]));return b.submit(cmd(b,"c2",[])).code==="NOT_ACTION_WINDOW"});
 test("reaction prompt restored with same accepted dice and identity",()=>{let s=fresh();s.actors.ilsa.conds.grappling={target:"aero"};s.actors.aero.conds.grappled={by:"ilsa"};let b=backend(s);b.submit(cmd(b,"c1",[{pid:"escape_grapple"}]));dice(b,[20,1]);let v=b.view(),snap=b.authority.snapshot(),r=createBackend(E,combined,idx,s,"aero",v.encounter_id,copy(snap));return v.pending_choice?.kind==="pf001_after_escape"&&JSON.stringify(r.view().pending_choice)===JSON.stringify(v.pending_choice)&&JSON.stringify(r.authority.snapshot().pending.base.tape)===JSON.stringify(snap.pending.base.tape)});
 test("reaction accepts only offered choice, decline preserves successful escape",()=>{let s=fresh();s.actors.ilsa.conds.grappling={target:"aero"};s.actors.aero.conds.grappled={by:"ilsa"};let b=backend(s);b.submit(cmd(b,"c1",[{pid:"escape_grapple"}]));dice(b,[20,1]);let bad=choose(b,"bad","riposte");if(bad.code!=="INVALID_CHOICE")return false;let r=choose(b,"c2",null);return r.code==="COMMITTED"&&b.view().state_map.nodes.find(n=>n.id==="aero").hold==="free"});
 test("accepted counter prompt resumes same plan and creates new hold",()=>{let s=fresh();s.actors.ilsa.conds.grappling={target:"aero"};s.actors.aero.conds.grappled={by:"ilsa"};let b=backend(s);b.submit(cmd(b,"c1",[{pid:"escape_grapple"}]));dice(b,[20,1]);choose(b,"c2","pf001_flow_reversal");choose(b,"c3",null);dice(b,[20,1,20,1]);return b.view().status==="COMMITTED"&&b.view().state_map.relations.some(r=>r.from==="aero"&&r.to==="ilsa"&&r.type==="hold")&&b.view().own.reaction===0});
 test("committed turn cannot be resubmitted or advanced twice",()=>{let b=backend(fresh());b.submit(cmd(b,"c1",[]));if(b.submit(cmd(b,"c2",[])).code!=="NOT_ACTION_WINDOW")return false;let r=b.authority.advance(b.view().revision);return r.ok&&b.authority.advance(b.view().revision).code==="NO_COMMITTED_TURN"});
 test("Feint failure does not grant advantage but legal independent attack still resolves",()=>{let b=backend(fresh());b.submit(cmd(b,"c1",[{pid:"feint",target:"ilsa"},{pid:"saber_strike",target:"ilsa"},{pid:"flow_strike",target:"ilsa"}]));dice(b,[1,20,2,2]);let c=b.authority.committed();return !!c&&c.log.some(l=>l.ev==="contest"&&!l.win)&&c.log.filter(l=>l.ev==="attack"&&l.attacker==="aero").length===2&&c.log.filter(l=>l.ev==="attack"&&l.attacker==="aero").every(l=>!l.adv.includes("feint"))});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),advanced=require('./verify_advanced_grapple.cjs'),linked=require('./verify_linked_grapple.cjs'),evidence=require('./verify_advanced_evidence.cjs');const paths={"engine":"development/combat_slice/engine.js","catalog":"development/combat_slice/catalog.json","scenarios":"development/combat_slice/scenarios.json","index":"Contracts/workstreams/Genesis_Grappling_Candidate_Index_v1.0.json"},src=Object.fromEntries(Object.entries(paths).map(([n,p])=>[n,fs.readFileSync(path.join(__dirname,'../../',p),'utf8')]));const checks=backendChecks(src,core,early,combined,advanced,linked,evidence);console.log(JSON.stringify(checks,null,2));if(checks.some(x=>!x.pass))process.exitCode=1;}
module.exports={capabilityContract,createBackend,backendChecks};
