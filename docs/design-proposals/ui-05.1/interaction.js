"use strict";

const get = id => document.getElementById(id);
const {element, sample} = window.GenesisObjectRenderer;
const catalog = new Map(window.genesisObjects.objects.map(object => [object.key, object]));
const study = window.ThresholdStudy;
const params = new URLSearchParams(location.search);
const pad = get("threshold");
const drawer = get("bench-content");
const input = get("intent");
const sourceView = Object.hasOwn(study.modes, params.get("view")) ? params.get("view") : "dialogue";
const sourceCase = Object.hasOwn(study.scenarios, params.get("case")) ? params.get("case") :
  sourceView === "sequencer" ? "complex" : sourceView === "revision" ? "revision" : "interpreted";
const plan = study.scenarios[sourceCase];
const large = params.get("text") === "200";
let view = sourceView;
let expanded = false;
let choice = "";
const illustrated = {Speech:"talk",Inspect:"inspect",Assess:"inspect",Handle:"equip",Object:"equip",
  Movement:"move",Capability:"force",Action:"guard","Own words":"plan",Decision:"warning"};

if (large) pad.dataset.text = "large";
if (params.get("bounds") === "1") pad.dataset.bounds = "";
input.value = ["writing","proposals","sequencer","review","revision","approval"].includes(view) ? plan.intent : "";
const identity = get("identity");
if (!identity.childElementCount) identity.append(sample(catalog.get("token-player"),{width:34,mini:true,level:0}));

function icon(name) { return actionIcon(name, "pad-icon"); }
function art(name, options) { return sample(catalog.get(name), options); }

function button(title, className, act, glyph) {
  const node = element("button", className);
  node.type = "button";
  node.dataset.touch = title;
  if (glyph) node.append(icon(glyph));
  node.append(element("span", "", title));
  if (act) node.addEventListener("click", act);
  else node.setAttribute("aria-disabled", "true");
  return node;
}

function group(title, content) {
  const node = element("section", "review-group");
  node.append(element("h3", "part-label", title), content);
  return node;
}

function disclosure(title, content, open = false) {
  const details = element("details", "spool-detail");
  details.open = open;
  details.append(element("summary", "", title), content);
  return details;
}

function labelRow(label, value) {
  const node = element("p", "reading-meta");
  node.append(element("strong", "", label), element("span", "", value));
  return node;
}

function speech(who, tone, line) {
  const frame = element("figure", "spoken");
  frame.dataset.speaker = tone;
  const header = element("figcaption");
  header.append(icon("talk"), element("span", "", who));
  frame.append(header,element("blockquote", "", line));
  return frame;
}

function scenePane() {
  const node = element("div", "narrative-entry");
  node.append(element("p", "", "Lamplight spills across the threshold. Wick lowers the lantern and waits for you to speak."));
  const routes = element("div", "stage-links");
  routes.append(button("Speak to Wick", "", () => show("dialogue"), "talk"),
    button("Scene opportunities", "", () => show("context"), "inspect"));
  node.append(routes);
  return node;
}

function dialoguePane() {
  const node = element("div", "dialogue-pane");
  node.append(speech("Wick · Speaking", "npc", "“The lane’s gone quiet. Do you want me to keep the lantern up?”"));
  const recorded = speech("Aero · Recorded", "player", "“Keep the light low.”");
  const history = disclosure("Earlier in the scene", recorded);
  const rail = element("div", "reply-rail");
  for (const line of study.quotes) {
    const picking = button("“" + line + "”", "reply", () => {
      choice = line;
      for (const entry of rail.querySelectorAll("button")) entry.setAttribute("aria-pressed", String(entry === picking));
      get("choice-status").textContent = "Reply selected for review.";
      renderCore();
    }, "selected");
    picking.setAttribute("aria-pressed", String(line === choice));
    rail.append(picking);
  }
  node.append(group("Suggested replies",rail),history);
  const status = element("p", "choice-status", choice ? "Reply selected for review." : "");
  status.id = "choice-status";
  status.setAttribute("role", "status");
  node.append(status);
  return node;
}

function objectRow(item, treatment) {
  const row = element(treatment === "sequence" ? "details" : "article","action-object");
  row.dataset.treatment = treatment;
  if (item.status) row.dataset.appearance = item.status.toLowerCase().replaceAll(" ","-");
  const piece = element("span","action-shell");
  piece.setAttribute("aria-hidden","true");
  piece.append(art("ability",{width:treatment==="sequence" ? 32 : 42,layer:"housing"}),icon(illustrated[item.kind] || "plan"));
  const plate = element("div","action-read");
  const flag = element("p","action-meta");
  flag.append(element("span","",item.kind));
  if (item.status) flag.append(element("strong","action-status",item.status));
  plate.append(flag,element("h4","",item.title));
  if (item.target) plate.append(element("p","action-target",item.target));
  if (item.note) {
    if (treatment !== "sequence") plate.append(element("p","step-note",item.note));
  }
  if (item.cases) {
    const branch = element("div","conditional-rail");
    for (const [name, value] of item.cases) branch.append(labelRow(name,value));
    plate.append(branch);
  }
  if (treatment === "sequence") {
    const heading = element("summary","sequence-step-head");
    heading.setAttribute("aria-label","Inspect " + item.title);
    heading.append(piece,plate,element("span","section-chevron","⌄"));
    const tools = element("div","step-tools");
    if (item.note) tools.append(element("p","step-note",item.note));
    tools.append(button("Earlier","quiet-affordance"),button("Later","quiet-affordance"),button("Remove","quiet-affordance"));
    row.append(heading,tools);
  } else row.append(piece,plate);
  return row;
}

