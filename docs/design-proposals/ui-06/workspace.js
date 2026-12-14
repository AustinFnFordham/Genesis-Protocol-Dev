"use strict";

(() => {
  const source = window.WorkspaceFixture;
  const dialogueStudy = window.GenesisDialogueStudy;
  const theme = window.GenesisConsoleTheme;
  const {element:el, sample} = window.GenesisObjectRenderer;
  const assets = new Map(window.genesisObjects.objects.map(object => [object.key, object]));
  const get = id => document.getElementById(id);
  const params = new URLSearchParams(location.search);
  const pad = get("threshold");
  const story = get("story-scroll");
  const rail = get("plan-scroll");
  const tray = get("context-tray");
  const singlePane = Boolean(get("turn-anchor").closest(".workspace-switch"));
  const speakInstrument = dialogueStudy && get("speak-instrument");
  const defaultCommand = speakInstrument ? [...get("command-instrument").querySelectorAll("[data-command-default]")] : [];
  const editor = get("configure");
  const art = (key, options) => sample(assets.get(key), options);
  const icon = name => actionIcon(name, "pad-icon");
  const captions = {speech:"Speech",action:"Act",move:"Movement",object:"Equipment",free:"Own words",branch:"Decision"};
  const glyph = {speech:"talk",action:"inspect",move:"move",object:"equip",free:"plan",branch:"warning"};
  const catalogByType = {speech:source.dialogue,action:source.options,move:source.movement,object:source.objects};
  const opportunity = (type, id) => catalogByType[type]?.find(item => item.id === id);
  const targetById = id => source.visible.find(record => record.id === id)?.short;
  const sceneContexts = ["complex","empty","conditional","revision","continuation","processing"];
  const caseName = sceneContexts.includes(params.get("case")) ? params.get("case") : "complex";
  const groups = caseName === "empty" ? [{id:"g0",label:"First sequence",steps:[]}] :
    source.plan.sequences.map(({label},index) => ({
      id:"g"+index, label, steps:source.plan.steps.filter(step => step.seq === index).map(step => ({...step}))
    }));
  const branchExample = {
    type:"branch", id:"branch-example",
    cases:[
      {when:"Wick confirms something is trapped inside",steps:[],after:"stop"},
      {when:"Wick gives credible information supporting opening the shed",steps:[{type:"action",option:"cut_chain"}],after:"continue"}
    ],
    otherwise:"stop"
  };
  if (caseName === "conditional") groups.splice(0,groups.length,{
    id:"g0",label:"Confirm what Wick knows",
    steps:[{id:"branch-speak",type:"speech",text:"Wick. Is something shut in there?",target:"wick"},structuredClone(branchExample)]
  });
  if (caseName === "revision") {
    const steps = groups[0].steps;
    [steps[2],steps[3]] = [steps[3],steps[2]];
  }
  if (caseName === "continuation") groups.splice(0,groups.length,{id:"g0",label:"Continue at the shed",steps:[]});

  const draft = {
    groups, active:groups[0].id, selected:caseName === "revision" ? "s4" : "",
    issue:caseName === "revision" ? "s4" : "", revised:false,
    pending:null, serial:0, continuationReady:caseName === "continuation"
  };
  const offsets = {story:0,rail:0};
  const speechDrafts = new Map();
  let mode = "reading";
  let backTo = "reading";
  let review = false;
  let insertion = null;
  let trayId = "";
  let editorReturn;
  let saving = false;
  let focusFrame;

  pad.dataset.ring = ["existing","none","mechanical"].includes(params.get("ring")) ? params.get("ring") : "mechanical";
  if (params.get("text") === "200") pad.dataset.text = "large";
  if (params.get("safe") === "34") pad.dataset.modeledSafe = "";
  if (params.get("bounds") === "1") pad.dataset.bounds = "";
  if (["off","all"].includes(params.get("lighting"))) pad.dataset.lighting = params.get("lighting");

  function button(text, fn, className="rail-button") {
    const node = el("button",className,text);
    node.type = "button";
    node.dataset.touch = text;
    if (fn) node.addEventListener("click",fn);
    else node.disabled = true;
    return node;
  }

  function say(message) {
    get("workspace-status").textContent = message;
  }

  function activeGroup() {
    return groups.find(group => group.id === draft.active);
  }

  function announceMode() {
    const reading = mode !== "build";
    get("narrative").toggleAttribute("data-collapsed", !reading);
    get("sequencer").toggleAttribute("data-collapsed", mode === "reading");
    if (singlePane) {
      get("narrative").hidden=!reading;
      get("sequencer").hidden=reading;
      get("read-anchor").hidden=reading;
      get("turn-anchor").hidden=!reading;
    }
    story.inert = !reading;
    rail.inert = mode === "reading";
    if (dialogueStudy) {
      if (!singlePane) {
        get("read-anchor").setAttribute("aria-pressed", String(mode === "reading"));
        get("turn-anchor").setAttribute("aria-pressed", String(mode === "build"));
        get("expand-read").setAttribute("aria-pressed", String(mode === "expanded"));
      }
      get("plan-action").hidden = !review || mode === "reading";
    } else {
      get("read-anchor").setAttribute("aria-pressed", String(reading));
      get("turn-anchor").setAttribute("aria-pressed", String(!reading));
      get("expand-read").textContent = mode === "expanded" ? "Restore view" : "Expand";
      get("expand-read").setAttribute("aria-expanded", String(mode === "expanded"));
      get("plan-action").textContent = reading ? "Build" : review ? "Edit order" : "Read scene";
    }
  }

  function changeMode(next) {
    if (next === mode) {
      announceMode();
      return;
    }
    if (mode !== "reading") offsets.rail = rail.scrollTop;
    if (mode !== "build") offsets.story = story.scrollTop;
    mode = next;
    pad.dataset.workspace = mode;
    pad.dataset.density = mode === "reading" ? "world" : "plan";
    announceMode();
    const restore = () => {
      if (mode !== "reading") rail.scrollTop = offsets.rail;
      if (mode !== "build") story.scrollTop = offsets.story;
    };
    cancelAnimationFrame(focusFrame);
    if (dialogueStudy) restore();
    else focusFrame = requestAnimationFrame(restore);
  }

  function expandReading() {
    if (mode === "expanded") changeMode(backTo);
    else {
      backTo = mode;
      changeMode("expanded");
    }
  }

  story.append(
    el("p","","Lamplight spills across the threshold. Wick lowers the lantern and waits for you to speak."),
    el("p","","At the dig crew’s shed, the chain is still across the door. Steel catches the lantern light at the hasp. Beyond the light, the rest of the lane goes dark."),
    el("blockquote","","“The lane’s gone quiet. Do you want me to keep the lantern up?”"),
    el("h3","","Along the silos"),
    el("p","","The welding cart stands against the left-hand silo. In the light you can make out a torch, hose, and two waist-high gas bottles. The cart is thirty-five feet away from the door."),
    el("p","","Farther back, the seam of Silo Three is welded and its door barred. Down the lane the shutters of the Grange are lit. Wick stays beside you with the lantern."),
    el("h3","","At the door"),
    el("p","","Aero has the lit blade in his right hand and the blaster in his left. Blade and lantern together reach ten to twenty feet. Work on the chain would throw sparks and carry sound."),
    el("p","source-note","Reading fixture · UI-05 dialogue and player-visible shed context.")
  );

  function stepName(step) {
    if (step.type === "branch") return "What Wick confirms";
    if (step.type === "speech") return step.option ? "Speak to Wick" : "Your line to Wick";
    return opportunity(step.type,step.option)?.label || "Your intention";
  }

  function originalWords(step) {
    return step.text ?? (step.type === "speech" ? opportunity(step.type,step.option)?.text : undefined);
  }

  function descriptiveLine(step) {
    const item = opportunity(step.type,step.option);
    if (step.type === "move") return item ? item.feet+" ft · "+(item.ends_at || source.position) : "";
    if (step.type === "speech") return targetById(step.target || "wick");
    if (step.target) return targetById(step.target);
    return item?.at ? targetById(item.at) : item?.detail;
  }

  function describeBranch(step) {
    const block = el("div","conditional-rail");
    for (const [index, choice] of step.cases.entries()) {
      const detail = choice.steps.length ? choice.steps.map(stepName).join(" → ") :
        "Do none of this";
      block.append(el("p","reading-meta",(index ? "Else if " : "If ")+choice.when),
        el("p","step-note",detail+(choice.after === "stop" ? " · stop and ask me" : "")));
    }
    block.append(el("p","reading-meta",step.otherwise === "stop" ? "Otherwise · stop and ask me" : "Otherwise · continue"));
    return block;
  }

  function renderFeedback() {
    const node = get("plan-feedback");
    node.replaceChildren();
    if (draft.issue) {
      const plate = el("div","status-plate warning-plate plan-message");
      plate.append(el("strong","",draft.revised ? "Prior preflight · recheck the draft" : "Needs revision"),
        el("p","","Move to the welding cart before inspecting the equipment."));
      plate.append(button("Inspect affected step",() => {
        if (review) {review=false; renderPlan();}
        draft.active = groups.find(group => group.steps.some(step => step.id === draft.issue)).id;
        draft.selected = draft.issue;
        renderPlan();
        const action = get("step-"+draft.issue);
        action.scrollIntoView({block:"nearest"});
        action.querySelector("summary").focus({preventScroll:true});
      }));
      node.append(plate);
    } else if (draft.revised) node.append(el("p","status-plate plan-message","Draft updated · awaiting preflight."));
    if (caseName === "processing") node.append(el("p","status-plate plan-message","Scene moved on before submission. Your draft is still here. Recheck the published context."));
    if (draft.continuationReady) {
      const plate = el("div","status-plate plan-message");
      plate.append(el("strong","","Not done yet"),el("p","","Wick doesn’t know. The cut was not done."));
      plate.append(el("p","step-note","Only if Wick says it was sealed to keep something out · Cut the shed’s chain."),
        el("p","step-note","Search around by eye."));
      plate.append(button("Continue in draft",() => {
        groups[0].steps.push(
          {id:"continue-cut", type:"action", option:"cut_chain", condition:{text:"Wick says it was sealed to keep something out"}},
          {id:"continue-search", type:"action", option:"search_dark"}
        );
        draft.continuationReady=false;
        renderPlan();
        say("Two unattempted activities loaded in the draft.");
      }));
      node.append(plate);
    }
  }

  function listStep(step, group, index) {
    const row = el("li","");
    const details = el("details","action-object");
    details.dataset.treatment = "sequence";
    details.id = "step-"+step.id;
    if (draft.issue === step.id) details.dataset.appearance="needs-revision";
    details.open = !review && draft.selected === step.id;
    const head = el("summary","sequence-step-head");
    const shell = el("span","action-shell");
    shell.append(art("ability",{width:33,layer:"housing"}),icon(glyph[step.type]));
    shell.setAttribute("aria-hidden","true");
    const ink = el("div","action-read");
    const meta = el("div","action-meta");
    meta.append(el("span","",String(index+1).padStart(2,"0")+" · "+captions[step.type]));
    if (draft.issue === step.id) meta.append(el("strong","action-status",draft.revised ? "Prior preflight" : "Needs revision"));
    ink.append(meta,el("h4","",stepName(step)));
    const copy = descriptiveLine(step);
    if (copy) ink.append(el("p","action-target",copy));
    head.append(shell,ink,el("span","section-chevron","⌄"));
    head.addEventListener("click",event => {
      event.preventDefault();
      const prior = get("step-"+draft.selected);
      if (prior && prior !== details) prior.open=false;
      details.open = !details.open;
      draft.selected = details.open ? step.id : "";
    });
    details.append(head);
    const detail = el("div","workspace-detail");
    if (originalWords(step) !== undefined) detail.append(el("p","original-words",originalWords(step)));
    const item = opportunity(step.type,step.option);
    if (item?.detail && item.detail !== copy) detail.append(el("p","",item.detail));
    if (step.condition) detail.append(el("p","reading-meta","Only if "+step.condition.text));
    if (step.type === "branch") detail.append(describeBranch(step));
    if (!review) {
      const tools = el("div","workspace-step-tools");
      const flat = groups.flatMap(section => section.steps);
      const position = flat.indexOf(step);
      const edit = button("Edit",event => startEdit(step.type,step.option,step,event.currentTarget));
      edit.dataset.edit = step.id;
      tools.append(edit,
        button("Earlier",position>0 ? () => reorder(group,index,-1,step) : null),
        button("Later",position<flat.length-1 ? () => reorder(group,index,1,step) : null),
        button("Insert after",event => {
          draft.active=group.id;
          insertion={group:group.id,after:step.id};
          showTray("act",event.currentTarget);
        }),
        button("Remove",() => {
          group.steps.splice(index,1);
          if (draft.selected === step.id) draft.selected="";
          if (draft.pending?.stepId === step.id) draft.pending=null;
          speechDrafts.delete(speechKey(step.option,step.id));
          markEdited();
          if (draft.issue === step.id) draft.issue="";
          renderPlan();
          get("plan-heading").focus({preventScroll:true});
          say("Activity removed.");
        }));
      detail.append(tools);
    }
    details.append(detail);
    row.append(details);
    return row;
  }

  function markEdited() {
    review=false;
    if (draft.issue) draft.revised=true;
  }

  function reorder(group,index,direction,step) {
    const destination = group.steps[index+direction];
    if (destination) [group.steps[index],group.steps[index+direction]]=[destination,step];
    else {
      const neighbor = groups[groups.indexOf(group)+direction];
      if (!neighbor) return;
      group.steps.splice(index,1);
      neighbor.steps.splice(direction < 0 ? neighbor.steps.length : 0,0,step);
      draft.active=neighbor.id;
    }
    markEdited();
    renderPlan();
    rail.querySelector("[data-edit='"+step.id+"']")?.focus({preventScroll:true});
    say("Activity moved "+(direction < 0 ? "earlier." : "later."));
  }

  function pickGroup(group) {
    draft.active=group.id;
    insertion=null;
    renderPlan();
    get("port-"+group.id).focus({preventScroll:true});
    say(group.label+" is the active sequence.");
  }

  function renderPlan() {
    const y = mode === "reading" ? offsets.rail : rail.scrollTop;
    const count = groups.reduce((sum,group) => sum+group.steps.length,0);
    get("draft-count").textContent = singlePane ? count || "" : count ? "Draft · "+count : "No draft";
    if (singlePane) get("turn-anchor").setAttribute("aria-label","Turn Sequencer"+(count ? " · "+count+" draft activities" : ""));
    get("plan-heading").textContent = review ? "Turn Plan Review" : "Turn Sequencer";
    get("plan-heading").tabIndex=-1;
    get("plan-kicker").textContent = review ? "Before submission" : "Draft";
    announceMode();
    renderFeedback();
    const ports = get("sequence-ports");
    ports.replaceChildren();
    if (!review) for (const [index, group] of groups.entries()) {
      const port = button(String(index+1).padStart(2,"0"),() => pickGroup(group),"sequence-port");
      port.id = "port-"+group.id;
      port.setAttribute("aria-label","Activate sequence "+(index+1)+" · "+group.label);
      port.setAttribute("aria-pressed", String(group.id === draft.active));
      ports.append(port);
    }
    const content = get("plan-content");
    const spine = el("div","sequence-spine workspace-stages");
    for (const [index,group] of groups.entries()) {
      const details = el("details","sequence-group");
      details.open = review || group.id === draft.active;
      const heading = el("summary","sequence-head");
      heading.append(art("initiative",{width:39,label:String(index+1).padStart(2,"0"),level:.14}));
      const words = el("span","sequence-title");
      words.append(el("small","",group.steps.length+" activities"+(group.id === draft.active && !review ? " · Active" : "")),el("strong","",group.label));
      heading.append(words,el("span","section-chevron","⌄"));
      if (!review) heading.addEventListener("click",event => { event.preventDefault(); pickGroup(group); });
      const list = el("ol","workspace-steps");
      list.append(...group.steps.map((step,i) => listStep(step,group,i)));
      details.append(heading,list);
      if (!group.steps.length) details.append(el("p","plan-empty","Add a scene choice or write an intention."));
      spine.append(details);
    }
    content.replaceChildren(spine);
    const tools = get("plan-tools");
    tools.replaceChildren();
    if (!review) {
      tools.append(button("New sequence",() => {
        const group = {id:"local-group-"+(++draft.serial),label:"Sequence "+(groups.length+1),steps:[]};
        groups.push(group);
        pickGroup(group);
      }),button("Add decision",event => startEdit("branch",null,null,event.currentTarget)));
      if (draft.pending) tools.prepend(button("Resume activity",event => reopenEditor(event.currentTarget)));
    }
    if (mode !== "reading") rail.scrollTop=y;
    renderCore(count);
  }

  const trays = {
    speak:{label:"Speak",glyph:"talk",title:"Wick",rows:source.dialogue,types:["speech"]},
    act:{label:"Act",glyph:"force",title:"Nearby activities",rows:[
      opportunity("object","holster_blaster"),opportunity("action","signal_wick"),opportunity("action","force_sense")
    ],types:["object","action","action"]},
    skill:{label:"Skill",glyph:"inspect",title:"Observe and assess",rows:source.options.filter(item =>
      ["inspect_cart","study_silo","search_dark"].includes(item.id)),types:["action"]},
    move:{label:"Move",glyph:"move",title:"Movement destinations",rows:source.movement,types:["move"]}
  };
  const trayButtons = {};
  let trayReturn;
  let speakOffsets;
  let disposeCommand;

  function commandConfiguration(configuration) {
    if (!speakInstrument) return;
    const mounted=Boolean(configuration);
    const scrollers=[story,rail].filter(node=>!node.inert);
    const offsets=scrollers.map(node=>[node,node.scrollTop]);
    pad.dataset.console=configuration || "default";
    for (const region of defaultCommand) region.hidden=mounted;
    speakInstrument.hidden=!mounted;
    for (const [node,position] of offsets) {
      const before=speakOffsets?.get(node);
      node.scrollTop=!mounted && before && Math.abs(position-before.mounted)<2 ? before.rest : position;
    }
    speakOffsets=mounted ? new Map(offsets.map(([node,rest])=>[node,{rest,mounted:node.scrollTop}])) : undefined;
  }

  function closeTray(restore=true) {
    tray.hidden=true;
    if (trayId && speakInstrument && !speakInstrument.hidden) {
      commandConfiguration(false);
      disposeCommand?.();
      disposeCommand=undefined;
      speakInstrument.replaceChildren();
    }
    if (trayId) trayButtons[trayId].setAttribute("aria-expanded","false");
    trayId="";
    if (restore) trayReturn?.focus({preventScroll:true});
  }

  function showTray(id,trigger) {
    if (trayId === id && trayReturn === trigger) {closeTray(); return;}
    closeTray(false);
    trayId=id;
    trayReturn=trigger;
    const spec=trays[id];
    trayButtons[id].setAttribute("aria-expanded","true");
    get("tray-title").textContent=spec.title;
    const group=activeGroup();
    get("tray-seat").textContent=insertion ? "Insert in "+group.label : "Add to "+group.label;
    const choices=get("tray-choices");
    choices.replaceChildren();
    if (speakInstrument) {
      const shared={
        container:speakInstrument, rows:spec.rows,
        placement:get("tray-seat").textContent,
        sequence:{number:groups.indexOf(group)+1,label:group.label},
        back:() => closeTray()
      };
      if (id === "speak") {
        dialogueStudy.render({
          ...shared, partner:targetById("wick"),
          add:item => addTrayChoice("speech",item,group),
          configure:(item,trigger) => startEdit("speech",item.id,null,trigger),
          write:trigger => startEdit("speech",null,null,trigger)
        });
      } else {
        disposeCommand=dialogueStudy.renderCommand({
          ...shared, id, title:spec.title,
          choose:(item,index,trigger) => {
            const type=spec.types[index] || spec.types[0];
            if (item.id === "inspect_cart") startEdit(type,item.id,null,trigger);
            else addTrayChoice(type,item,group);
          },
          write:id === "act" ? trigger => startEdit("free",null,null,trigger) : undefined
        });
      }
      commandConfiguration(id);
      speakInstrument.querySelector(".return-command").focus({preventScroll:true});
      return;
    }
    for (const [index,item] of spec.rows.entries()) {
      const type=spec.types[index] || spec.types[0];
      const detail=item.approach || (type === "move" ? item.feet+" ft" :
        item.id === "inspect_cart" ? "Investigation · configure target" : item.detail);
      const choice=button("",event => {
        if (item.id === "inspect_cart") startEdit(type,item.id,null,event.currentTarget);
        else addTrayChoice(type,item,group);
      },"tray-option");
      const ink=el("span","",item.label || item.text);
      if (detail) ink.append(el("small","",detail));
      choice.append(icon(glyph[type]),ink);
      choices.append(choice);
    }
    if (id === "speak") choices.append(button("Write your own line",event => startEdit("speech",null,null,event.currentTarget)));
    if (id === "act") {
      const nearby=el("p","tray-note","Nearby · "+source.visible.filter(item => ["shed_door","welding_cart","middle_silo"].includes(item.id))
        .map(item=>item.short+" "+item.distance_ft+" ft").join(" · "));
      choices.append(nearby,button("Write an intention",event => startEdit("free",null,null,event.currentTarget)));
    }
    revealTray(choices);
  }

  function revealTray(choices) {
    tray.hidden=false;
    choices.scrollTop=0;
    get("close-tray").focus({preventScroll:true});
  }

  function addTrayChoice(type,item,group) {
    const step={id:"local-"+(++draft.serial),type,option:item.id};
    if (type === "speech") step.target="wick";
    insertStep(step,group,insertion?.after);
    draft.selected=step.id;
    completeAdd("Added to "+group.label+".");
  }

  function insertStep(step,group,after) {
    const position = after === "start" ? 0 : after && group.steps.some(item => item.id === after)
      ? group.steps.findIndex(item => item.id === after)+1 : group.steps.length;
    group.steps.splice(position,0,step);
  }

  function completeAdd(message) {
    insertion=null;
    markEdited();
    closeTray(false);
    changeMode("build");
    renderPlan();
    say(message);
    requestAnimationFrame(() => {
      const row=get("step-"+draft.selected);
      if (row) {
        row.scrollIntoView({block:"nearest"});
        row.querySelector("summary").focus({preventScroll:true});
      }
    });
  }

  function createEditor(type, option, step) {
    const originalGroup=groups.find(group=>group.steps.includes(step));
    const group=originalGroup || activeGroup();
    const position=originalGroup ? group.steps.indexOf(step) : -1;
    const seed=step || {};
    return {
      type, option, stepId:seed.id, group:group.id,
      after:position === 0 ? "start" : position > 0 ? group.steps[position-1].id : insertion?.after || "",
      target:seed.target || "",
      words:seed.text ?? (type === "speech" ? opportunity(type,option)?.text || "" : ""),
      condition:seed.condition?.text || "",
      first:seed.cases?.[0]?.when || "",
      second:seed.cases?.[1]?.when || "",
      otherwise:seed.otherwise || "stop",
      cases:seed.cases
    };
  }

  function speechKey(option,stepId) {
    return stepId ? "step:" + stepId : "option:" + (option || "custom");
  }

  function startEdit(type,option,step,trigger) {
    if (!draft.pending || draft.pending.type !== type || draft.pending.option !== option || draft.pending.stepId !== step?.id) {
      const retained = dialogueStudy && type === "speech" ? speechDrafts.get(speechKey(option,step?.id)) : undefined;
      draft.pending=retained || createEditor(type,option,step);
    }
    if (dialogueStudy && type === "speech") {
      draft.pending.target ||= "wick";
      speechDrafts.set(speechKey(option,step?.id),draft.pending);
    }
    reopenEditor(trigger);
  }

  function reopenEditor(trigger) {
    const mountedCommand = speakInstrument && trayId;
    editorReturn=trayId && !mountedCommand ? trayButtons[trayId] : trigger;
    if (!mountedCommand) closeTray(false);
    drawEditor();
    editor.showModal();
    if (mountedCommand) speakInstrument.inert=true;
    const selector = editor.hasAttribute("data-speech-study") ? "#config-words:not([readonly]), .speech-placement summary" : "select,textarea";
    get("activity-fields").querySelector(selector)?.focus({preventScroll:true});
  }

  function drawEditor() {
    const config = draft.pending;
    const fields = get("activity-fields");
    const speech = dialogueStudy && config.type === "speech";
    editor.toggleAttribute("data-speech-study",Boolean(speech));
    fields.replaceChildren();
    const item=opportunity(config.type,config.option);
    get("configure-title").textContent=config.type === "free" ? "Write an intention" :
      config.type === "speech" ? "Speak to Wick" : config.type === "branch" ? "Decision and fallback" : item.label;
    get("save-activity").textContent=config.stepId ? "Update activity" : "Add activity";
    if (!speech) fields.append(el("p","reading-meta","Actor · "+source.actor));
    if (item?.detail) fields.append(el("p","",item.detail));
    if (item?.approach && !speech) fields.append(el("p","reading-meta","Published approach · "+item.approach));
    if (config.option === "inspect_cart") {
      fields.append(el("p","status-plate","Prerequisite · Be at the welding cart. It is 35 ft away in the published starting context."));
      fields.append(el("p","","Intended plan entry · availability is checked at preflight."));
    }

    function field(name,control,caption) {
      control.name=name;
      control.id="config-"+name;
      const wrapper=el("label","",caption);
      wrapper.append(control);
      fields.append(wrapper);
      return control;
    }

    function select(name,caption,options,required=false) {
      const control=field(name,el("select",""),caption);
      options.forEach(([value,text]) => control.add(new Option(text,value)));
      control.value=config[name];
      control.required=required;
      control.addEventListener("change",() => {config[name]=control.value;});
      return control;
    }

    function text(name,caption,required=false) {
      const control=field(name,el("textarea",""),caption);
      control.value=config[name];
      control.required=required;
      control.addEventListener("input",() => {config[name]=control.value;});
      return control;
    }

    if (config.option === "inspect_cart" || config.type === "speech") {
      const id=config.type === "speech" ? "wick" : "welding_cart";
      select("target","Target",[["","Choose target"],[id,targetById(id)]],true);
    }
    if (config.type === "branch") {
      text("first","If you observe",true);
      text("second","Else if you observe");
      select("otherwise","Otherwise",[["stop","Stop and ask me"],["continue","Continue the draft"]]);
    } else {
      text("words",config.type === "speech" ? "Original line" : config.type === "free" ? "Original intention" : "Your wording or flair",
        ["speech","free"].includes(config.type));
    }
    const chosen=select("group","Destination sequence",groups.map((group,index)=>[group.id,"Sequence "+(index+1)]),true);
    const destinationNote=el("p","sequence-choice-note");
    fields.append(destinationNote);
    const position=select("after","Position",[]);
    const positionNote=el("p","sequence-choice-note");
    fields.append(positionNote);
    function explainPosition() {
      const group=groups.find(group=>group.id===config.group);
      const anchor=group.steps.find(step=>step.id===config.after);
      positionNote.textContent=anchor ? "After "+stepName(anchor) : "";
      positionNote.hidden=!anchor;
    }
    function updatePositions() {
      const group=groups.find(group=>group.id===config.group);
      destinationNote.textContent=group.label;
      position.replaceChildren(new Option("End of sequence",""),new Option("Start of sequence","start"),
        ...group.steps.map((step,index)=>step.id===config.stepId ? null : new Option("After step "+(index+1),step.id)).filter(Boolean));
      position.value=config.after;
      explainPosition();
    }
    chosen.addEventListener("change",() => {config.after="";updatePositions();});
    position.addEventListener("change",explainPosition);
    updatePositions();
    if (config.type !== "branch") {
      const disclosure=el("details","config-condition");
      disclosure.open=Boolean(config.condition);
      disclosure.append(el("summary","","Only if you observe (optional)"),text("condition","Observable fact").parentElement);
      fields.append(disclosure);
    }
    if (speech) dialogueStudy.refine({fields, config, item, partner:targetById("wick"), actor:source.actor,
      destinationNote, positionNote, save:get("save-activity")});
  }

  get("activity-form").addEventListener("submit",event => {
    event.preventDefault();
    const config=draft.pending;
    const existing=groups.find(group=>group.steps.some(step=>step.id===config.stepId));
    const target=groups.find(group=>group.id===config.group);
    const original=existing?.steps.find(step=>step.id===config.stepId);
    const step={...original,id:config.stepId || "local-"+(++draft.serial),type:config.type};
    if (config.option) step.option=config.option;
    if (config.target) step.target=config.target;
    if (config.words || ["free","speech"].includes(config.type)) step.text=config.words;
    else delete step.text;
    if (config.condition.trim()) step.condition={text:config.condition};
    else delete step.condition;
    if (config.type === "branch") {
      step.cases=[config.first,config.second].filter(value=>value.trim()).map((when,i)=>({
        when,steps:config.cases?.[i]?.steps || [], after:config.cases?.[i]?.after || "stop"
      }));
      step.otherwise=config.otherwise;
    }
    if (existing) existing.steps.splice(existing.steps.findIndex(item=>item.id===step.id),1);
    insertStep(step,target,config.after);
    draft.active=target.id;
    draft.selected=step.id;
    if (dialogueStudy && config.type === "speech") speechDrafts.delete(speechKey(config.option,config.stepId));
    draft.pending=null;
    saving=true;
    editor.close();
    completeAdd((existing ? "Updated in " : "Added to ")+target.label+".");
  });

  editor.addEventListener("close",() => {
    if (speakInstrument) speakInstrument.inert=false;
    if (!saving) {
      renderPlan();
      if (editorReturn?.isConnected) editorReturn.focus({preventScroll:true});
      else get("plan-action").focus({preventScroll:true});
      say("Activity configuration kept. Resume it in the turn draft.");
    }
    saving=false;
  });

  function renderCore(count) {
    const editing = mode === "build";
    const inspectingIssue = editing && review && draft.issue && !draft.revised;
    const state = inspectingIssue ? "Revise" : editing && review ? "Submit" : count && editing ? "Review" : "Write";
    const core=button("",state === "Submit" ? null : () => {
      if (state === "Review") {
        review=true;
        renderPlan();
        get("plan-heading").focus({preventScroll:true});
      } else if (state === "Revise") get("plan-feedback").querySelector("button").click();
      else startEdit("free",null,null,get("core").querySelector("button"));
    },"core-hit");
    const full={Write:"Write unrestricted intent",Review:"Review the ordered plan",Revise:"Revise the affected step",Submit:"Submit Plan · visual specimen"}[state];
    core.setAttribute("aria-label",full);
    core.append(art("core-facet",{width:132,label:state,glyphName:state === "Submit" ? "submit" : "review",sockets:true,
      level:.88,enlarged:pad.dataset.text==="large"}));
    get("core").replaceChildren(core);
    theme.themeCore(core);
  }

  for (const [index,[id,spec]] of Object.entries(trays).entries()) {
    const control=theme.key({label:spec.label,glyph:spec.glyph,side:index<2?"left":"right",action:event=>showTray(id,event.currentTarget)});
    control.setAttribute("aria-controls",speakInstrument ? "speak-instrument" : "context-tray");
    control.setAttribute("aria-expanded","false");
    trayButtons[id]=control;
    get(index<2?"left-wing":"right-wing").append(control);
  }
  get("left-wing").setAttribute("aria-label","Speech and action");
  get("right-wing").setAttribute("aria-label","Skills and movement");
  get("read-anchor").addEventListener("click",() => {
    closeTray(false); changeMode("reading"); renderPlan();
    if (singlePane) get("turn-anchor").focus({preventScroll:true});
  });
  get("turn-anchor").addEventListener("click",() => {
    closeTray(false); changeMode("build"); renderPlan();
    if (singlePane) get("read-anchor").focus({preventScroll:true});
  });
  if (dialogueStudy) {
    get("expand-read")?.addEventListener("click",() => {closeTray(false); changeMode("expanded"); renderPlan();});
    get("plan-action").addEventListener("click",() => {review=false; changeMode("build"); renderPlan();});
  } else {
    get("expand-read").addEventListener("click",() => {expandReading();renderPlan();});
    get("plan-action").addEventListener("click",() => {
      if (mode !== "build") changeMode("build");
      else if (review) review=false;
      else changeMode("reading");
      renderPlan();
    });
  }
  get("close-tray").addEventListener("click",() => closeTray());
  get("close-configure").addEventListener("click",() => editor.close());
  for (const surface of [tray,speakInstrument].filter(Boolean)) surface.addEventListener("keydown",event => {
    if (event.key === "Escape") {event.preventDefault();closeTray();}
  });

  const avatar=get("avatar");
  const access=get("character-access");
  const closeAccess=get("close-character");
  for (const [title,caption,mark] of [
    ["Character","Identity and attributes","guard"],["Inventory","Equipment and carried items","equip"],
    ["Abilities","Powers and available capabilities","force"],["Conditions","Active conditions","warning"],
    ["Journal","Scene and campaign record","plan"],["Progression","Levels and features","selected"]
  ]) {
    const row=el("li","character-port");
    const ink=el("span","character-port-ink");
    ink.append(el("strong","",title),el("small","",caption));
    row.append(icon(mark),ink);
    get("character-sections").append(row);
  }
  avatar.addEventListener("click",() => {
    closeTray(false);
    access.showModal();
    avatar.setAttribute("aria-expanded","true");
    closeAccess.focus();
  });
  access.addEventListener("close",() => {
    avatar.setAttribute("aria-expanded","false");
    avatar.focus({preventScroll:true});
  });

  const availableModes=singlePane ? ["reading","build"] : ["reading","build","expanded"];
  const initialMode=availableModes.includes(params.get("view")) ? params.get("view") : "reading";
  pad.dataset.workspace="reading";
  pad.dataset.density="world";
  changeMode(initialMode);
  commandConfiguration(false);
  renderPlan();
  if (params.has("tray") && trays[params.get("tray")]) trayButtons[params.get("tray")].click();
  if (params.get("overlay") === "inspect") startEdit("action","inspect_cart",null,trayButtons.skill);
  if (params.get("overlay") === "speak") startEdit("speech",null,null,trayButtons.speak);
  if (params.get("overlay") === "character") avatar.click();
})();
