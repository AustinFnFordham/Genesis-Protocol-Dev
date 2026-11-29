// PF-001 normalized evidence routing; not a production ledger or API.
function evidenceOverlay(source,core,early,combined,advanced,linked){
 source=linked.linkedOverlay(source,core,early,combined,advanced);
 function rep(a,b){if(source.split(a).length!==2)throw Error("evidence anchor mismatch: "+a);source=source.replace(a,b)}
 rep('pid:"move", pf001_step:s._step, pf001_modifier:step.pf001Modifier||null','pid:"move", pf001_step:s._step, pf001_modifier:step.pf001Modifier||null,pf001_refinement:step.pf001Refinement||null');
 rep('pid:"release_grapple", pf001_step:s._step','pid:"release_grapple", pf001_step:s._step,pf001_modifier:step.pf001Modifier||null,pf001_refinement:step.pf001Refinement||null');
 return source
}

function routeEvidence(env){
 const key=x=>JSON.stringify(x);
 const fail=code=>({ok:false,code,events:[]});
 if(!env||env.kind!=="pf001_replayed_fixture/2"||env.complete!==true||env.committed!==true||typeof env.turnId!=="string"||!env.turnId||!Array.isArray(env.log)||!Array.isArray(env.receipts)||!Array.isArray(env.tape))return fail("UNVERIFIED_FIXTURE");
 const receipts=new Map();for(const r of env.receipts){if(!r.receipt||receipts.has(r.receipt))return fail("DUPLICATE_RECEIPT");receipts.set(r.receipt,r)}
 const usedReceipts=new Set(),seen=new Map(),events=[];
 const allowed=new Set(["grapple","escape_grapple","pf001_shove","pf001_throw","pf001_ground","pf001_restraint","pf001_transition","pf001_compound","pf001_sweep","pf001_flow_reversal","pf001_counterhold"]);
 const modifierMap={
  pf001_balance_break:{label:"Balance Break",die:4,at:["pf001_shove"],ref:"pf001_ref_balance_break_r5",rdie:6},
  pf001_grip_break:{label:"Grip Break",die:4,at:["escape_grapple"],ref:"pf001_ref_grip_break_r5",rdie:6},
  pf001_defensive_recovery:{label:"Defensive Recovery",die:4,at:["escape_grapple"],ref:"pf001_ref_defensive_recovery_r5",rdie:6},
  pf001_force_assisted_escape:{label:"Force-Assisted Escape",die:4,at:["escape_grapple"],ref:"pf001_ref_force_assisted_escape_r15",rdie:6},
  pf001_counter_mastery:{label:"Counter Mastery",die:4,at:["pf001_flow_reversal","pf001_counterhold"]}
 };
 const holderMap={pf001_secure_grip:["pf001_secure_grip","Secure Grip",4,null],pf001_perfect_hold:["pf001_perfect_hold","Perfect Hold",6,null],pf001_ref_secure_grip_r5:["pf001_secure_grip","Secure Grip",6,"pf001_ref_secure_grip_r5"],pf001_ref_perfect_hold_r5:["pf001_perfect_hold","Perfect Hold",8,"pf001_ref_perfect_hold_r5"]};
 function validRoll(r){
  if(!r||r.authority!=="atomic"||!["contest","contest_reroll","attack"].includes(r.kind)||!Number.isInteger(r.first_seq)||r.first_seq<0||!Number.isInteger(r.seq)||!Array.isArray(r.rolls)||!Array.isArray(r.extra))return false;
  const m=/^1d20([+-]\d+)?$/.exec(r.formula);if(!m)return false;
  const n=r.mode==="normal"?1:["advantage","disadvantage"].includes(r.mode)?2:0;
  if(!n||r.rolls.length!==n||r.seq!==r.first_seq+n+r.extra.length)return false;
  const dice=r.rolls.map(x=>[x,20]);
  for(const x of r.extra){const t=env.tape[r.first_seq+dice.length];if(!x||typeof x.label!=="string"||!t||![4,6,8].includes(t.sides))return false;dice.push([x.value,t.sides])}
  if(!dice.every(([v,s],i)=>Number.isInteger(v)&&v>=1&&v<=s&&env.tape[r.first_seq+i]?.value===v&&env.tape[r.first_seq+i]?.sides===s))return false;
  const kept=r.mode==="advantage"?Math.max(...r.rolls):r.mode==="disadvantage"?Math.min(...r.rolls):r.rolls[0];
  return r.kept===kept&&r.total===kept+Number(m[1]||0)+r.extra.reduce((n,x)=>n+x.value,0);
 }
 function extraMatches(r,label,die){return r.extra.length===1&&r.extra[0].label===label&&env.tape[r.seq-1]?.sides===die}
 function uniqueRow(res,l,ids){const prior=seen.get(res),body=key(l);if(prior)return prior===body?"duplicate":"conflict";if(ids.some(id=>usedReceipts.has(id)))return "conflict";seen.set(res,body);ids.forEach(id=>usedReceipts.add(id));return "new"}
 function emit(res,actor,owner,pid,role,success,practice,refinements,cross,detail){
  const p=env.evidence?.[res]?.[actor];
  if(!p||!["routine","meaningful","challenging"].includes(p.classification)||typeof p.context!=="string"||!p.context)return;
  if(role==="defender"&&p.retention!==true&&p.defensivePractice!==true)return;
  if(["move","release_grapple"].includes(pid)&&p.classification==="routine"&&!p.structuredPractice)return;
  events.push({resolution:res,actor,primary_owner:owner,pid,role,success,classification:p.classification,context:p.context,practice_ids:[...new Set(practice.filter(Boolean))],refinement_ids:[...new Set(refinements.filter(Boolean))],cross_credit:cross,proof:detail,source:"pf001_replayed_fixture/2"});
 }
 const normalCross=[{discipline:"martial_arts",share_of_primary:0.25}];
 for(const l of env.log){
  if(l.ev==="contest"&&allowed.has(l.pid)){
   const original=(l.pf001_original_pair||l.receipt||"").split(","),final=(l.receipt||"").split(",");
   if(original.length!==2||final.length!==2||original[0]===original[1]||final[0]===final[1])return fail("BAD_PAIR");
   const a0=receipts.get(original[0]),b0=receipts.get(original[1]),a=receipts.get(final[0]),b=receipts.get(final[1]);
   if(![a0,b0,a,b].every(validRoll)||a0.kind!=="contest"||b0.kind!=="contest"||a0.actor!==l.actor||b0.actor!==l.target||a.actor!==l.actor||b.actor!==l.target||a0.vs?.target!==l.target||b0.vs?.target!==l.actor||b0.vs?.value!==a0.total||l.actor===l.target||l.a!==a.total||l.t!==b.total||l.win!==(a.total>b.total))return fail("CONTEST_RECEIPT_MISMATCH");
   const rr=l.pf001_reroll;
   if(rr){
    const init=rr.actor===l.actor,old=init?a0:b0,opp=init?b0:a0,rep=init?a:b;
    const authorized=init?l.pid==="escape_grapple"&&rr.technique==="pf001_masterful_escape"&&a0.total<=b0.total:
      (l.pid==="escape_grapple"?rr.technique==="pf001_adaptive_grip":["grapple","pf001_compound","pf001_flow_reversal","pf001_counterhold","pf001_sweep"].includes(l.pid)&&rr.technique==="pf001_uncatchable")&&a0.total>b0.total;
    if(!authorized||rr.actor!==rep.actor||rr.original!==old.receipt||rr.replacement!==rep.receipt||rr.opposing!==opp.receipt||(init?b:a).receipt!==opp.receipt||rep.receipt===old.receipt||rep.first_seq<b0.seq||rep.kind!=="contest_reroll"||rep.formula!==old.formula||rep.mode!==old.mode||rep.vs?.target!==opp.actor||rep.vs?.value!==opp.total||old.extra.length||rep.extra.length)return fail("REROLL_MISMATCH");
   }else if(original.join()!==final.join())return fail("UNAUTHORIZED_REPLACEMENT");
   let ap=[],bp=[],ar=[],br=[],mod=l.pf001_modifier,ref=l.pf001_refinement,hm=l.pf001_retention_modifier;
   if(l.pid.startsWith("pf001_")&&l.pid!=="pf001_shove")ap.push(l.pid);
   if(mod){const m=modifierMap[mod];if(!m||!m.at.includes(l.pid)||ref&&ref!==m.ref||!extraMatches(a0,m.label,ref?m.rdie:m.die))return fail("INVALID_MODIFIER");ap.push(mod);if(ref)ar.push(ref)}
   else if(a0.extra.length)return fail("UNATTRIBUTED_BONUS");
   if(l.pf001_skill){if(!["athletics","acrobatics"].includes(l.pf001_skill)||mod||!["pf001_throw","pf001_ground","pf001_restraint","pf001_transition","pf001_compound","pf001_sweep"].includes(l.pid))return fail("INVALID_SUBSTITUTION");ap.push("pf001_adaptive_grappler")}
   if(hm){const h=holderMap[hm];if(l.pid!=="escape_grapple"||!h||!extraMatches(b0,h[1],h[2]))return fail("INVALID_HOLDER_MODIFIER");bp.push(h[0]);if(h[3])br.push(h[3])}
   else if(b0.extra.length)return fail("UNATTRIBUTED_HOLDER_BONUS");
   if(rr)(rr.actor===l.actor?ap:bp).push(rr.technique);
   const res=key([env.turnId,...original]),unique=uniqueRow(res,l,[...new Set([...original,...final])]);if(unique==="conflict")return fail("REUSED_RESOLUTION");if(unique==="duplicate")continue;
   const cross=mod==="pf001_force_assisted_escape"?[{discipline:"martial_arts",share_of_primary:0.125},{discipline:"force",share_of_primary:0.125}]:normalCross;
   const proof={original_receipts:original,final_receipts:final,reroll:rr||null};
   emit(res,l.actor,"grappling",l.pid,"initiator",l.win,ap,ar,cross,proof);
   if(l.pid==="escape_grapple"||bp.length)emit(res,l.target,"grappling",l.pid,"defender",!l.win,bp,br,normalCross,proof);
  }else if(l.ev==="attack"&&l.pid==="pf001_blade_transition"){
   const r=receipts.get(l.receipt);if(!validRoll(r)||r.kind!=="attack"||r.actor!==l.attacker||r.vs?.target!==l.defender||r.total!==l.total)return fail("ATTACK_RECEIPT_MISMATCH");
   const res=key([env.turnId,r.receipt]),u=uniqueRow(res,l,[r.receipt]);if(u==="conflict")return fail("REUSED_RESOLUTION");if(u==="duplicate")continue;
   const outcome=env.log.find(x=>x.ev==="damage"&&x.attacker===l.attacker&&x.target===l.defender&&x.pid===l.pid)||env.log.find(x=>x.ev==="miss"&&x.attacker===l.attacker&&x.defender===l.defender&&x.pid===l.pid);
   if(!outcome)return fail("NO_ATTACK_OUTCOME");
   emit(res,l.attacker,"saber_strike",l.pid,"initiator",outcome.ev==="damage",["pf001_blade_transition"],[],[{discipline:"armed_combat",share_of_primary:0.25}],{attack_receipt:r.receipt});
  }else if(l.ev==="drag"&&l.pid==="move"||l.ev==="release"&&l.pid==="release_grapple"&&l.why==="released"){
   if(!Number.isInteger(l.pf001_step)||l.pf001_step<0||!l.actor||!l.target||l.actor===l.target)return fail("BAD_STEP");
   const validMod=l.pid==="move"?"pf001_controlled_drag":"pf001_guarded_release",validRef=l.pid==="move"?"pf001_ref_controlled_drag_r5":"pf001_ref_guarded_release_r5";
   if(l.pf001_modifier&&l.pf001_modifier!==validMod||l.pf001_refinement&&(!l.pf001_modifier||l.pf001_refinement!==validRef))return fail("INVALID_STEP_MODIFIER");
   const res=key([env.turnId,"step",l.pf001_step]),u=uniqueRow(res,l,[]);if(u==="conflict")return fail("REUSED_RESOLUTION");if(u==="duplicate")continue;
   emit(res,l.actor,"grappling",l.pid,"initiator",true,[l.pf001_modifier],[l.pf001_refinement],normalCross,{step:l.pf001_step});
  }
 }
 return {ok:true,events};
}

