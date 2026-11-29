// PF-001 isolated progression verification. No live state or runtime wiring.
function masteryOverlay(source){
 function rep(a,b){if(source.split(a).length!==2)throw Error("mastery overlay anchor mismatch "+a);source=source.replace(a,b)}
 rep('function stable(o) { return JSON.stringify(o, Object.keys(o).sort()); }',`function stableV1(o) { return JSON.stringify(o, Object.keys(o).sort()); }
  function stable(o) { return JSON.stringify(o, function(k,v){ if (v && typeof v === "object" && !Array.isArray(v)) return Object.keys(v).sort().reduce(function(out,key){Object.defineProperty(out,key,{value:v[key],enumerable:true,configurable:true,writable:true});return out;},{});return v; }); }`);
 rep('var key = def.id + "|" + ev.event_id;','var key = def.id + "|" + ev.event_id;\n    if (charState.receipts.some(function(r){return r.event_id===ev.event_id && r.skill!==def.id;})) return {ok:false,code:"PRIMARY_OWNER_CONFLICT"};');
 rep('rc.hash = sha(stable(rc));','rc.hash_version = "sha256-canonical-recursive/2"; rc.hash = sha(stable(rc));');
 rep('var s = clone(charState), key = rc.skill + "|" + rc.event_id;','var s = clone(charState), key = rc.skill + "|" + rc.event_id;\n    if (rc.hash_version !== "sha256-canonical-recursive/2" || !verifyReceipt(rc)) return {ok:false,code:"PENDING_RECEIPT_REVIEW_REQUIRED",state:s};\n    if (s.receipts.some(function(r){return r.event_id===rc.event_id && r.skill!==rc.skill;})) return {ok:false,code:"PRIMARY_OWNER_CONFLICT",state:s};');
 rep('function verifyReceipt(rc) { var c = clone(rc); delete c.hash; return sha(stable(c)) === rc.hash; }','function verifyReceipt(rc) { var c = clone(rc); delete c.hash; if (rc.hash_version === "sha256-canonical-recursive/2") return sha(stable(c)) === rc.hash; if (rc.hash_version === undefined) return sha(stableV1(c)) === rc.hash; return false; }');
 return source
}

function runLegacy(src,hashModule){
 const mods={};let logs=[],exitCode=null;
 const con={log:(...a)=>logs.push(a.join(" "))};
 function load(n,isMain=false){n=n.split("/").pop();if(n==="crypto")return hashModule;if(n==="fs")return {readFileSync:()=>src["jedi_fundamentals.json"]};if(n==="path")return {join:(...a)=>a.join("/")};if(mods[n])return mods[n].exports;if(!(n in src))throw Error("unsupported module "+n);const m={exports:{}};mods[n]=m;if(n.endsWith(".json"))return m.exports=JSON.parse(src[n]);const req=p=>load(p);req.main=isMain?m:null;Function("module","exports","require","console","process","__dirname",src[n])(m,m.exports,req,con,{exit:c=>{exitCode=c}},"fixture");return m.exports}
 try{load("test_progression.cjs",true)}catch(e){logs.push("EXCEPTION "+String(e));exitCode=99}
 return {exitCode,summary:logs.slice(-1)[0],fails:logs.filter(x=>/^FAIL|EXCEPTION/.test(x))}
}

function loadMastery(source,hashModule){const m={exports:{}};Function("module","exports","require",source)(m,m.exports,p=>{if(p!=="crypto")throw Error(p);return hashModule});return m.exports}

