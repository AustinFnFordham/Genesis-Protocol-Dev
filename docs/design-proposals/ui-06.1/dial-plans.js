"use strict";

window.GenesisDialogueDialPlans = (() => {
  const point = (x, y, rx, ry, angle) => {
    const radians = angle * Math.PI / 180;
    return [x + rx * Math.cos(radians), y + ry * Math.sin(radians)]
      .map(value => Math.round(value * 100) / 100).join(",");
  };
  const arc = (rx, ry, a, b) => [a, (2*a+b)/3, (a+2*b)/3, b]
    .map(angle => point(180,104,rx,ry,angle));
  const polygon = points => "M"+points.join("L")+"Z";
  const line = points => "M"+points.join("L");

  function ringFacet(angle) {
    const start = angle - 34;
    const end = angle + 34;
    const outside = arc(173,98,start,end);
    const inside = arc(67,48,start+4,end-4).reverse();
    return {
      body:polygon([...outside,...inside]),
      bevel:polygon([...arc(163,89,start+3,end-3),...arc(79,58,start+6,end-6).reverse()]),
      rim:line(arc(169,94,start+3,end-3)),
      seam:line(arc(73,53,start+7,end-7)),
      lamp:line(arc(77,57,angle-13,angle+13))
    };
  }

  return {
    ring:{
      label:"Facet Ring", viewBox:[0,0,360,204], pageSize:5,
      mount:"M180 5 278 23 344 72 350 124 303 171 233 199 127 199 57 171 10 124 16 72 82 23Z",
      bearing:"M132 64 158 49 202 49 228 64 240 104 225 143 201 157 159 157 135 143 120 104Z",
      hub:[50,49],
      xy:[[50,14],[83,39],[77,76],[23,76],[17,39]],
      segments:[-90,-19,54,126,199].map(ringFacet)
    },
    arc:{
      label:"Lantern Arc", viewBox:[0,0,360,176], pageSize:4,
      mount:"M11 109 24 75 66 33 116 11 171 10 179 42 189 10 244 11 294 33 336 75 349 109 334 135 270 134 214 155 199 171 161 171 146 155 90 134 26 135Z",
      bearing:"M139 109 157 93 203 93 221 109 216 149 198 167 162 167 144 149Z",
      hub:[50,74],
      xy:[[30,21],[70,21],[17,62],[83,62]],
      segments:[
        {body:"M64 37 117 13 169 13 177 52 151 105 128 98Z",bevel:"M75 37 119 21 160 21 168 52 147 94 131 90Z",rim:"M71 36 118 16 163 16",seam:"M131 93 148 100 167 64",lamp:"M138 92 148 96 156 80"},
        {body:"M296 37 243 13 191 13 183 52 209 105 232 98Z",bevel:"M285 37 241 21 200 21 192 52 213 94 229 90Z",rim:"M289 36 242 16 197 16",seam:"M229 93 212 100 193 64",lamp:"M222 92 212 96 204 80"},
        {body:"M12 108 27 73 62 40 126 101 149 109 141 141 76 132 31 132Z",bevel:"M23 108 32 77 61 51 119 104 139 114 134 132 79 125 36 125Z",rim:"M19 105 29 75 59 44",seam:"M79 129 135 138 144 116",lamp:"M102 130 128 134"},
        {body:"M348 108 333 73 298 40 234 101 211 109 219 141 284 132 329 132Z",bevel:"M337 108 328 77 299 51 241 104 221 114 226 132 281 125 324 125Z",rim:"M341 105 331 75 301 44",seam:"M281 129 225 138 216 116",lamp:"M258 130 232 134"}
      ]
    }
  };
})();
