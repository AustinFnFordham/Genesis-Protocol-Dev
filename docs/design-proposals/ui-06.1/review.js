"use strict";

(() => {
  const get=id=>document.getElementById(id);
  for (const [key,palette] of Object.entries(window.GenesisConsoleArt.tokens.palettes)) {
    get("theme").add(new Option(palette.label,key));
  }

  function render() {
    const [width,height]=get("size").value.split("x");
    const params=new URLSearchParams();
    for (const id of ["dial","theme","text","layer"]) params.set(id,get(id).value);
    const surface=get("surface").value;
    if (surface==="radial" || surface==="list") params.set("tray","speak");
    if (surface==="list") params.set("replies","list");
    if (surface==="custom") {
      params.set("tray","speak");
      params.set("overlay","speak");
    }
    if (get("bounds").checked) params.set("bounds","1");
    const href="screen.html?"+params;
    const frame=get("portrait-frame");
    frame.width=width;
    frame.height=height;
    frame.src=href;
    get("open-workspace").href=href;
  }

  for (const id of ["dial","size","theme","text","layer","surface","bounds"]) {
    get(id).addEventListener("change",render);
  }
  render();
})();