function grapplingAuthority(digest){
 const clone=v=>JSON.parse(JSON.stringify(v));
 const canonical=o=>JSON.stringify(o,function(k,v){return v&&typeof v==="object"&&!Array.isArray(v)?Object.fromEntries(Object.keys(v).sort().map(key=>[key,v[key]])):v});
 const rank=(units,curve=XP)=>curve.reduce((r,v,i)=>units>=v*16?i+1:r,1);
 const rate=(r,mode)=>mode==="flat"?7:r<5?10:r<10?8:r<15?6:4;
 const profileMap={grapple:"grappling",escape_grapple:"grappling",pf001_shove:"grappling",pf001_throw:"grappling",pf001_ground:"grappling",pf001_restraint:"grappling",pf001_transition:"grappling",pf001_compound:"grappling"};
 const newState=mode=>{if(!["flat","taper"].includes(mode))throw Error("invalid pacing mode");return {schema:"pf001-xp-fixture/1",mode,xp16:{},cross16:{},practice16:{},owners:{},routineCounts:{},trainingClaims:{},receipts:[],pending:null}};
 function adapt(envelope){
   // Only fixture verifier produces this envelope; not a production authorization interface.
   if(!envelope||envelope.kind!=="pf001_verified_fixture"||!envelope.complete||!envelope.committed||!envelope.verified||typeof envelope.turnId!=="string"||!envelope.turnId||!Array.isArray(envelope.log)||!Array.isArray(envelope.receipts))return [];
   const byId=new Map(envelope.receipts.map(x=>[x.receipt,x])), out=[], seen=new Set();
   for(const l of envelope.log){
     if(l.ev!=="contest"||!Object.hasOwn(profileMap,l.pid)||typeof l.receipt!=="string"||!l.actor||!l.target||l.actor===l.target)continue;
     const ids=l.receipt.split(",");if(ids.length!==2||ids[0]===ids[1])continue;const a=byId.get(ids[0]),b=byId.get(ids[1]);
     if(!a||!b||a.actor!==l.actor||b.actor!==l.target||a.total!==l.a||b.total!==l.t||l.win!==(l.a>l.t)||a.authority!=="atomic"||b.authority!=="atomic")continue;
     const resolution=canonical([envelope.turnId,ids[0],ids[1]]);if(seen.has(resolution))continue;seen.add(resolution);
     // Receiver/retention credit explicitly classified by verifier, not inferred for all passive targets.
     for(const role of ["initiator","defender"]){const actor=role==="initiator"?l.actor:l.target;const proof=envelope.evidence?.[resolution]?.[actor];if(!proof||!["routine","meaningful","challenging"].includes(proof.classification)||typeof proof.context!=="string"||!proof.context)continue;
       if(role==="defender"&&!(l.pid==="escape_grapple"&&proof.retention===true))continue;
       out.push({resolution,actor,owner:profileMap[l.pid],pid:l.pid,role,success:role==="initiator"?l.win:!l.win,classification:proof.classification,context:proof.context,technique:role==="initiator"&&l.pid.startsWith("pf001_")&&l.pid!=="pf001_shove"?l.pid:null,source:"pf001_verified_fixture"});
     }
   }
   return out
 }
 function begin(state,e){
   if(state.pending)return {ok:false,code:"PENDING",state};
   if(!e||e.source!=="pf001_verified_fixture"||typeof e.actor!=="string"||!e.actor||typeof e.resolution!=="string"||!e.resolution||e.owner!=="grappling"||!["routine","meaningful","challenging"].includes(e.classification)||typeof e.context!=="string"||!e.context)return {ok:false,code:"UNTRUSTED_OR_INVALID",state};
   const key=canonical([e.actor,e.resolution]), actorOwner=canonical([e.actor,e.owner]), ctx=canonical([e.actor,e.owner,e.pid,e.context]);
   if(Object.hasOwn(state.owners,key))return {ok:state.owners[key]===e.owner,duplicate:state.owners[key]===e.owner,code:state.owners[key]===e.owner?"DUPLICATE":"PRIMARY_OWNER_CONFLICT",state};
   if(e.classification==="routine"&&(state.routineCounts[ctx]||0)>=3)return {ok:false,code:"ROUTINE_CAP",state};
   const before=state.xp16[actorOwner]||0, preRank=rank(before), amount=rate(preRank,state.mode)*16*({routine:.25,meaningful:1,challenging:1.5}[e.classification]), cross=amount/4;
   const practice=e.technique?({routine:4,meaningful:16,challenging:32}[e.classification]):0;
   const r={hash_version:"sha256-canonical-recursive/2",key,event:clone(e),xpBefore16:before,xpAfter16:before+amount,preRank,postRank:rank(before+amount),amount16:amount,cross16:cross,practice16:practice,ownerKey:actorOwner,contextKey:ctx,mode:state.mode};
   r.hash=digest(canonical(r));const s=clone(state);s.pending=r;return {ok:true,state:s,receipt:r}
 }
 function commit(state){
   if(!state.pending)return {ok:true,nothing:true,state};const r=state.pending, body=clone(r);delete body.hash;
   if(r.hash_version!=="sha256-canonical-recursive/2"||digest(canonical(body))!==r.hash)return {ok:false,code:"INVALID_PENDING_HASH",state};
   if(r.mode!==state.mode)return {ok:false,code:"PACING_VERSION_CONFLICT",state};
   if(Object.hasOwn(state.owners,r.key)){if(state.owners[r.key]!==r.event.owner)return {ok:false,code:"PRIMARY_OWNER_CONFLICT",state};const s=clone(state);s.pending=null;return {ok:true,duplicate:true,state:s}}
   if((state.xp16[r.ownerKey]||0)!==r.xpBefore16)return {ok:false,code:"STALE_PENDING",state};
   const s=clone(state);s.owners[r.key]=r.event.owner;s.xp16[r.ownerKey]=r.xpAfter16;
   const disciplineKey=canonical([r.event.actor,"martial_arts"]);s.cross16[disciplineKey]=(s.cross16[disciplineKey]||0)+r.cross16;
   if(r.event.classification==="routine")s.routineCounts[r.contextKey]=(s.routineCounts[r.contextKey]||0)+1;
   if(r.event.technique){const key=canonical([r.event.actor,r.event.technique]);s.practice16[key]=(s.practice16[key]||0)+r.practice16}
   s.receipts.push(r);s.pending=null;return {ok:true,state:s,receipt:r}
 }
 function award(state,e){const b=begin(state,e);return b.ok&&!b.duplicate?commit(b.state):b}
 function training(state,proof){
   if(!proof||proof.source!=="pf001_verified_fixture"||!proof.actor||!proof.exercise||!Number.isInteger(proof.minutes)||proof.minutes!==60||!Array.isArray(proof.allocations)||!Array.isArray(proof.learned))return {ok:false,code:"INVALID_TRAINING",state};
   const key=canonical([proof.actor,proof.exercise]);if(Object.hasOwn(state.trainingClaims,key))return {ok:true,duplicate:true,state};
   const seen=new Set();let total=0;for(const a of proof.allocations){if(!proof.learned.includes(a.technique)||seen.has(a.technique)||!Number.isInteger(a.units16)||a.units16<1)return {ok:false,code:"INVALID_ALLOCATION",state};seen.add(a.technique);total+=a.units16}
   if(total>64||total===0)return {ok:false,code:"TRAINING_CAP",state};
   const s=clone(state);s.trainingClaims[key]=true;for(const a of proof.allocations){const k=canonical([proof.actor,a.technique]);s.practice16[k]=(s.practice16[k]||0)+a.units16}return {ok:true,state:s}
 }
 function techniqueRank(state,actor,technique,learned){return learned?Math.min(rank(state.xp16[canonical([actor,"grappling"])]||0),rank(state.practice16[canonical([actor,technique])]||0,PRACTICE)):0}
 function pacing(mode){let x=0,n=0,r=1,marks=[];while(r<20){x+=rate(r,mode);n++;while(r<20&&x>=XP[r]){r++;if([5,10,15,20].includes(r))marks.push({rank:r,events:n,xp:x})}}return marks}
 return {canonical,rank,rate,newState,adapt,begin,commit,award,training,techniqueRank,pacing}
}

