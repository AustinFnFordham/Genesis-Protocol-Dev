"use strict";

(() => {
  const get = id => document.getElementById(id);
  const theme = window.GenesisConsoleTheme;
  const {element:el,sample} = window.GenesisObjectRenderer;
  const objects = new Map(window.genesisObjects.objects.map(object => [object.key,object]));
  const states = [
    ["Normal command","Review","Write or review a narrative plan."],
    ["Authorized request","Roll","Published example checkpoint · requesting actor Aero."],
    ["Die inside the housing","","Geometry visible. Result pending."],
    ["Recorded result","","Preserve faces, formula and published result."],
    ["Return to command","Review","Return to the published command state."]
  ];
  const dice = {
    d20:[{sides:20,face:"14"}],
    pair:[{sides:6,face:"4"},{sides:8,face:"7"}]
  };

  function renderDice() {
    theme.set(get("theme").value);
    const selected = dice[get("dice-set").value];
    const container = get("die-states");
    container.replaceChildren();
    const formula=selected.map(die=>"D"+die.sides).join(" + ");
    for (const [index,[heading,label,description]] of states.entries()) {
      const card = el("article","roll-card");
      const seat = el("div","roll-seat");
      const core = sample(objects.get("core-facet"),{width:140,label,glyphName:label?(index===1?"roll":"review"):undefined,
        sockets:true,level:index===1?.88:.14});
      if (!label) core.querySelector(".native")?.remove();
      theme.themeCore(core);
      seat.append(core);
      if (index===2 || index===3) {
        const stack=el("div","die-stack");
        stack.setAttribute("aria-hidden","true");
        for (const die of selected) {
          const face=el("div","die-face");
          if (die.sides===20) face.append(sample(objects.get("die"),{width:46,layer:"housing"}));
          else {
            const image=el("img","");
            image.src="art/d"+die.sides+".svg";
            image.alt="";
            face.append(image);
          }
          face.append(el("span","die-ink",index===3?die.face:"?"));
          stack.append(face);
        }
        seat.append(stack);
      }
      seat.setAttribute("aria-hidden","true");
      card.append(seat,el("h3","",heading),el("p","",description));
      if (index===1 || index===2) card.append(el("p","",formula));
      if (index===3) card.append(el("p","",formula+" · "+selected.map(die=>die.face).join(" + ")+" = "+
        selected.reduce((sum,die)=>sum+Number(die.face),0)+" · fixed fixture"));
      container.append(card);
    }
  }

  function renderFrame() {
    const [width,height]=get("size").value.split("x");
    const params=new URLSearchParams();
    for (const name of ["view","case","theme","text","ring","lighting"]) params.set(name,get(name).value);
    if (get("bounds").checked) params.set("bounds","1");
    if (get("surface").value) {
      const [surface,value]=get("surface").value.split(":");
      params.set(surface,value);
    }
    const url="screen.html?"+params;
    const frame=get("portrait-frame");
    frame.width=width;
    frame.height=height;
    frame.src=url;
    get("open-workspace").href=url;
  }

  for (const name of theme.names) get("theme").add(new Option(theme.tokens.palettes[name].label,name));
  for (const id of ["view","case","surface","theme","size","text","ring","lighting","bounds"]) {
    get(id).addEventListener("change",renderFrame);
  }
  get("theme").addEventListener("change",renderDice);
  get("dice-set").addEventListener("change",renderDice);
  renderDice();
  renderFrame();
})();