function evidenceChecks(src,core,early,combined,advanced,linked){
 const E=core.loadEngine(evidenceOverlay(src.engine,core,early,combined,advanced,linked)),C=JSON.parse(src.catalog),S=JSON.parse(src.scenarios),copy=x=>JSON.parse(JSON.stringify(x)),out=[];
 const test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 function fresh(){let s=E.newState(linked.linkedCatalog(copy(C),core,early,advanced),copy(S),"duelist",{seed:7,atomic:true});s.dist["aero|ilsa"]=5;for(const id of ["aero","ilsa"]){let a=s.actors[id];a.pf001_martial_bonus=id==="aero"?5:2;a.controller="player";a.profiles.push("grapple");for(const p of Object.keys(s.catalog.profiles).filter(x=>x.startsWith("pf001_"))){a.profiles.push(p);if(!p.startsWith("pf001_ref_"))a.resources[p]={max:1,current:1,recovery:s.catalog.profiles[p].pf001.recovery||"short_rest"}}}s.actors.aero.pf001_force_discipline_rank=3;return s}
 function held(by="aero"){let s=fresh(),t=by==="aero"?"ilsa":"aero";s.actors[by].conds.grappling={target:t};s.actors[t].conds.grappled={by};return s}
 function play(s,who,plan,values=[],select={},id="t1"){let choices={};for(let i=0;i<80;i++){let r=E.resolveTurn(s,who,plan,choices);if(r.need_dice){s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:values[d.seq]??1})));continue}if(r.paused){choices[r.paused.key]=select[r.paused.kind]??null;continue}if(r.refused)throw Error("fixture refused");let evidence={};for(const l of r.log){let k;if(l.ev==="contest")k=JSON.stringify([id,...(l.pf001_original_pair||l.receipt).split(",")]);else if(l.ev==="attack")k=JSON.stringify([id,l.receipt]);else if(Number.isInteger(l.pf001_step))k=JSON.stringify([id,"step",l.pf001_step]);if(k)evidence[k]=Object.fromEntries([l.actor||l.attacker,l.target||l.defender].filter(Boolean).map(a=>[a,{classification:"meaningful",context:"ctx1",retention:true,defensivePractice:true}]))}return {kind:"pf001_replayed_fixture/2",complete:true,committed:true,turnId:id,log:r.log,receipts:r.receipts,tape:r.state.tape,evidence}}throw Error("resolution limit")}
 const hold=play(E.endTurn(held()),"ilsa",[{pid:"escape_grapple"}],[15,1,20],{pf001_failed_retention:"pf001_adaptive_grip"});
 const esc=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[1,12,20],{pf001_failed_escape:"pf001_masterful_escape"});
 const uncatch=play(fresh(),"aero",[{pid:"grapple",target:"ilsa"}],[10,1,20],{pf001_failed_grapple_defense:"pf001_uncatchable"});
 const force=play(held("ilsa"),"aero",[{pid:"escape_grapple",pf001Modifier:"pf001_force_assisted_escape",pf001Refinement:"pf001_ref_force_assisted_escape_r15"}],[5,6,10]);
 const counter=play(held("ilsa"),"aero",[{pid:"escape_grapple"}],[20,1,7,4,9],{pf001_after_escape:"pf001_flow_reversal",pf001_counter_modifier:"pf001_counter_mastery"});
 const blade=play(held(),"aero",[{pid:"release_grapple",pf001Modifier:"pf001_guarded_release",pf001Refinement:"pf001_ref_guarded_release_r5"},{pid:"pf001_blade_transition",target:"ilsa"}],[15,4]);
 test("Adaptive Grip uses original pair as stable resolution and one holder award",()=>{const r=routeEvidence(hold);return r.ok&&r.events.filter(x=>x.actor==="aero").length===1&&r.events.find(x=>x.actor==="aero")?.practice_ids.includes("pf001_adaptive_grip")&&r.events[0].resolution.includes('"r1","r2"')});
 test("Masterful Escape records escaper replacement and success",()=>{const r=routeEvidence(esc);return r.ok&&r.events.find(x=>x.actor==="aero")?.practice_ids.includes("pf001_masterful_escape")&&r.events.find(x=>x.actor==="aero").success});
 test("Uncatchable earns distinct defender practice, no fake second contest",()=>{const r=routeEvidence(uncatch);return r.ok&&r.events.length===2&&r.events.find(x=>x.actor==="ilsa")?.practice_ids.includes("pf001_uncatchable")});
 test("modified original or replacement die fails tape verification",()=>{let x=copy(hold);x.receipts[2].rolls[0]--;return !routeEvidence(x).ok});
 test("reroll cannot replace opposing result",()=>{let x=copy(hold);x.log.find(l=>l.ev==="contest").pf001_reroll.opposing="r2";return routeEvidence(x).code==="REROLL_MISMATCH"});
 test("duplicate contest row deduplicates",()=>{let x=copy(hold);x.log.push(copy(x.log.find(l=>l.ev==="contest")));return routeEvidence(x).events.length===2});
 test("same resolution conflicting row fails closed",()=>{let x=copy(hold);let l=copy(x.log.find(l=>l.ev==="contest"));l.text="altered";x.log.push(l);return routeEvidence(x).code==="REUSED_RESOLUTION"});
 test("missing original receipt fails closed",()=>{let x=copy(hold);x.receipts.splice(1,1);return !routeEvidence(x).ok});
 test("uncommitted envelope emits no events",()=>routeEvidence({...hold,committed:false}).events.length===0);
 test("Force hybrid splits only 25 percent and records refinement",()=>{let r=routeEvidence(force),e=r.events.find(x=>x.actor==="aero");return r.ok&&e.practice_ids.includes("pf001_force_assisted_escape")&&e.refinement_ids.includes("pf001_ref_force_assisted_escape_r15")&&e.cross_credit.reduce((n,x)=>n+x.share_of_primary,0)===.25&&e.cross_credit.some(x=>x.discipline==="force")});
 test("counter and modifier practice share one primary contest",()=>{let r=routeEvidence(counter),e=r.events.find(x=>x.pid==="pf001_flow_reversal");return r.ok&&r.events.filter(x=>x.actor==="aero").length===2&&e.practice_ids.includes("pf001_flow_reversal")&&e.practice_ids.includes("pf001_counter_mastery")});
 test("Blade Transition attack primary belongs to saber; release is distinct",()=>{let r=routeEvidence(blade),a=r.events.find(x=>x.pid==="pf001_blade_transition"),b=r.events.find(x=>x.pid==="release_grapple");return r.ok&&r.events.length===2&&a.primary_owner==="saber_strike"&&a.practice_ids.includes("pf001_blade_transition")&&b.primary_owner==="grappling"&&b.practice_ids.includes("pf001_guarded_release")});
 test("routine release no award even with modifier",()=>{let x=copy(blade);for(const [k,p] of Object.entries(x.evidence))if(k.includes('"step"'))p.aero.classification="routine";return routeEvidence(x).events.every(e=>e.pid!=="release_grapple")});
 test("arbitrary modifier cannot be credited by label",()=>{let x=copy(force);x.log.find(l=>l.ev==="contest").pf001_modifier="pf001_balance_break";return !routeEvidence(x).ok});
 return out
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),core=require('./verify_combat.cjs'),early=require('./verify_early_grapple.cjs'),combined=require('./verify_combined.cjs'),advanced=require('./verify_advanced_grapple.cjs'),linked=require('./verify_linked_grapple.cjs');const paths={"engine":"development/combat_slice/engine.js","catalog":"development/combat_slice/catalog.json","scenarios":"development/combat_slice/scenarios.json"},src=Object.fromEntries(Object.entries(paths).map(([n,p])=>[n,fs.readFileSync(path.join(__dirname,'../../',p),'utf8')]));const checks=evidenceChecks(src,core,early,combined,advanced,linked);console.log(JSON.stringify(checks,null,2));if(checks.some(x=>!x.pass))process.exitCode=1;}
module.exports={evidenceOverlay,routeEvidence,evidenceChecks};