function newChecks(src,hashModule,combat){
 const out=[];const test=(name,f)=>{try{if(!f())throw Error("false");out.push({name,pass:true})}catch(e){out.push({name,pass:false,error:String(e)})}};
 const digest=s=>hashModule.createHash("sha256").update(s).digest("hex");
 const M0=loadMastery(src["mastery.js"],hashModule),M=loadMastery(masteryOverlay(src["mastery.js"]),hashModule),TK=JSON.parse(src["telekinetic_control.v0.1.json"]),ev={event_id:"test-1",authority:"atomic_exploration",committed:true,validated:true,type:"telekinesis_use",skill:TK.id,actor:"aero",facts:{weight_lb:1,distance_ft:5,object_kind:"tool",in_encounter:false}};
 const A=grapplingAuthority(digest),copy=x=>JSON.parse(JSON.stringify(x));
 test("native or fixture SHA-256 matches standard vectors",()=>digest("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"&&digest("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
 test("reproduce legacy nested mutation defect",()=>{let r=M0.award(TK,M0.newCharacter("aero"),ev).receipt,q=copy(r);q.parts[0].rule="altered";return M0.verifyReceipt(q)});
 test("v2 detects nested mutation",()=>{let r=M.award(TK,M.newCharacter("aero"),ev).receipt,q=copy(r);q.parts[0].rule="altered";return M.verifyReceipt(r)&&!M.verifyReceipt(q)&&r.hash_version==="sha256-canonical-recursive/2"});
 test("v2 preserves old receipt verification without rewriting",()=>{let r=M0.award(TK,M0.newCharacter("aero"),ev).receipt;return M.verifyReceipt(r)&&r.hash_version===undefined});
 test("legacy pending receipt requires review rather than silent upgrade",()=>M.recover(M0.begin(TK,M0.newCharacter("aero"),ev).state).code==="PENDING_RECEIPT_REVIEW_REQUIRED");
 test("v2 refuses tampered pending body",()=>{let s=M.begin(TK,M.newCharacter("aero"),ev).state;s.pending.parts[0].rule="altered";return M.recover(s).code==="PENDING_RECEIPT_REVIEW_REQUIRED"});
 test("cross-skill duplicate rejected by actual mastery overlay",()=>{let s=M.award(TK,M.newCharacter("aero"),ev).state,def={...TK,id:"other"};return M.award(def,s,{...ev,skill:"other"}).code==="PRIMARY_OWNER_CONFLICT"});
 test("legacy same skill remains idempotent",()=>{let s=M.award(TK,M.newCharacter("aero"),ev).state;return M.award(TK,s,ev).duplicate});
 test("XP rank curve and practice thresholds",()=>XP.length===20&&PRACTICE.length===20&&XP.every((x,i)=>A.rank(x*16)===i+1&&(i===0||A.rank(x*16-1)===i))&&XP[19]===3620);
 test("pacing exact flat milestone counts",()=>A.pacing("flat").map(x=>x.events).join()==="14,78,232,518");
 test("pacing exact taper milestone counts",()=>A.pacing("taper").map(x=>x.events).join()==="10,66,246,744");
 const E=combat.loadEngine(combat.buildOverlay(src["engine.js"])),C=JSON.parse(src["catalog.json"]),S=JSON.parse(src["scenarios.json"]);
 function realTurn(values,pid="grapple"){let s=E.newState(combat.candidateCatalog(copy(C)),copy(S),"duelist",{seed:7,atomic:true});s.dist["aero|ilsa"]=5;s.actors.aero.pf001_martial_bonus=5;if(pid==="pf001_compound"){s.actors.aero.profiles.push(pid);s.actors.aero.resources[pid]={max:1,current:1,recovery:"short_rest"}}for(let i=0;i<40;i++){const r=E.resolveTurn(s,"aero",[{pid,target:"ilsa"}],{});if(!r.need_dice)return r;s=E.acceptDice(s,r.need_dice.dice.map(d=>({seq:d.seq,sides:d.sides,value:values[d.seq]??1})))}throw Error("dice limit")}
 function envelope(r,turnId="fixture-1",classification="meaningful"){let evidence={};for(const l of r.log||[]){if(l.ev==="contest"){let res=A.canonical([turnId,...l.receipt.split(",")]);evidence[res]={[l.actor]:{classification,context:"context-1"}}}}return {kind:"pf001_verified_fixture",complete:!r.paused&&!r.need_dice&&!r.refused,committed:true,verified:true,turnId,log:r.log||[],receipts:r.receipts||[],evidence}}
 const win=realTurn([20,1]),fail=realTurn([1,20]),e=A.adapt(envelope(win))[0],f=A.adapt(envelope(fail,"fixture-2"))[0];
 test("actual successful contest adapter creates one event, not extra success log",()=>A.adapt(envelope(win)).length===1&&e.success===true);
 test("failed meaningful contest generates eligible evidence",()=>f.success===false);
 test("uncommitted and paused turn rejected",()=>A.adapt({...envelope(win),committed:false}).length===0&&A.adapt({...envelope(win),complete:false}).length===0);
 test("local sandbox dice not accepted as atomic fixture evidence",()=>{let x=envelope(win);x.receipts=copy(x.receipts);x.receipts[0].authority="local_sandbox";return A.adapt(x).length===0});
 test("bad receipt total rejected",()=>{let x=envelope(win);x.receipts=copy(x.receipts);x.receipts[0].total++;return A.adapt(x).length===0});
 test("missing classification rejected",()=>A.adapt({...envelope(win),evidence:{}}).length===0);
 test("duplicate contest log row ignored",()=>{let x=envelope(win);x.log=[...x.log,...x.log];return A.adapt(x).length===1});
 test("flat successful and failed awards identical, 25 percent fractional credit",()=>{let s=A.award(A.newState("flat"),e).state;s=A.award(s,f).state;return s.xp16[A.canonical(["aero","grappling"])]===224&&s.cross16[A.canonical(["aero","martial_arts"])]===56});
 test("taper uses pre-event rank at crossing",()=>{let s=A.newState("taper");s.xp16[A.canonical(["aero","grappling"])]=95*16;let a=A.award(s,e);let b=A.award(a.state,f);return a.receipt.amount16===160&&a.receipt.postRank===5&&b.receipt.amount16===128});
 test("quarter routine XP retains sixteenth cross-credit",()=>{let s=A.award(A.newState("flat"),{...e,classification:"routine"});return s.receipt.amount16===28&&s.receipt.cross16===7});
 test("routine repetition capped at three in same context",()=>{let s=A.newState("flat");for(let i=0;i<3;i++)s=A.award(s,{...e,resolution:"r"+i,classification:"routine"}).state;return A.award(s,{...e,resolution:"r4",classification:"routine"}).code==="ROUTINE_CAP"});
 test("lifetime XP remains above cap, rank stays20",()=>{let s=A.newState("taper");s.xp16[A.canonical(["aero","grappling"])]=3620*16;let a=A.award(s,e);return a.receipt.postRank===20&&a.receipt.xpAfter16===3624*16});
 test("fixture pending snapshot roundtrip recovery exactly once",()=>{let s=A.begin(A.newState("flat"),e).state;let recovered=A.commit(copy(s));return recovered.ok&&A.award(recovered.state,e).duplicate&&A.commit(recovered.state).nothing});
 test("fixture pending nested alteration rejected",()=>{let s=A.begin(A.newState("flat"),e).state;s.pending.event.context="tampered";return A.commit(s).code==="INVALID_PENDING_HASH"});
 test("global owner conflict refuses candidate event",()=>{let s=A.newState("flat");s.owners[A.canonical([e.actor,e.resolution])]="other";return A.award(s,e).code==="PRIMARY_OWNER_CONFLICT"});
 test("distinct participants get distinct owner keys",()=>{let s=A.award(A.newState("flat"),e).state;return A.award(s,{...e,actor:"other"}).ok});
 test("compound creates one primary event and one technique practice unit",()=>{let r=realTurn([20,1],"pf001_compound"),q=A.adapt(envelope(r,"compound"))[0],a=A.award(A.newState("flat"),q);return a.ok&&a.receipt.practice16===16&&a.state.receipts.length===1});
 test("new learned technique rank1 at high parent rank",()=>{let s=A.newState("flat");s.xp16[A.canonical(["aero","grappling"])]=1623*16;return A.techniqueRank(s,"aero","pf001_throw",true)===1&&A.techniqueRank(s,"aero","pf001_throw",false)===0});
 const training={source:"pf001_verified_fixture",actor:"aero",exercise:"hour1",minutes:60,learned:["pf001_throw","pf001_ground"],allocations:[{technique:"pf001_throw",units16:48},{technique:"pf001_ground",units16:16}]};
 test("training shared four-unit cap and idempotency",()=>{let s=A.newState("flat");s.xp16[A.canonical(["aero","grappling"])]=1623*16;let t=A.training(s,training);return t.ok&&A.techniqueRank(t.state,"aero","pf001_throw",true)===2&&A.training(t.state,training).duplicate&&A.training(s,{...training,allocations:[{technique:"pf001_throw",units16:65}]}).code==="TRAINING_CAP"});
 test("training rejects unlearned or duplicate technique allocations",()=>{let s=A.newState("flat");return !A.training(s,{...training,learned:[]}).ok&&!A.training(s,{...training,allocations:[{technique:"pf001_throw",units16:16},{technique:"pf001_throw",units16:16}]}).ok});
 return {checks:out,pacing:{flat:A.pacing("flat"),taper:A.pacing("taper")}}
}
const XP=[0,11,30,57,96,149,218,305,413,544,700,884,1097,1343,1623,1940,2295,2693,3133,3620],PRACTICE=[0,3,7,11,15,22,29,36,43,50,64,78,92,106,120,146,172,198,224,250];
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),combat=require('./verify_combat.cjs');const paths={"mastery.js":"development/progression/mastery.js","adapters.js":"development/progression/adapters.js","test_progression.cjs":"development/progression/test_progression.cjs","telekinetic_control.v0.1.json":"development/progression/skills/telekinetic_control.v0.1.json","grappling.scaffold.v0.1.json":"development/progression/skills/grappling.scaffold.v0.1.json","scene_objects.json":"development/progression/fixtures/scene_objects.json","engine.js":"development/combat_slice/engine.js","catalog.json":"development/combat_slice/catalog.json","scenarios.json":"development/combat_slice/scenarios.json","campaign_overlay.js":"development/combat_slice/campaign_overlay.js","jedi_fundamentals.json":"campaigns/starwars_litrpg/creator/jedi_fundamentals.json"};const src=Object.fromEntries(Object.entries(paths).map(([n,p])=>[n,fs.readFileSync(path.join(__dirname,'../../',p),'utf8')]));const baseline=runLegacy(src,crypto),patched=runLegacy({...src,'mastery.js':masteryOverlay(src['mastery.js'])},crypto),result=newChecks(src,crypto,combat);console.log(JSON.stringify({baseline,patched,...result},null,2));if(baseline.exitCode||patched.exitCode||result.checks.some(x=>!x.pass))process.exitCode=1;}
module.exports={masteryOverlay,grapplingAuthority,newChecks,runLegacy};
