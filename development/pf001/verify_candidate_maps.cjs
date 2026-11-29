// Candidate maps and exact retrieval verification. Not canonical Registry/RAG.
function buildCandidateMaps(index,profileMap,refinementMap){
 const entities=new Map(),runtimeMap=new Map(),lookup=new Map(),tags=new Map(),neighbors=new Map();
 const normalize=s=>String(s).trim().toLowerCase().replace(/[\s_-]+/g," ");
 const append=(map,k,v)=>{if(!map.has(k))map.set(k,new Set());map.get(k).add(v)};
 for(const e of index.entities){if(entities.has(e.id))throw Error("duplicate identity");entities.set(e.id,e);append(lookup,normalize(e.id),e.id);append(lookup,normalize(e.name),e.id);for(const t of e.tags_candidate||[])append(tags,t,e.id)}
 for(const [p,n] of [...Object.entries(profileMap).map(([p,n])=>[p,"candidate.maneuver."+n]),...Object.entries(refinementMap).map(([p,n])=>[p,"candidate.refinement."+n])]){
  if(!entities.has(n)||runtimeMap.has(n))throw Error("unresolved or duplicate runtime mapping");runtimeMap.set(n,p);append(lookup,normalize(p),n);
 }
 for(const p of index.placements)for(const t of p.targets){if(!entities.has(t))throw Error("unresolved placement");append(lookup,normalize(p.display),t)}
 for(const e of index.edges){if(!entities.has(e.from)||!entities.has(e.to))throw Error("unresolved edge");if(!neighbors.has(e.from))neighbors.set(e.from,[]);if(!neighbors.has(e.to))neighbors.set(e.to,[]);neighbors.get(e.from).push({direction:"out",type:e.type,target:e.to});neighbors.get(e.to).push({direction:"in",type:e.type,target:e.from})}
 const sorted=xs=>[...xs].sort();
 const records=sorted(entities.keys()).map(id=>{const e=entities.get(id);return {id,name:e.name,type:e.type,canonical_urid:null,status:"design_candidate",runtime_profile:runtimeMap.get(id)||null,verification:runtimeMap.has(id)?"fixture_mechanics_exercised":"not_exercised_in_pf001",blockers:e.blockers||[],tags:e.tags_candidate||[],requires_any:e.requires_any||[]}});
 const aliases=index.placements.filter(p=>p.route_only).map(p=>({label:p.display,rank:p.rank,targets:p.targets,conditional:p.conditional||null}));
 const serialize=m=>Object.fromEntries(sorted(m.keys()).map(k=>[k,sorted(m.get(k))]));
 return {schema:"pf001-candidate-maps/1",canonical:false,source:"Genesis_Grappling_Candidate_Index_v1.0.json",records,aliases,exact_lookup:serialize(lookup),candidate_tag_index:serialize(tags),relationship_map:Object.fromEntries(sorted(neighbors.keys()).map(k=>[k,neighbors.get(k)])),milestones:index.placements,refinement_placements:index.refinement_placements,authority_note:"Candidate lookup only; not canonical URIDs or registered RAG. Fixture-exercised status does not satisfy source, balance, production or promotion gates."};
}

function exactLookup(maps,query,allowedIds){
 const allowed=new Set(allowedIds),key=String(query).trim().toLowerCase().replace(/[\s_-]+/g," ");
 return (Object.hasOwn(maps.exact_lookup,key)?maps.exact_lookup[key]:[]).filter(id=>allowed.has(id)).map(id=>maps.records.find(r=>r.id===id));
}

function neighborhood(maps,id,allowedIds){
 const allowed=new Set(allowedIds);if(!allowed.has(id))return [];
 return (Object.hasOwn(maps.relationship_map,id)?maps.relationship_map[id]:[]).filter(e=>allowed.has(e.target));
}

function mapChecks(maps){
 const all=maps.records.map(r=>r.id),flow="candidate.maneuver.flow_reversal",counter="candidate.maneuver.counterhold",blade="candidate.maneuver.blade_transition",out=[],t=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 t("93 records and 30 exercised runtime profile mappings",()=>maps.records.length===93&&maps.records.filter(r=>r.runtime_profile).length===30);
 t("every record remains noncanonical",()=>maps.records.every(r=>r.canonical_urid===null&&r.status==="design_candidate"));
 t("Superior Control remains unmapped",()=>!maps.records.find(r=>r.id==="candidate.maneuver.superior_control").runtime_profile);
 t("alias Counter-Release resolves single shared Flow Reversal",()=>exactLookup(maps,"Counter-Release",all).map(r=>r.id).join()===flow);
 t("alias Weapon Transition resolves Blade Transition",()=>exactLookup(maps,"Weapon Transition",all).map(r=>r.id).join()===blade);
 t("conditional Reversal Opportunity remains ambiguous when both known",()=>exactLookup(maps,"Reversal Opportunity",all).map(r=>r.id).sort().join()===[counter,flow].sort().join());
 t("allowed scope filters alias and direct lookup",()=>exactLookup(maps,"Reversal Opportunity",[flow]).length===1&&exactLookup(maps,flow,[]).length===0);
 t("unknown or prototype name safely returns nothing",()=>exactLookup(maps,"constructor",all).length===0);
 t("neighborhood filters unauthorized relationships",()=>neighborhood(maps,flow,[flow]).length===0&&neighborhood(maps,flow,[]).length===0);
 t("relationship and tag targets all resolve",()=>Object.values(maps.relationship_map).flat().every(e=>all.includes(e.target))&&Object.values(maps.candidate_tag_index).flat().every(id=>all.includes(id)));
 t("milestone and refinement placement counts preserved",()=>maps.milestones.length===36&&maps.refinement_placements.length===60);
 return out
}
const profileMap={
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
if(require.main===module){const fs=require('node:fs'),path=require('node:path');const index=JSON.parse(fs.readFileSync(path.join(__dirname,'../../Contracts/workstreams/Genesis_Grappling_Candidate_Index_v1.0.json'),'utf8')),maps=buildCandidateMaps(index,profileMap,refinementMap),checks=mapChecks(maps);console.log(JSON.stringify({checks,maps},null,2));if(checks.some(c=>!c.pass))process.exitCode=1;}
module.exports={buildCandidateMaps,exactLookup,neighborhood,mapChecks,profileMap,refinementMap};
