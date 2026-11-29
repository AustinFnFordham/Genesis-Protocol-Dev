// PF-001 offer pilot; candidate data only, no runtime grant authority.
function buildOfferPilot(index){
 const byId=new Map(index.entities.map(e=>[e.id,e])), ranks=[3,5,6,8,9,11,12,14,15,17,18,20], lane=r=>[5,11,17].includes(r)?"escape":[8,14,20].includes(r)?"release":"primary", threshold=r=>[5,8].includes(r)?3:[11,14].includes(r)?7:15, copy=x=>JSON.parse(JSON.stringify(x));
 const id=n=>"candidate.maneuver."+n;
 const linkedWeights={grip_break:1,composed_escape:2,defensive_recovery:1,guarded_release:1,deliberate_release:1,clear_space:2,fluid_escape:2,adaptive_escape:2,disengaging_release:1,protective_release:1,masterful_escape:2,force_assisted_escape:2,transitional_release:1,protective_separation:3,coordinated_handoff:3};
 const linkedLanes={flow_reversal:"escape",grip_break:"escape",composed_escape:"escape",defensive_recovery:"escape",fluid_escape:"escape",adaptive_escape:"escape",masterful_escape:"escape",force_assisted_escape:"escape",guarded_release:"release",deliberate_release:"release",clear_space:"release",disengaging_release:"release",blade_transition:"release",protective_release:"release",transitional_release:"release",protective_separation:"release",coordinated_handoff:"release"};
 const suffix=id=>id.split(".").pop();
 const pre=new Map();for(const e of index.edges)if(e.type==="requires"){if(!pre.has(e.from))pre.set(e.from,[]);pre.get(e.from).push(e.to)}
 function weight(target){const e=byId.get(target);if(!e)return null;if(e.type==="candidate_refinement")return e.individual_rank_required===5&&!e.blockers?.includes("impact_reweight")?1:null;return e.weight_candidate??linkedWeights[suffix(target)]??null}
 function newState(){return {revision:0,rank:1,budget:18,spent:0,owned:{},entitlements:{},offers:{}}}
 function advance(s,rank){if(!Number.isInteger(rank)||rank<s.rank||rank>20)throw Error("invalid rank");s=copy(s);s.rank=rank;for(const r of ranks.filter(x=>x<=rank))if(!Object.hasOwn(s.entitlements,r))s.entitlements[r]={status:"pending"};s.revision++;return s}
 function eligible(s,target,proof,routeRank){
   const e=byId.get(target),w=weight(target);if(!e||w===null||Object.hasOwn(s.owned,target)||s.spent+w>s.budget||!proof.allowed.includes(target))return false;
   // Fixture "allowed" means unresolved blockers explicitly assumed satisfied for this experiment only.
   if((pre.get(target)||[]).some(p=>!Object.hasOwn(s.owned,p)))return false;
   if(e.requires_any?.length&&!e.requires_any.some(p=>Object.hasOwn(s.owned,p)))return false;
   if(e.type==="candidate_refinement"&&(!Object.hasOwn(s.owned,e.base)||(proof.techniqueRanks[e.base]||0)<e.individual_rank_required))return false;
   if(e.type==="candidate_maneuver"&&!proof.baseEvidence.includes(target))return false;
   return true
 }
 function pool(s,r,proof){
   if(!s.entitlements[r]||s.entitlements[r].status==="chosen"||s.rank<r)return [];
   if(lane(r)!=="primary"&&(proof.laneUnits[lane(r)]||0)<threshold(r))return [];
   let opts=[];
   for(const p of index.placements.filter(p=>p.rank===r)){
     const targets=p.targets.filter(t=>eligible(s,t,proof,r));
     // Conditional alias requires authorized matched targets; no ambiguous automatic extra grant.
     if(p.conditional){const t=targets.find(x=>proof.matchingAliases.includes(x));if(t)opts.push(t)}else opts.push(...targets)
   }
   for(const p of index.refinement_placements){if(p.rank!==5||!Object.hasOwn(s.owned,p.base)||(proof.techniqueRanks[p.base]||0)<5)continue;if(lane(r)!=="primary"&&linkedLanes[suffix(p.base)]!==lane(r))continue;if(eligible(s,p.target,proof,r))opts.push(p.target)}
   return [...new Set(opts)].map(target=>({target,weight:weight(target),name:byId.get(target).name,kind:byId.get(target).type==="candidate_refinement"?"refinement":"acquisition"}))
 }
 function order(choices,seed,proof){function hash(x){let h=2166136261;for(let i=0;i<x.length;i++)h=Math.imul(h^x.charCodeAt(i),16777619);return h>>>0}return choices.slice().sort((a,b)=>(proof.preference[b.target]||0)-(proof.preference[a.target]||0)||hash(seed+"|"+a.target)-hash(seed+"|"+b.target)||a.target.localeCompare(b.target))}
 function offer(s,r,proof,seed){
   if(!s.entitlements[r]||s.entitlements[r].status==="chosen")return {ok:false,code:"NO_ENTITLEMENT",state:s};
   if(s.offers[r])return {ok:true,duplicate:true,state:s,offer:s.offers[r]};
   let opts=order(pool(s,r,proof),String(seed),proof).slice(0,3);
   if(!opts.length)return {ok:true,pending:true,state:s,offer:null};
   const n=copy(s);n.offers[r]={id:`pf001-offer-${r}-${n.revision}`,rank:r,seed:String(seed),choices:opts,version:"pf001-offer/1",status:"open"};n.revision++;return {ok:true,state:n,offer:n.offers[r]}
 }
 function choose(s,r,target,proof,expectedRevision){
   if(expectedRevision!==s.revision)return {ok:false,code:"STALE_REVISION",state:s};
   const o=s.offers[r];if(!o||s.entitlements[r]?.status==="chosen")return {ok:false,code:"NO_OPEN_OFFER",state:s};
   if(!o.choices.some(c=>c.target===target))return {ok:false,code:"NOT_OFFERED",state:s};
   const c=pool(s,r,proof).find(x=>x.target===target);
   if(!c||c.weight!==o.choices.find(x=>x.target===target).weight)return {ok:false,code:"NO_LONGER_ELIGIBLE",state:s};
   const n=copy(s);n.owned[target]={source:"family_milestone",rank:r,weight:c.weight};n.spent+=c.weight;n.entitlements[r]={status:"chosen",target};n.offers[r].status="chosen";n.revision++;return {ok:true,state:n}
 }
 function external(s,target,proof,routeId){
   if(Object.hasOwn(s.owned,target))return {ok:true,duplicate:true,state:s};
   if(!routeId||!proof.externalAuthorized.includes(target)||!eligible(s,target,proof,s.rank))return {ok:false,code:"EXTERNAL_NOT_AUTHORIZED",state:s};
   const n=copy(s);n.owned[target]={source:"external:"+routeId,rank:s.rank,weight:weight(target)};n.spent+=weight(target);n.revision++;return {ok:true,state:n}
 }
 // No forecast of future evidence; conservative reserve is planning advisory, never fake eligibility.
 function reserve(s,r,target){const w=weight(target);if(w===null)return null;const remaining=ranks.filter(x=>x!==r&&s.entitlements[x]?.status!=="chosen").length;return {remaining,after:s.budget-s.spent-w,minimumNominal:remaining,warning:s.budget-s.spent-w<remaining}}
 return {byId,weight,newState,advance,eligible,pool,offer,choose,external,reserve}
}

