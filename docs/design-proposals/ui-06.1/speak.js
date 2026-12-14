"use strict";

window.GenesisDialogueStudy = (() => {
  const {element:el,sample} = window.GenesisObjectRenderer;
  const svgNS = "http://www.w3.org/2000/svg";
  const params = new URLSearchParams(location.search);
  const plans = window.GenesisDialogueDialPlans;
  const candidate = Object.hasOwn(plans,params.get("dial")) ? params.get("dial") : "ring";
  const plan = plans[candidate];
  const ally = window.genesisObjects.objects.find(object => object.key === "token-ally");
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
    img.append(definitions,svg("path",{d:plan.mount,class:"dial-casing","data-plane":"mount"}),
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

  function render({container, rows, partner, add, configure, write}) {
    const panel=el("div","speak-deck");
    panel.dataset.candidate=candidate;
    panel.dataset.layer=params.get("layer") || "assembled";
    const meta=el("div","speak-meta");
    const identity=partnerMark(partner,30);
    const toggle=button("",() => {
      list=!list;
      if (!list && current()) page=Math.floor(rows.indexOf(current())/plan.pageSize);
      repaint();
      toggle.focus({preventScroll:true});
    });
    toggle.setAttribute("aria-controls","speak-suggestions");
    meta.append(identity,el("span","speak-count",rows.length+" suggested replies"),toggle);
    const body=el("div","speak-main");
    const stations=el("div","speak-stations");
    stations.id="speak-suggestions";
    const preview=el("div","speak-preview");
    preview.setAttribute("aria-live","polite");
    const footer=el("div","speak-footer");
    const compose=button("Write own",event => write(event.currentTarget));
    compose.setAttribute("aria-label","Write your own line");
    const config=button("Configure",event => configure(current(),event.currentTarget));
    config.setAttribute("aria-label","Configure selected reply");
    const confirm=button("Add reply",() => add(current()),"speech-control speech-primary");
    footer.append(compose,config,confirm);
    body.append(stations,preview);
    panel.append(meta,body,footer);
    container.append(panel);

    const current=()=>rows.find(row => row.id === selectedId);
    if (!current()) selectedId=rows[0]?.id || "";
    else page=Math.floor(rows.indexOf(current())/plan.pageSize);

    function register(node,row) {
      node.dataset.replyId=row.id;
      node.setAttribute("aria-label",(row.approach ? row.approach+". " : "")+row.text);
      if (!list) node.setAttribute("aria-controls","focused-reply");
      node.addEventListener("focus",() => update(row.id));
    }

    function update(id) {
      selectedId=id;
      for (const station of stations.querySelectorAll("[data-reply-id]")) {
        station.setAttribute("aria-pressed",String(station.dataset.replyId===id));
      }
      for (const segment of stations.querySelectorAll("[data-segment]")) {
        segment.toggleAttribute("data-focused",segment.dataset.response===id);
      }
      const row=current();
      preview.replaceChildren();
      if (row) {
        const heading=el("p","reply-reading-label");
        heading.append(glyph(row.approach),el("span","",row.approach || "Suggested reply"));
        preview.append(heading,el("blockquote","",row.text));
      }
      confirm.disabled=!row;
      config.disabled=!row;
    }
    preview.id="focused-reply";

    function choose(row) {
      update(row.id);
      if (!list) {
        const bottom=preview.getBoundingClientRect().bottom;
        if (bottom>body.getBoundingClientRect().bottom) {
          body.scrollTop+=bottom-body.getBoundingClientRect().bottom;
        }
      }
    }

    function repaint() {
      toggle.textContent=list?"Dial":"All replies";
      toggle.setAttribute("aria-label",list?"Show dialogue dial":"Read all "+rows.length+" replies");
      toggle.setAttribute("aria-expanded",String(list));
      meta.classList.toggle("show-partner",list);
      panel.toggleAttribute("data-list",list);
      stations.replaceChildren();
      if (list) {
        for (const row of rows) {
          const choice=button("",() => choose(row),"reply-list-row");
          const ink=el("span","reply-list-ink");
          ink.append(el("span","reply-list-approach",row.approach || "Suggested reply"),el("span","reply-list-text",row.text));
          choice.append(glyph(row.approach),ink);
          register(choice,row);
          stations.append(choice);
        }
      } else {
        const dial=el("div","speech-dial");
        const shown=rows.slice(page*plan.pageSize,(page+1)*plan.pageSize);
        dial.append(dialArt(plan,shown));
        const hub=partnerMark(partner);
        hub.classList.add("dial-hub");
        hub.style.setProperty("--x",plan.hub[0]+"%");
        hub.style.setProperty("--y",plan.hub[1]+"%");
        dial.append(hub);
        for (const [index,row] of shown.entries()) {
          const station=button("",() => choose(row),"dial-hit");
          station.append(glyph(row.approach),el("span","",row.approach || "Reply"));
          station.style.setProperty("--x",plan.xy[index][0]+"%");
          station.style.setProperty("--y",plan.xy[index][1]+"%");
          register(station,row);
          dial.append(station);
        }
        stations.append(dial);
        if (rows.length>plan.pageSize) {
          const pages=Math.ceil(rows.length/plan.pageSize);
          const next=button(page ? "Earlier replies" : "More replies",() => {
            page=(page+1)%pages;
            const incoming=rows[page*plan.pageSize];
            selectedId=incoming.id;
            repaint();
            stations.querySelector(".dial-hit")?.focus({preventScroll:true});
          });
          next.classList.add("more-replies");
          next.setAttribute("aria-label",page ? "Earlier replies" : "More replies · "+(rows.length-plan.pageSize)+" more");
          stations.append(next);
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