function list(items, treatment) {
  const node = element("div","action-list");
  for (const item of items) node.append(objectRow(item,treatment));
  return node;
}

function contextPane() {
  const node = element("div");
  const entries = window.GenesisConsoleAdapter?.opportunities(study.opportunities);
  node.append(element("p","bench-copy",entries?.summary || "Wick, the shed door and the cart are in the current scene."),
    list(entries?.items || study.opportunities,"opportunity"));
  return node;
}

function writingPane() {
  const node = element("div","write-context");
  if (choice) node.append(speech("Aero · Selected draft","player","“" + choice + "”"));
  else node.append(element("p","bench-copy","Describe what Aero says or does, in your own order."));
  node.append(element("p","writing-note","Quoted speech and the rest of your intention stay in your words."));
  return node;
}

function original(fallback) {
  const words = window.GenesisDatapadPolish?.originalWords(input.value, fallback) ?? (input.value.trim() || fallback);
  const line = element("p","original-words",words);
  line.dataset.original = "";
  return line;
}

function proposalPane() {
  const node = element("div");
  node.append(disclosure("Your original words",original(plan.intent)),
    element("p","bench-copy","Read as · Scene fixture"),
    list(study.proposals.filter(item => item.status !== "Unavailable"),"proposal"),
    disclosure("Unavailable in the context catalog",list(study.proposals.filter(item=>item.status==="Unavailable"),"proposal")));
  return node;
}

function groupedPlan(planData, editable) {
  const spine = element("div","sequence-spine");
  planData.groups.forEach((part,i) => {
    const rows = list(part.items,editable ? "sequence" : "review");
    const details = element("details","sequence-group");
    details.open = i === 0 || !editable;
    details.id = "sequence-" + (i + 1);
    const cap = element("summary","sequence-head");
    const seat = art("initiative",{width:39,label:String(i+1).padStart(2,"0"),level:.14});
    seat.classList.add("sequence-index");
    seat.setAttribute("aria-hidden","true");
    const words = element("span","sequence-title");
    words.append(element("small","","Sequence " + (i+1) + " · " + part.items.length + (part.items.length===1?" step":" steps")),
      element("strong","",part.name));
    cap.append(seat,words,element("span","section-chevron","⌄"));
    details.append(cap,rows);
    spine.append(details);
  });
  return spine;
}

function sequencePane() {
  const chosen = plan;
  const node = element("div");
  const legend = labelRow("Adding to","Sequence 1 · " + chosen.groups[0].name);
  legend.classList.add("sequence-legend");
  const readback = element("div","sequence-intro");
  const backing = art("combo-spine",{width:260,layer:"trim"});
  backing.classList.add("spine-underlay");
  backing.setAttribute("aria-hidden","true");
  const ports = element("div","sequence-ports");
  ports.setAttribute("aria-label","Inspect a sequence");
  chosen.groups.forEach((part,index) => {
    const port = button(String(index+1).padStart(2,"0"),"sequence-port",()=>{
      const target = get("sequence-" + (index+1));
      target.open = true;
      target.scrollIntoView({block:"nearest"});
    });
    port.setAttribute("aria-label","Inspect sequence " + (index+1) + " · " + part.name);
    ports.append(port);
  });
  readback.append(backing,legend,ports,groupedPlan(chosen,true));
  const add = button("Write another intention","bench-action",() => { show("writing"); input.focus(); },"plan");
  node.append(readback,add);
  return node;
}

function reviewPane(isApproval = false) {
  const node = element("div");
  if (isApproval) node.append(element("p","status-plate","Awaiting plan approval · before rolling"));
  node.append(disclosure("Your original words",original(plan.intent),true));
  const projected = element("p","step-note",plan.groups.flatMap(group=>group.items.map(item=>item.title)).join(" → "));
  node.append(disclosure("Proposed interpretation",projected),
    group("Selected plan",groupedPlan(plan,false)));
  if (sourceCase === "revision") node.append(element("p","status-plate","Needs revision · move to the cart before inspecting."));
  return node;
}

function revisionPane() {
  const current = study.scenarios.revision;
  const node = element("div");
  node.append(element("p","status-plate warning-plate","Needs revision · preflight"));
  node.append(disclosure("Your original words",original(current.intent),true),
    list(current.groups[0].items,"proposal"),
    group("Available prerequisite",list([{...study.opportunities[3],status:"Available"}],"opportunity")));
  return node;
}

