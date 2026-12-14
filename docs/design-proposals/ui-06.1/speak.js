"use strict";

window.GenesisDialogueStudy = (() => {
  const {element:el,sample} = window.GenesisObjectRenderer;
  const params = new URLSearchParams(location.search);
  const assets = window.GenesisFittedAssets;
  const ally = window.genesisObjects.objects.find(object => object.key === "token-ally");
  const approaches = {
    investigative:"M4 12a4 4 0 1 0 8 0 4 4 0 0 0-8 0m7 3 4 4m0-12h4m-2-2v4",
    assertive:"M3 12h15m-5-5 5 5-5 5M3 7v10",
    empathetic:"M8 4 4 8v8l4 4m8-16 4 4v8l-4 4m-7-8h6",
    calming:"M4 8h16M7 12h10m-7 4h4",
    defiant:"m4 17 5-5H5l5-5m4 10 5-5h-4l5-5",
    custom:"m3 20 1-4L16 4l4 4L8 20zM13 7l4 4",
    reply:"M4 5h16v10H11l-5 4v-4H4z",
    holster:"M4 6h16v4H4zM9 10l-2 8h6l2-8",
    signal:"M12 9v9m-5-4 5 5 5-5M4 8l2 2M20 8l-2 2M12 3v2",
    sense:"M2 12s4-6 10-6 10 6 10 6-4 6-10 6-10-6-10-6zm10-2 2 2-2 2-2-2z",
    cart:"M3 7h2l2 9h12l2-7H6m3 10h.1m8 0h.1",
    silo:"M7 19V8c0-6 10-6 10 0v11M5 19h14m-9-4h4",
    search:"M5 8h14M5 12h10m-10 4h6m7 0 2 2",
    hold:"M8 6H4v4m12-4h4v4M4 14v4h4m8 0h4v-4m-8-3v2",
    door:"M5 19h14M7 19V5h10v14m-3-7h.01",
    add:"M12 4v16M4 12h16"

  };

  function glyph(name, css) {
    const ns="http://www.w3.org/2000/svg";
    const node=document.createElementNS(ns,"svg");
    node.setAttribute("viewBox","0 0 24 24");
    node.setAttribute("class",css);
    node.setAttribute("aria-hidden","true");
    const line=document.createElementNS(ns,"path");
    line.setAttribute("d",approaches[name] || approaches.reply);
    node.append(line);
    return node;
  }
  const desired={
    "left-1":"investigative","right-1":"assertive","left-2":"defiant",
    "right-2":"empathetic","left-3":"calming"
  };
  let selectedId="";
  let list=params.get("replies")==="list" || params.get("text")==="200";

  function button(words, fn, css="reading-action") {
    const node=el("button",css,words);
    node.type="button";
    node.dataset.touch=words;
    node.addEventListener("click",fn);
    return node;
  }

  function partnerMark(partner, width=34) {
    const node=el("span","speech-identity");
    const token=sample(ally,{width,mini:true,level:0});
    token.setAttribute("aria-hidden","true");
    node.append(token,el("span","",partner));
    return node;
  }

  function graphic(part) {
    const group=el("div","fitted-art");
    group.dataset.part=part.slug;
    group.setAttribute("aria-hidden","true");
    for (const plane of assets.layerOrder) {
      if (plane==="material") {
        const image=el("img","");
        image.src="fitted/"+part.material["2"].file;
        image.srcset="fitted/"+part.material["2"].file+" 2x, fitted/"+part.material["3"].file+" 3x";
        image.alt="";
        image.dataset.plane=plane;
        group.append(image);
      } else {
        const slot=document.createElement("template");
        slot.innerHTML='<svg xmlns="http://www.w3.org/2000/svg" viewBox="'+assets.viewBox.join(" ")+'" data-plane="'+plane+'">'+part.inline[plane]+"</svg>";
        group.append(slot.content);
      }
    }
    return group;
  }

  function hit(part,fn) {
    const node=button("",fn,"fitted-hit");
    const [,,width,height]=assets.viewBox;
    const [x,y,w,h]=part.touch;
    for (const [key,value] of Object.entries({x:x/width,y:y/height,w:w/width,h:h/height})) {
      node.style.setProperty("--"+key,(100*value)+"%");
    }
    for (const [key,[px,py]] of Object.entries({glyph:part.glyph,label:part.label})) {
      node.style.setProperty("--"+key+"-x",100*(px-x)/w+"%");
      node.style.setProperty("--"+key+"-y",100*(py-y)/h+"%");
    }
    return node;
  }

  function mountBoard(panel,board) {
    const chassis=el("div","fitted-chassis");
    const shell=el("div","assembly");
    shell.setAttribute("aria-hidden","true");
    chassis.append(shell,board);
    panel.append(chassis);
  }

  function render({container, rows, partner, placement, sequence, add, configure, write, back}) {
    const panel=el("div","speak-deck");
    panel.dataset.layer=params.get("layer") || "assembled";
    selectedId=rows.some(row=>row.id===selectedId) ? selectedId : rows[0]?.id || "";
    const current=()=>rows.find(row=>row.id===selectedId);
    const reader=el("div","speak-reader");
    const meta=el("div","reading-header");
    const approach=el("p","reply-reading-label");
    const toggle=button("",() => {
      list=!list;
      renderReplies();
      toggle.focus({preventScroll:true});
    });
    toggle.setAttribute("aria-controls","speak-reply-list");
    meta.append(approach,toggle);
    const preview=el("div","speak-preview");
    preview.id="focused-reply";
    preview.setAttribute("aria-label","Focused response");
    preview.setAttribute("aria-live","polite");
    preview.tabIndex=0;
    const replies=el("div","speak-reply-list");
    replies.id="speak-reply-list";
    const foot=el("div","reading-footer");
    const returnButton=button("‹ Back",back,"reading-action return-command");
    returnButton.setAttribute("aria-label","Return to command controls");
    const dest=sequence ? "Sequence "+String(sequence.number).padStart(2,"0")+" · "+sequence.label : placement;
    const configuration=button("Configure ›",event=>configure(current(),event.currentTarget));
    configuration.setAttribute("aria-label","Configure selected reply");
    foot.append(returnButton,el("p","speak-placement",dest),configuration);
    reader.append(meta,preview,replies,foot);

    const board=el("div","fitted-board");
    board.id="speak-suggestions";
    const assigned=new Set();
    const positions=[];
    const own=assets.parts.find(part=>part.slug==="right-3");
    for (const part of assets.parts) {
      if (part===own || part.side==="center") continue;
      const row=rows.find(item=>item.approach===desired[part.slug] && !assigned.has(item.id));
      if (row) assigned.add(row.id);
      positions.push({part,row});
    }
    for (const position of positions) {
      if (!position.row) {
        position.row=rows.find(item=>!assigned.has(item.id));
        if (position.row) assigned.add(position.row.id);
      }
    }

    const rendered=new Map();
    for (const part of assets.parts) {
      const art=graphic(part);
      board.append(art);
      const row=positions.find(position=>position.part===part)?.row;
      const control=hit(part,() => {
        if (part===own) write(control);
        else if (part.side==="center") add(current());
        else if (row) update(row.id);
      });
      control.dataset.position=part.slug;
      if (row) {
        control.classList.add("dial-hit");
        attachReply(control,row);
      }
      const graphicName=row ? row.approach : part===own ? "custom" : "reply";
      const symbol=glyph(graphicName,"fitted-glyph");
      symbol.dataset.socket="glyph";
      const approachLabel=row?.approach;
      const label=el("span","fitted-label",approachLabel ? approachLabel[0].toUpperCase()+approachLabel.slice(1) : part===own?"Own words":part.side==="center"?"Add reply":"");
      label.dataset.socket="label";
      control.append(symbol,label);
      if (part===own) control.setAttribute("aria-label","Write your own line");
      if (part.side==="center") {
        control.classList.add("fitted-core");
        control.setAttribute("aria-label","Add reply");
        control.append(el("span","fitted-partner",partner));
      }
      if (!row && part!==own && part.side!=="center") control.hidden=true;
      control.addEventListener("focus",()=>{art.dataset.focus="true";});
      control.addEventListener("blur",()=>{delete art.dataset.focus;});
      board.append(control);
      rendered.set(part.slug,{art,control});
    }
    panel.append(reader);
    mountBoard(panel,board);
    container.append(panel);

    function attachReply(node,row) {
      node.dataset.replyId=row.id;
      node.setAttribute("aria-label",(row.approach ? row.approach+". " : "")+row.text);
      node.setAttribute("aria-controls","focused-reply");
      node.addEventListener("focus",()=>update(row.id));
    }

    function update(id) {
      if (id!==selectedId) preview.scrollTop=0;
      selectedId=id;
      for (const choice of panel.querySelectorAll("[data-reply-id]")) {
        choice.setAttribute("aria-pressed",String(choice.dataset.replyId===id));
      }
      for (const {art,control} of rendered.values()) {
        art.toggleAttribute("data-selected",control.dataset.replyId===id);
      }
      const row=current();
      approach.textContent=row ? "Selected · "+(row.approach || "Reply") : partner;
      preview.replaceChildren();
      if (row) preview.append(el("blockquote","",row.text));
      configuration.disabled=!row;
      rendered.get("core").control.disabled=!row;
    }

    function renderReplies() {
      toggle.textContent=list?"Fitted controls":"All replies ↗";
      toggle.setAttribute("aria-expanded",String(list));
      toggle.setAttribute("aria-label",list?"Show fitted controls":"Read all "+rows.length+" replies");
      replies.hidden=!list;
      preview.hidden=list;
      panel.toggleAttribute("data-list",list);
      for (const control of board.querySelectorAll(".dial-hit")) control.inert=list;
      replies.replaceChildren();
      if (list) for (const row of rows) {
        const choice=button("",()=>update(row.id),"reply-list-row");
        const ink=el("span","reply-list-ink");
        ink.append(el("span","reply-list-approach",row.approach || "Suggested reply"),el("span","reply-list-text",row.text));
        choice.append(glyph(row.approach,"reply-list-glyph"),ink);
        attachReply(choice,row);
        replies.append(choice);
      }
      update(selectedId);
    }
    renderReplies();
  }


  const commandMarks={
    holster_blaster:["Holster blaster","holster"], signal_wick:["Signal Wick","signal"],
    force_sense:["Sense nearby","sense"], inspect_cart:["Inspect cart","cart"],
    study_silo:["Study Silo Three","silo"], search_dark:["Search by eye","search"],
    hold:["Hold at door","hold"], to_cart:["Welding cart","cart"],
    to_shed_door:["Shed door","door"], to_silo_door:["Silo Three","silo"]
  };

  function renderCommand({container,id,title,rows,choose,write,back}) {
    const choices=rows.map((item,index)=>({
      item,
      index,
      label:commandMarks[item.id]?.[0] || item.label,
      mark:commandMarks[item.id]?.[1] || "investigative",
      detail:id==="move" ? (item.feet ? item.feet+" ft" : "Hold position") : item.detail
    }));
    if (write) choices.push({label:"Own intent",mark:"custom"});
    const pad=container.closest("main");
    const slots=()=>choices.length<=4 ? 4 : choices.length<=6 || pad.clientWidth<420 ? 6 : 8;
    let capacity=slots();
    const panel=el("div","speak-deck contextual-deck");
    panel.dataset.layer=params.get("layer") || "assembled";
    panel.dataset.command=id;
    const reader=el("div","speak-reader");
    const toolbar=el("div","reading-header");
    const returnButton=button("‹ Back",back,"reading-action return-command");
    returnButton.setAttribute("aria-label","Return to command controls");
    const board=el("div","fitted-board");
    board.dataset.positions=capacity;
    board.id="command-suggestions";
    let list=params.get("text")==="200";
    let selected=0;
    const toggle=button("",()=>{
      list=!list;
      draw();
      toggle.focus({preventScroll:true});
    });
    toggle.setAttribute("aria-controls","command-option-list");
    toolbar.append(returnButton,el("p","reply-reading-label",title),toggle);
    const preview=el("div","speak-preview contextual-preview");
    preview.setAttribute("aria-live","polite");
    const listPanel=el("div","speak-reply-list");
    listPanel.id="command-option-list";
    const pages=el("nav","fitted-pages");
    pages.setAttribute("aria-label","Command pages");
    reader.append(toolbar,preview,listPanel,pages);
    panel.append(reader);
    mountBoard(panel,board);
    container.append(panel);

    function draw(focusPart) {
      const parts=assets.variants[capacity] || assets.parts;
      const visibleStart=Math.floor(selected/capacity)*capacity;
      board.dataset.positions=capacity;
      const current=choices[selected];
      const custom=current && !current.item;
      const needsEditor=current?.item?.id==="inspect_cart";
      toggle.textContent=list?"Fitted controls":"All options ↗";
      toggle.setAttribute("aria-expanded",String(list));
      listPanel.hidden=!list;
      preview.hidden=list;
      preview.replaceChildren();
      if (current) {
        preview.append(el("strong","",current.item?.label || "Write an intention"));
        if (current.detail) preview.append(el("span","",current.detail));
      }

      listPanel.replaceChildren();
      if (list) for (const [index,choice] of choices.entries()) {
        const entry=button("",()=>{
          selected=index;
          const scroll=listPanel.scrollTop;
          draw();
          listPanel.scrollTop=scroll;
          listPanel.children[index]?.focus({preventScroll:true});
        },"reply-list-row");
        entry.setAttribute("aria-pressed",String(index===selected));
        const words=el("span","reply-list-ink",choice.item?.label || "Write an intention");
        if (choice.detail) words.append(el("small","",choice.detail));
        entry.append(glyph(choice.mark,"reply-list-glyph"),words);
        listPanel.append(entry);
      }

      board.replaceChildren();
      for (const [index,part] of parts.entries()) {
        const art=graphic(part);
        board.append(art);
        const core=part.side==="center";
        const choice=choices[index+visibleStart];
        if (!core && (list || !choice)) continue;
        const control=hit(part,()=>{
          if (!core) {
            selected=index+visibleStart;
            draw(part.slug);
          } else if (custom) write(control);
          else if (current) choose(current.item,current.index,control);
        });
        control.dataset.position=part.slug;
        if (core) control.classList.add("fitted-core");
        const verb=custom?"Write":needsEditor?"Configure":id==="move"?"Add move":"Add to turn";
        const label=core?verb:choice.label;
        const symbol=glyph(core?(custom?"custom":needsEditor?"investigative":"add"):choice.mark,"fitted-glyph");
        symbol.dataset.socket="glyph";
        const ink=el("span","fitted-label",label);
        ink.dataset.socket="label";
        control.append(symbol,ink);
        if (core) {
          control.disabled=!current;
          control.setAttribute("aria-label",verb);
        } else {
          control.setAttribute("aria-label",choice.item?.label || "Write an intention");
          control.setAttribute("aria-pressed",String(index+visibleStart===selected));
          art.toggleAttribute("data-selected",index+visibleStart===selected);
        }
        control.addEventListener("focus",()=>art.setAttribute("data-focus",""));
        control.addEventListener("blur",()=>art.removeAttribute("data-focus"));
        board.append(control);
      }

      pages.hidden=list || choices.length<=capacity;
      pages.replaceChildren();
      if (!pages.hidden) {
        for (let index=0; index<choices.length; index+=capacity) {
          const pageNumber=index/capacity+1;
          const page=button(String(pageNumber),()=>{
            selected=index;
            draw();
            pages.children[pageNumber-1]?.focus({preventScroll:true});
          });
          page.setAttribute("aria-label","Page "+pageNumber);
          page.toggleAttribute("data-current",index===visibleStart);
          if (index===visibleStart) page.setAttribute("aria-current","page");
          pages.append(page);
        }
      }
      if (focusPart) board.querySelector('[data-position="'+focusPart+'"]').focus({preventScroll:true});
    }

    const observer=new ResizeObserver(()=>{
      const next=slots();
      if (capacity===next) return;
      capacity=next;
      draw();
    });
    observer.observe(pad);
    draw();
    return ()=>observer.disconnect();
  }

  function refine({fields,config,item,partner,actor,destinationNote,positionNote,save}) {
    const target=fields.querySelector("#config-target");
    const words=fields.querySelector("#config-words");
    const group=fields.querySelector("#config-group");
    const after=fields.querySelector("#config-after");
    const condition=fields.querySelector(".config-condition");
    const banner=el("div","speech-config-identity");
    banner.append(partnerMark(partner,34),el("span","",actor+" · Speaker"));
    const placement=el("details","speech-placement");
    const summary=el("summary","","Placement · "+destinationNote.textContent);
    placement.append(summary,target.parentElement,group.parentElement,destinationNote,after.parentElement,positionNote,condition);
    placement.open=Boolean(config.condition || config.after);
    group.addEventListener("change",() => {summary.textContent="Placement · "+destinationNote.textContent;});
    if (item) {
      words.readOnly=true;
      words.value=item.text;
      config.words=item.text;
      const line=el("div","speech-preview config-quote");
      line.classList.add("speak-preview");
      line.append(el("p","reply-reading-label",item.approach || "Published reply"),el("blockquote","",item.text));
      words.parentElement.hidden=true;
      fields.prepend(banner,line);
    } else {
      words.placeholder="What does Aero say?";
      fields.prepend(banner);
    }
    fields.append(placement);
    save.textContent=config.stepId ? "Update reply" : "Add reply";
  }

  return {render,renderCommand,refine};
})();