function offerChecks(index){
 const A=buildOfferPilot(index),res=[],test=(name,f)=>{try{if(!f())throw Error("false");res.push({name,pass:true})}catch(e){res.push({name,pass:false,error:String(e)})}},id=n=>"candidate.maneuver."+n,ref=n=>"candidate.refinement."+n+".r5",all=index.entities.map(e=>e.id);
 const proof={allowed:all,baseEvidence:all,techniqueRanks:{},laneUnits:{escape:15,release:15},matchingAliases:[id("flow_reversal"),id("counterhold")],externalAuthorized:[id("flow_reversal")],preference:{}};
 const copy=x=>JSON.parse(JSON.stringify(x));
 test("candidate internal structure and counts",()=>index.entities.length===93&&index.edges.length===226&&Object.values(index.checks).every(Boolean));
 test("all crossed entitlements created once",()=>{let s=A.advance(A.newState(),20);return Object.keys(s.entitlements).length===12&&Object.keys(A.advance(s,20).entitlements).length===12});
 test("no auto grant on threshold",()=>Object.keys(A.advance(A.newState(),20).owned).length===0);
 test("strict executable mask exposes empty first pool",()=>A.offer(A.advance(A.newState(),3),3,{...proof,allowed:[id("controlled_throw"),id("ground_transition"),id("protective_restraint"),id("control_transition"),id("compound_maneuvers")]},1).pending);
 test("two genuinely eligible choices, no fabricated third",()=>{let o=A.offer(A.advance(A.newState(),3),3,{...proof,allowed:[id("secure_grip"),id("controlled_drag")]},1);return o.offer.choices.length===2});
 test("missing linked lane evidence defers without offer",()=>{let s=A.advance(A.newState(),5);return A.offer(s,5,{...proof,laneUnits:{escape:2,release:15}},1).pending});
 test("pending without offer can resolve after evidence arrives",()=>{let s=A.advance(A.newState(),5),d=A.offer(s,5,{...proof,laneUnits:{escape:0}},1);return d.pending&&A.offer(d.state,5,proof,1).offer.choices.length>0});
 test("persisted offer stable even when requested with new seed",()=>{let o=A.offer(A.advance(A.newState(),3),3,proof,1);return JSON.stringify(A.offer(o.state,3,proof,99).offer)===JSON.stringify(o.offer)});
 test("only offered target may be accepted",()=>{let o=A.offer(A.advance(A.newState(),3),3,proof,1);return A.choose(o.state,3,id("flow_reversal"),proof,o.state.revision).code==="NOT_OFFERED"});
 test("stale revision denied",()=>{let o=A.offer(A.advance(A.newState(),3),3,proof,1);return A.choose(o.state,3,o.offer.choices[0].target,proof,0).code==="STALE_REVISION"});
 test("revalidation detects lost eligibility without redrawing",()=>{let o=A.offer(A.advance(A.newState(),3),3,proof,1),t=o.offer.choices[0].target,q={...proof,allowed:[]};return A.choose(o.state,3,t,q,o.state.revision).code==="NO_LONGER_ELIGIBLE"&&A.offer(o.state,3,q,99).offer.id===o.offer.id});
 test("choice spends weight and consumes entitlement once",()=>{let o=A.offer(A.advance(A.newState(),3),3,proof,1),c=o.offer.choices[0],n=A.choose(o.state,3,c.target,proof,o.state.revision);return n.ok&&n.state.spent===c.weight&&A.choose(n.state,3,c.target,proof,n.state.revision).code==="NO_OPEN_OFFER"});
 test("external grant charges once and excludes alias",()=>{let s=A.advance(A.newState(),11),x=A.external(s,id("flow_reversal"),proof,"heritage"),d=A.external(x.state,id("flow_reversal"),proof,"training");return x.ok&&d.duplicate&&d.state.spent===2&&!A.pool(x.state,11,proof).some(c=>c.target===id("flow_reversal"))});
 test("external grant requires explicit source authority",()=>A.external(A.newState(),id("flow_reversal"),{...proof,externalAuthorized:[]},"heritage").code==="EXTERNAL_NOT_AUTHORIZED");
 test("external owned node invalidates existing offer at acceptance",()=>{let s=A.advance(A.newState(),6),o=A.offer(s,6,proof,1);if(!o.offer.choices.some(c=>c.target===id("flow_reversal")))return false;let n=A.external(o.state,id("flow_reversal"),proof,"heritage");return A.choose(n.state,6,id("flow_reversal"),proof,n.state.revision).code==="NO_LONGER_ELIGIBLE"});
 test("control transition requires both authored bases",()=>{let s=A.advance(A.newState(),12);s.owned[id("ground_transition")]={weight:2};return !A.pool(s,12,proof).some(c=>c.target===id("control_transition"))});
 test("refinement requires own practice rank not parent alone",()=>{let s=A.advance(A.newState(),12);s.owned[id("secure_grip")]={weight:1};return !A.pool(s,12,proof).some(c=>c.target===ref("secure_grip"))&&A.pool(s,12,{...proof,techniqueRanks:{[id("secure_grip")]:5}}).some(c=>c.target===ref("secure_grip"))});
 test("unknown weight R15 candidate excluded",()=>A.weight("candidate.refinement.secure_grip.r15")===null);
 test("budget prevents any unaffordable choice",()=>{let s=A.advance(A.newState(),6);s.spent=17;return A.pool(s,6,proof).length===0});
 test("conservative nominal reserve warning does not grant extra",()=>{let s=A.advance(A.newState(),6);s.spent=8;return A.reserve(s,6,id("flow_reversal")).warning===true&&s.spent===8});
 test("conditional route without matched trigger offers neither target",()=>{let s=A.advance(A.newState(),17);return !A.pool(s,17,{...proof,matchingAliases:[]}).some(c=>[id("flow_reversal"),id("counterhold")].includes(c.target))});
 // A deliberately chosen legal candidate sequence (not a real character build).
 let s=A.newState(),sequence=[[3,id("secure_grip")],[5,id("grip_break")],[6,id("flow_reversal")],[8,id("guarded_release")],[9,id("counterhold")],[11,ref("grip_break")],[12,id("adaptive_grip")],[14,id("blade_transition")],[15,id("counter_mastery")],[17,id("masterful_escape")],[18,ref("secure_grip")],[20,id("transitional_release")]];
 const chosen=[];for(const [r,t] of sequence){s=A.advance(s,r);const p={...proof,preference:{[t]:100},techniqueRanks:{[id("secure_grip")]:5,[id("grip_break")]:5}};const o=A.offer(s,r,p,r);if(!o.offer)break;const c=A.choose(o.state,r,t,p,o.state.revision);if(!c.ok)break;s=c.state;chosen.push([r,t,s.spent])}
 test("12 entitlement path fits18 with refinement and aliases",()=>chosen.length===12&&s.spent===18&&Object.keys(s.owned).length===12);
 return {checks:res,illustrativePath:chosen,finalSpent:s.spent,strictPilotFirstPool:"pending; no tested R3 base node"}
}
if(require.main===module){const fs=require('node:fs'),path=require('node:path');const index=JSON.parse(fs.readFileSync(path.join(__dirname,'../../Contracts/workstreams/Genesis_Grappling_Candidate_Index_v1.0.json'),'utf8'));const r=offerChecks(index);console.log(JSON.stringify(r,null,2));if(r.checks.some(x=>!x.pass))process.exitCode=1;}
module.exports={buildOfferPilot,offerChecks};