function receiptPane() {
  const records = {
    submitted:["Plan submitted","The selected order is with the GM.","Awaiting processing"],
    syncing:["Resolution saved","Publication is pending. The earlier scene remains visible.","Synchronizing"],
    return:["Committed scene","Wick lowers the lantern. From inside the shed, the relay clicks again.","Return to the watch post"]
  };
  const [title,body,flag] = records[view];
  const node = element("article","commit-receipt");
  const badge = art(view === "return" ? "resolution" : "initiative",{
    width:view === "return" ? 240 : 52,
    label:view === "return" ? "Exchange resolved" : "02",
    level:.14, externalize:view==="return", mini:view!=="return"
  });
  if (view === "return") node.append(badge);
  node.append(element("p","part-label",flag),element("h3","",title),element("p","",body));
  if (view === "return") node.append(button("Continue reading","bench-action",() => show("reading"),"next"));
  return node;
}

const panels = {
  reading:scenePane, dialogue:dialoguePane, context:contextPane, writing:writingPane,
  proposals:proposalPane, sequencer:sequencePane, review:() => reviewPane(), revision:revisionPane,
  approval:() => reviewPane(true), submitted:receiptPane, syncing:receiptPane, return:receiptPane
};
const headings = {
  reading:["Scene","At the threshold"],dialogue:["Dialogue","Wick"],context:["Nearby","Scene opportunities"],writing:["Write","What do you intend?"],
  proposals:["Read as","Proposed actions"],sequencer:["Build","Turn Sequencer"],review:["Before commitment","Turn Plan Review"],
  revision:["Preflight","Revise the plan"],approval:["GM interpretation","Plan approval"],submitted:["Turn record","Submitted"],
  syncing:["Turn record","Synchronizing"],return:["Scene","Back at the threshold"]
};
const coreRoutes = {
  reading:() => { show("writing"); input.focus(); },
  dialogue:() => {
    window.GenesisDatapadPolish?.openReplyDraft(choice, input);
    show("writing");
  },
  context:() => show("proposals"),
  writing:() => show("proposals"), proposals:() => show("sequencer"),
  sequencer:() => show("review"), revision:() => show("sequencer"), return:() => show("reading")
};

function renderCore() {
  const reviewBlocked = view === "review" && sourceCase === "revision";
  const state = reviewBlocked ? "revision" : view;
  const [word,glyph,label,energy] = window.GenesisDatapadPolish?.coreCopy(state, choice) ?? study.core[state];
  const node = get("core");
  const interact = reviewBlocked ? () => show("revision") : coreRoutes[view];
  const press = button(label,"core-hit",interact);
  if (!interact) press.setAttribute("aria-label",label + " · visual specimen");
  else press.setAttribute("aria-label",label);
  press.replaceChildren(art("core-facet",{width:132,label:word,glyphName:glyph,sockets:true,
    level:energy==="active"?.88:.14,enlarged:large}));
  if (energy==="active") press.dataset.owner="core";
  node.replaceChildren(press);
  window.GenesisConsoleAdapter?.themeCore(node);
}

function show(next) {
  view = next;
  pad.dataset.view = view;
  setReadingWords();
  const [signal,title] = headings[view];
  get("bench-title").textContent = window.GenesisConsoleAdapter?.title(view) || title;
  get("bench-kicker").textContent = window.GenesisDatapadPolish?.kicker(view, sourceCase) ?? signal;
  get("bench-back").hidden = view==="reading";
  const isPlanning = ["proposals","sequencer","review","revision","approval","submitted","syncing"].includes(view);
  pad.dataset.density = isPlanning ? "plan" : ["dialogue","context"].includes(view) ? view : "world";
  get("intent-bar").hidden = isPlanning || view==="return";
  drawer.replaceChildren(panels[view]());
  drawer.scrollTop = 0;
  const presence = get("presence");
  presence.hidden = !["dialogue","context"].includes(view);
  presence.replaceChildren();
  if (!presence.hidden) presence.append(art(view==="dialogue"?"token-ally":"spatial-marker",{
    width:49,label:view==="dialogue"?"Wick":"Cart",level:.14}));
  renderCore();
  window.GenesisConsoleAdapter?.render({view, show, input, drawer});
}

function setReadingWords() {
  get("intent-label").textContent = view==="dialogue"?"Your own line":"Your intent";
  input.placeholder = view==="dialogue"?"What does Aero say?":"What do you do?";
}

function bindAccess(id, items) {
  const wing = get(id);
  for (const [label,glyph,route] of items) wing.append(button(label,"access",route ? () => show(route) : null,glyph));
}
if (!window.GenesisConsoleAdapter) {
  bindAccess("left-wing",[["Character","guard"],["Inventory","equip"]]);
  bindAccess("right-wing",[["Journal","plan"],["Plan","inspect","sequencer"]]);
}
get("bench-back").addEventListener("click",() => show("reading"));
get("entry-toggle").addEventListener("click", event => {
  expanded=!expanded;
  pad.dataset.entry=expanded?"open":"rest";
  event.currentTarget.setAttribute("aria-expanded",String(expanded));
  event.currentTarget.textContent=expanded?"Collapse entry":"Expand entry";
  window.GenesisConsoleAdapter?.entryExpanded(expanded);
  if (expanded) input.focus();
});
show(view);
