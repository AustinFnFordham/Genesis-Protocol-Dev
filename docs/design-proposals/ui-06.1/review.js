"use strict";

(() => {
  const get=id=>document.getElementById(id);
  const captions={
    4:"Four positions give generous touch targets and leave two Speak choices outside the chassis.",
    6:"Six positions seat every published approach and Own words. The shortest side target is 45.95 CSS px at 320 px.",
    8:"Eight positions use the same chassis for comparison. Short targets fall to 33.64 CSS px at 320 px."
  };
  const parts=window.GenesisFittedAssets.parts;
  for (const [key,palette] of Object.entries(window.GenesisConsoleArt.tokens.palettes)) {
    get("theme").add(new Option(palette.label,key));
  }
  for (const [index,part] of parts.entries()) {
    get("wireframe").add(new Option(part.side==="center"?"Core":part.side+" · "+["upper","middle","lower"][part.row-1],index));
  }

  function render() {
    const [width,height]=get("size").value.split("x");
    const params=new URLSearchParams();
    for (const id of ["theme","text","layer"]) params.set(id,get(id).value);
    const surface=get("surface").value;
    if (surface!=="workspace") params.set("tray","speak");
    if (surface==="list") params.set("replies","list");
    if (surface==="custom") params.set("overlay","speak");
    if (get("bounds").checked) params.set("bounds","1");
    const href="screen.html?"+params;
    const frame=get("portrait-frame");
    frame.width=width;
    frame.height=height;
    frame.src=href;
    get("open-workspace").href=href;
  }

  function geometry() {
    const count=get("geometry-count").value;
    const kind=get("geometry-kind").value;
    const image=get("geometry-image");
    image.src="fitted/studies/"+count+"-"+kind+".svg";
    image.alt=count+" fitted positions · "+kind;
    get("geometry-caption").textContent=captions[count];
  }

  function wireframe() {
    const part=parts[Number(get("wireframe").value)];
    const image=get("wireframe-image");
    image.src="fitted/"+part.wireframe;
    image.alt=get("wireframe").selectedOptions[0].textContent+" wireframe";
  }

  for (const id of ["size","theme","text","layer","surface","bounds"]) get(id).addEventListener("change",render);
  for (const id of ["geometry-count","geometry-kind"]) get(id).addEventListener("change",geometry);
  get("wireframe").addEventListener("change",wireframe);
  render();
  geometry();
  wireframe();
})();
