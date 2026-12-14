"use strict";

window.GenesisDialogueStudy = (() => {
  const {element:el,sample} = window.GenesisObjectRenderer;
  const svgNS = "http://www.w3.org/2000/svg";
  const params = new URLSearchParams(location.search);
  const plans = window.GenesisDialogueDialPlans;
  const candidate = Object.hasOwn(plans,params.get("dial")) ? params.get("dial") : "ring";
  const plan = plans[candidate];
  const ally = window.genesisObjects.objects.find(object => object.key === "token-ally");
  const core = window.genesisObjects.objects.find(object => object.key === "core-facet");
  const approaches = {
    investigative:"M4 12a4 4 0 1 0 8 0 4 4 0 0 0-8 0m7 3 4 4m0-12h4m-2-2v4",
    assertive:"M3 12h15m-5-5 5 5-5 5M3 7v10",
    empathetic:"M8 4 4 8v8l4 4m8-16 4 4v8l-4 4m-7-8h6",
    calming:"M4 8h16M7 12h10m-7 4h4",
    defiant:"m4 17 5-5H5l5-5m4 10 5-5h-4l5-5"
  };
  let selectedId = "";
  let list = params.get("replies") === "list" || params.get("text") === "200";
  let page = 0;

  function svg(tag,attributes) {
    const node = document.createElementNS(svgNS,tag);
    for (const [name,value] of Object.entries(attributes)) node.setAttribute(name,value);
    return node;
  }

  function glyph(approach) {
    const icon = svg("svg",{viewBox:"0 0 24 24","aria-hidden":"true",class:"approach-glyph"});
    icon.append(svg("path",{d:approaches[approach] || "M4 5h16v10H11l-5 4v-4H4z"}));
    return icon;
  }

  function button(word, callback, css="speech-control") {
    const node = el("button",css,word);
    node.type = "button";
    node.dataset.touch = word;
    node.addEventListener("click",callback);
    return node;
  }

  function partnerMark(partner, width=43) {
    const node=el("span","speech-identity");
    const token=sample(ally,{width,mini:true,level:0});
    token.setAttribute("aria-hidden","true");
    node.append(token,el("span","",partner));
    return node;
  }

  function dialArt(plan, rows) {
    const img=svg("svg",{class:"dial-planes",viewBox:plan.viewBox.join(" "),"aria-hidden":"true"});
    const definitions=svg("defs",{});
    for (const [id,stops] of [
      ["dial-shell",[[0,"mid"],[.36,"base"],[1,"black"]]],
      ["dial-ceramic",[[0,"mid"],[.18,"base"],[.68,"deep"],[1,"black"]]],
      ["dial-well",[[0,"black"],[1,"base"]]]
    ]) {
      const gradient=svg("linearGradient",{id,x1:"0",x2:".12",y1:"0",y2:"1",gradientUnits:"objectBoundingBox"});
      for (const [offset,tone] of stops) gradient.append(svg("stop",{offset,class:"tone-"+tone}));
      definitions.append(gradient);
    }
    img.append(definitions,
      svg("path",{d:plan.mount,class:"dial-pocket","data-plane":"receiver"}),
      svg("path",{d:plan.mount,class:"dial-casing","data-plane":"mount"}),
      svg("path",{d:plan.bearing,class:"dial-bearing","data-plane":"bearing"}));
    for (const [index,shape] of plan.segments.entries()) {
      const deck=svg("g",{"data-segment":index,class:"dial-segment"});
      if (rows[index]) deck.dataset.response=rows[index].id;
      else deck.dataset.empty="";
      for (const [plane,name] of [["shadow","body"],["housing","body"],["well","bevel"],["trim","rim"],["seam","seam"],["emission","lamp"]]) {
        deck.append(svg("path",{d:shape[name],"data-plane":plane}));
      }
      img.append(deck);
    }
    return img;
  }

  function carrierArt() {
    const art=svg("svg",{class:"speak-carrier",viewBox:"0 0 360 220",preserveAspectRatio:"none","aria-hidden":"true"});
    const defs=svg("defs",{});
    const gradient=svg("linearGradient",{id:"speak-carrier-body",x1:"0",x2:".18",y1:"0",y2:"1"});
    for (const [offset,tone] of [[0,"mid"],[.26,"base"],[1,"black"]]) {
      gradient.append(svg("stop",{offset,class:"tone-"+tone}));
    }
    const brace=svg("g",{id:"speak-brace"});
    brace.append(
      svg("path",{d:"M0 40H22L49 66 69 102 45 151 74 191 63 211H0Z",class:"carrier-side"}),
      svg("path",{d:"M0 54H17L43 78 61 105 38 151 63 190 55 202H0Z",class:"carrier-recess"}),
      svg("path",{d:"M4 59H14L35 80 48 105M4 197H51L55 191 32 160",class:"carrier-seam"}),
      svg("path",{d:"M0 116H14L21 130 15 162H0Z",class:"carrier-pad"}),
      svg("path",{d:"M5 124H11M4 132H14M3 140H12M3 148H10",class:"carrier-seam"}),
      svg("circle",{cx:14,cy:76,r:2.5,class:"carrier-fastener"}),
      svg("circle",{cx:16,cy:182,r:2.5,class:"carrier-fastener"})
    );
    defs.append(gradient,brace);
    art.append(defs,
      svg("path",{d:"M0 29 20 13H55L71 28H289L305 13H340L360 29V42L335 56H283L264 47H96L77 56H25L0 43Z",class:"carrier-shoulder"}),
      svg("use",{href:"#speak-brace"}),
      svg("use",{href:"#speak-brace",transform:"translate(360 0) scale(-1 1)"}),
      svg("path",{d:"M138 121 158 103H202L222 121 218 173 229 191 213 208H147L131 191 142 173Z",class:"carrier-spine"}),
      svg("path",{d:"M142 186 151 199H209L218 186M151 192H209",class:"carrier-seam"}),
      svg("path",{d:"M47 211 62 191H121L140 205H220L239 191H298L313 211Z",class:"carrier-sill"}),
      svg("path",{d:"M5 212H61L84 205H120L139 213H221L240 205H276L299 212H355",class:"carrier-seam"})
    );
    return art;
  }


  function render({container, rows, partner, placement, add, configure, write, back}) {
    const panel=el("div","speak-deck");
    panel.dataset.candidate=candidate;
    panel.dataset.layer=params.get("layer") || "assembled";
    const reader=el("div","speak-reader");
    const meta=el("div","speak-meta");
    const tools=el("div","speak-reading-tools");
    const toggle=button("",() => {
      list=!list;
      if (!list && current()) page=Math.floor(rows.indexOf(current())/plan.pageSize);
      repaint();
      toggle.focus({preventScroll:true});
    });
    toggle.setAttribute("aria-controls","speak-reply-list");
    const next=button("",() => {
      page=(page+1)%Math.ceil(rows.length/plan.pageSize);
      selectedId=rows[page*plan.pageSize].id;
      repaint();
      dial.querySelector(".dial-hit")?.focus({preventScroll:true});
    });
    tools.append(next,toggle);
    const context=el("div","speak-context");
    const heading=el("p","reply-reading-label");
    context.append(heading,el("p","speak-placement",placement));
    meta.append(context,tools);
    const replies=el("div","speak-reply-list");
    replies.id="speak-reply-list";
    const preview=el("div","speak-preview");
    preview.id="focused-reply";
    preview.setAttribute("aria-live","polite");
    preview.setAttribute("aria-label","Focused response");
    preview.tabIndex=0;
    reader.append(meta,replies,preview);

    const bay=el("div","speak-bay");
    const toolbar=el("div","speak-footer");
    const returnButton=button("Back",back,"speech-control return-command");
    returnButton.setAttribute("aria-label","Return to command controls");
    const compose=button("Write own",event => write(event.currentTarget));
    compose.setAttribute("aria-label","Write your own line");
    const config=button("Configure",event => configure(current(),event.currentTarget));
    config.setAttribute("aria-label","Configure selected reply");
    const confirm=button("Add reply",() => add(current()),"speech-control speech-primary");
    toolbar.append(returnButton,compose,config,confirm);
    const dial=el("div","speech-dial");
    dial.id="speak-suggestions";
    bay.append(carrierArt(),toolbar,dial);
    panel.append(reader,bay);
    container.append(panel);

    const current=()=>rows.find(row => row.id === selectedId);
    if (!current()) selectedId=rows[0]?.id || "";
    else page=Math.floor(rows.indexOf(current())/plan.pageSize);

    function register(node,row) {
      node.dataset.replyId=row.id;
      node.setAttribute("aria-label",(row.approach ? row.approach+". " : "")+row.text);
      node.setAttribute("aria-controls","focused-reply");
      node.addEventListener("focus",() => update(row.id));
    }

    function update(id) {
      selectedId=id;
      for (const station of panel.querySelectorAll("[data-reply-id]")) {
        station.setAttribute("aria-pressed",String(station.dataset.replyId===id));
      }
      for (const segment of dial.querySelectorAll("[data-segment]")) {
        segment.toggleAttribute("data-focused",segment.dataset.response===id);
      }
      const row=current();
      preview.replaceChildren();
      heading.replaceChildren();
      if (row) {
        heading.append(glyph(row.approach),el("span","",row.approach || "Suggested reply"));
        preview.append(el("blockquote","",row.text));
      }
      preview.scrollTop=0;
      confirm.disabled=!row;
      config.disabled=!row;
    }

    function mountCore() {
      const hub=el("div","mounted-dialogue-core");
      hub.style.setProperty("--x",plan.hub[0]+"%");
      hub.style.setProperty("--y",plan.hub[1]+"%");
      const body=sample(core,{width:100,mini:true,sockets:true,level:.32});
      body.querySelector(".native")?.remove();
      body.setAttribute("aria-hidden","true");
      window.GenesisConsoleTheme.themeCore(body);
      hub.append(body,partnerMark(partner,27));
      return hub;
    }

    function repaint() {
      toggle.textContent=list?"Dial":"All replies";
      toggle.setAttribute("aria-label",list?"Show dialogue dial":"Read all "+rows.length+" replies");
      toggle.setAttribute("aria-expanded",String(list));
      panel.toggleAttribute("data-list",list);
      replies.hidden=!list;
      next.hidden=list || rows.length<=plan.pageSize;
      next.textContent=page ? "Earlier" : "More";
      next.setAttribute("aria-label",page ? "Earlier replies" : "More replies · "+(rows.length-plan.pageSize)+" more");
      replies.replaceChildren();
      dial.replaceChildren();
      const shown=rows.slice(page*plan.pageSize,(page+1)*plan.pageSize);
      dial.append(dialArt(plan,shown),mountCore());
      if (list) {
        for (const row of rows) {
          const choice=button("",() => update(row.id),"reply-list-row");
          const ink=el("span","reply-list-ink");
          ink.append(el("span","reply-list-approach",row.approach || "Suggested reply"),el("span","reply-list-text",row.text));
          choice.append(glyph(row.approach),ink);
          register(choice,row);
          replies.append(choice);
        }
      } else {
        for (const [index,row] of shown.entries()) {
          const station=button("",() => update(row.id),"dial-hit");
          station.append(glyph(row.approach),el("span","",row.approach || "Reply"));
          station.style.setProperty("--x",plan.xy[index][0]+"%");
          station.style.setProperty("--y",plan.xy[index][1]+"%");
          register(station,row);
          dial.append(station);
        }
      }
      update(selectedId);
    }

    repaint();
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

  return {render,refine};
})();
