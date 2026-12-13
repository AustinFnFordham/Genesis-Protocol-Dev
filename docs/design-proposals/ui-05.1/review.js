"use strict";

const study = window.ThresholdStudy;
const get = id => document.getElementById(id);
const {element,sample} = window.GenesisObjectRenderer;
const coreAsset = window.genesisObjects.objects.find(object => object.key === "core-facet");
const dieAsset = window.genesisObjects.objects.find(object => object.key === "die");
const view = get("view");
const planCase = get("case");
const size = get("size");
const text = get("text");
const bounds = get("bounds");
const frame = get("phone");
const figure = document.querySelector(".phone-figure");

function addOptions(node, entries) {
  for (const [value, name] of entries) {
    const option = element("option","",name);
    option.value=value;
    node.append(option);
  }
}

addOptions(view,Object.entries(study.modes));
addOptions(planCase,Object.entries(study.scenarios).map(([key,plan])=>[key,plan.label]));
view.value="dialogue";
planCase.value="dialogue";

function resized() {
  const r=frame.getBoundingClientRect();
  get("actual").value=Math.round(r.width)+" × "+Math.round(r.height);
}

function update() {
  planCase.disabled = !["writing","proposals","sequencer","review","approval"].includes(view.value);
  const [width,height]=size.value.split("x");
  figure.style.setProperty("--portrait-width",width+"px");
  figure.style.setProperty("--portrait-ratio",width+" / "+height);
  const opts=new URLSearchParams({view:view.value,case:planCase.value,text:text.value});
  if(bounds.checked) opts.set("bounds","1");
  const url="screen.html?"+opts;
  if(frame.getAttribute("src")!==url) frame.src=url;
  get("open").href=url;
  get("caption").textContent=study.modes[view.value];
  resized();
}

function stateLink(next, picked) {
  view.value=next;
  if(picked) planCase.value=picked;
  update();
  get("specimen").scrollIntoView({block:"start"});
}

view.addEventListener("change",()=>{
  const defaults={dialogue:"dialogue",context:"object",writing:"interpreted",proposals:"interpreted",sequencer:"complex",revision:"revision"};
  if(defaults[view.value]) planCase.value=defaults[view.value];
});
for (const setting of [view,planCase,size,text,bounds]) setting.addEventListener("change",update);
new ResizeObserver(resized).observe(frame);

const scenes=[
  ["reading","Intent entry","Invites unrestricted words."],
  ["writing","Read as","Opens the fixture interpretation."],
  ["proposals","Build","Shows selected proposals."],
  ["sequencer","Review","Keeps the order open for inspection."],
  ["review","Submit Plan","Scene commitment specimen."],
  ["approval","Approve plan","Optional post-submission GM review."],
  ["submitted","Submitted","Awaiting GM processing."],
  ["syncing","Publishing","Resolution saved. The scene still awaits publication."],
  ["return","Complete","The narrative receives the committed record."]
];
const combat=[
  ["combatSubmit","Submit plan · turn continues","Commitment from the combat verdict."],
  ["end","Submit and end turn","Distinct combat ending verdict."],
  ["roll","Authorized Roll","Isolated player checkpoint from the combat slice."]
];

function coreGallery(id,rows) {
  for (const [state,title,caption] of rows) {
    const [label,glyph,,light]=study.core[state];
    const card=element("article","mode-specimen");
    card.append(sample(coreAsset,{width:126,label,glyphName:glyph,sockets:true,level:light==="active"?.88:.14}),
      element("h4","",title),element("p","",caption));
    if(Object.hasOwn(study.modes,state)){
      const jump=element("button","mode-link","Inspect in portrait");
      jump.type="button";
      jump.addEventListener("click",()=>stateLink(state,state==="sequencer"?"complex":null));
      card.append(jump);
    }
    get(id).append(card);
  }
}
coreGallery("scene-cores",scenes);
coreGallery("combat-cores",combat);
const dieReceipt = element("article","mode-specimen");
dieReceipt.append(sample(dieAsset,{width:110,label:"17",level:0.14}),
  element("h4","","Recorded die"),
  element("p","","A fixed illustrative face on the published-result reading."));
get("combat-cores").append(dieReceipt);

const form=get("owner-form");
form.addEventListener("submit",event=>{
  event.preventDefault();
  const result=new FormData(form).get("decision");
  const body=["Genesis UI-05.1 · Visual review",result,"",get("owner-note").value.trim()].join("\n");
  const url=URL.createObjectURL(new Blob([body],{type:"text/plain;charset=utf-8"}));
  const download=element("a");
  download.href=url;
  download.download="genesis-ui-05-1-review.txt";
  download.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
  get("note-status").value="Visual review note prepared.";
});
update();
