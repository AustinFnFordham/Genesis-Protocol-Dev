"""Combined phone studio (owner, 2026-12-14): ONE self-contained HTML file (all images embedded) that opens in a phone
browser offline: 50 Star Wars gear sets + 12 gowns on every eligible character (3 views), 40 hairstyles, 8 expressions per
character, and the weapons / gear item library with icons and sex/species tags. Kept under the Drive connector's ~7 MB.

Images are pre-composited looks (not live layer stacks) so the whole library fits in one small file; the full-resolution
layers stay in the paperdoll tree / Drive zips. Private: upload only to the owner's Drive.
"""
import base64, io, json, os, sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import pd_sets_sw as SW
import pd_hair as HR
import pd_expr as EX

R = Path("E:/StarWars/visual-forge/paperdoll")
OUT = R / "assets" / "mobile"
CHARS = ["aero", "varon", "rassira", "togruta", "rhowarr"]
NAMES = {"aero": "Aero", "varon": "Varon", "rassira": "Rassira", "togruta": "Togruta", "rhowarr": "Rhowarr"}
SEX = {"aero": "M", "varon": "M", "rassira": "F", "togruta": "F", "rhowarr": "M"}
BASE_SEED = {"aero": 77003, "varon": 77002, "rassira": 77002, "togruta": 77001, "rhowarr": 77001}
VIEWS = ["front", "profileL", "rear"]
FIG_BOX = (232, 236, 792, 1012)          # same box for every character: relative heights stay true
FIG_W = int(os.environ.get("MS_FIG_W", 270))
BG = (236, 233, 226)
Q = int(os.environ.get("MS_Q", 62))
SIZE = {"n": 0}


def enc(im, q=Q, alpha=False):
    o = io.BytesIO()
    if alpha: im.save(o, "WEBP", quality=q, method=6)
    else: im.convert("RGB").save(o, "WEBP", quality=q, method=6)
    b = o.getvalue(); SIZE["n"] += len(b)
    return "data:image/webp;base64," + base64.b64encode(b).decode()


def flat(rgba, box, w):
    c = rgba.crop(box); c = c.resize((w, round(w * c.height / c.width)), Image.LANCZOS)
    b = Image.new("RGBA", c.size, BG + (255,)); b.alpha_composite(c); return b


def head_box(ch, v):
    a = Image.open(R / "selected" / f"{ch}_s{BASE_SEED[ch]}_{v}_GW1.png").getchannel("A")
    x0, y0, x1, y1 = a.getbbox(); cx = (x0 + x1) // 2 if v != "profileL" else (x0 + x1) // 2
    s = 300 if ch in ("togruta", "rhowarr") else 250
    return (cx - s // 2, y0 - 20, cx + s // 2, y0 - 20 + s)


def build():
    D = {"chars": [{"id": c, "name": NAMES[c], "sex": SEX[c]} for c in CHARS], "views": VIEWS,
         "outfits": [], "hair": [], "faces": {}, "items": []}
    man = json.loads((R / "assets" / "library" / "library_manifest.json").read_text(encoding="utf-8"))
    strict_sets = {}
    for g in ("apparel_sw_sets", "apparel_gowns"):
        for it in man["groups"][g]:
            if it["tags"]["sex_strict"]: strict_sets.setdefault(it["set"], set()).add(it["slot"])
    # outfits: round-2 SW sets + round-3 gowns
    for group, sets in (("Star Wars gear", SW.SETS), ("High-fantasy gowns", SW.GOWNS)):
        for sid, S in sets.items():
            fitd = R / "sets" / "fit" / sid
            if not fitd.exists(): continue
            e = {"id": sid, "title": S["title"], "group": group, "sex": "F" if S.get("sex") == "f" else "M",
                 "strict": sorted(strict_sets.get(sid, [])),
                 "pieces": {k: S[k] for k in ("head", "torso", "armor", "outer", "belt", "gloves", "trousers", "boots") if k in S},
                 "img": {}}
            for ch in CHARS:
                if not (fitd / ch / "set_front.png").exists(): continue
                if (group.startswith("High") or e["strict"]) and SEX[ch] != "F": continue   # dresses never on male characters
                e["img"][ch] = [enc(flat(Image.open(fitd / ch / f"set_{v}.png").convert("RGBA"), FIG_BOX, FIG_W)) for v in VIEWS]
            D["outfits"].append(e)
    print("outfits", len(D["outfits"]), SIZE["n"] // 1024, "KB", flush=True)
    # hair (H-HUMAN heads)
    for hid, (sx, desc) in HR.HAIR.items():
        e = {"id": hid, "sex": sx.upper(), "desc": desc, "img": {}}
        for ch in ("aero", "varon", "rassira"):
            d = R / "hair" / "fit" / hid / ch
            if not (d / "look_front.png").exists(): continue
            e["img"][ch] = [enc(flat(Image.open(d / f"look_{v}.png").convert("RGBA"), head_box(ch, v), 170), q=Q + 6)
                            for v in VIEWS]
        D["hair"].append(e)
    print("hair", len(D["hair"]), SIZE["n"] // 1024, "KB", flush=True)
    # expressions (front + profile), layered over each base
    for ch in CHARS:
        D["faces"][ch] = []
        for eid in EX.EXPR:
            imgs = []
            for v in ("front", "profileL"):
                lp = R / "expr" / "layers" / ch / f"{eid}_{v}_GW1.png"
                base = Image.open(R / "selected" / f"{ch}_s{BASE_SEED[ch]}_{v}_GW1.png").convert("RGBA")
                if lp.exists(): base.alpha_composite(Image.open(lp).convert("RGBA"))
                imgs.append(enc(flat(base, head_box(ch, v), 170), q=Q + 6))
            D["faces"][ch].append({"id": eid, "name": eid.split("_", 1)[1].replace("_", " "), "img": imgs})
    print("faces", SIZE["n"] // 1024, "KB", flush=True)
    # items: weapons + gear (icons) with tags
    for cat in ("weapons", "gear"):
        for it in man["groups"][cat]:
            ip = (R / "assets" / "library" / it["icon"]).resolve()
            if not ip.exists(): continue
            ic = Image.open(ip).convert("RGBA").resize((144, 144), Image.LANCZOS)
            D["items"].append({"id": it["id"], "name": it["name"], "cat": cat, "sub": it.get("subcategory", ""),
                               "sex": it["tags"]["sex"][0], "strict": it["tags"].get("sex_strict", False),
                               "excl": it["tags"].get("species_exclude", []), "elig": it.get("eligible_characters", []),
                               "len": it.get("approx_length_cm"), "img": enc(ic, q=72, alpha=True)})
    print("items", len(D["items"]), SIZE["n"] // 1024, "KB", flush=True)
    return D


HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Genesis Studio (private)</title>
<style>
*{box-sizing:border-box}html,body{margin:0;max-width:100%;overflow-x:hidden;background:#ece9e2;color:#222;
font:15px/1.35 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
header{position:sticky;top:0;z-index:5;background:#2b2724;color:#f3eee6;padding:8px 10px env(safe-area-inset-top)}
h1{font-size:16px;margin:0 0 6px}.row{display:flex;flex-wrap:wrap;gap:6px}
button{font:inherit;border:0;border-radius:16px;padding:6px 12px;background:#d9d3c8;color:#222}
button.on{background:#a8512f;color:#fff}header button{background:#4a443e;color:#eee}header button.on{background:#c8693f}
main{padding:10px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.card{background:#faf8f4;border-radius:10px;padding:6px;text-align:center}.card img{width:100%;height:auto;display:block;border-radius:6px}
.t{font-size:13px;font-weight:600;margin-top:4px}.s{font-size:11px;color:#776}.b{display:inline-block;font-size:10px;padding:1px 6px;
border-radius:8px;background:#e3ddd2;color:#222;margin:2px}.b.f{background:#a8306a;color:#fff}
#big{position:fixed;inset:0;background:rgba(20,18,16,.96);z-index:9;display:none;flex-direction:column;color:#eee}
#big .top{display:flex;justify-content:space-between;align-items:center;padding:10px}
#big .img{flex:1;display:flex;align-items:center;justify-content:center;overflow:hidden;touch-action:pan-y}
#big img{height:100%;width:auto;max-width:100%;object-fit:contain;background:#ece9e2;border-radius:8px}
#big .bot{padding:8px 10px 14px;font-size:13px}#big .bot .row{margin-top:6px}
.note{font-size:12px;color:#665;margin:6px 0 10px}
</style></head><body>
<header><h1>Genesis Studio <span style="font-weight:400;font-size:12px;opacity:.7">private &middot; offline</span></h1>
<div class="row" id="tabs"></div><div class="row" id="chars" style="margin-top:6px"></div></header>
<main id="main"></main>
<div id="big"><div class="top"><b id="bt"></b><button id="bx">Close</button></div><div class="img" id="bimg"></div>
<div class="bot"><div id="bd"></div><div class="row" id="bv"></div><div class="row"><button id="bp">&larr; Prev</button><button id="bn">Next &rarr;</button></div></div></div>
<script>
const D=__DATA__;
const TABS=["Outfits","Gowns","Hair","Faces","Weapons","Gear"];let tab="Outfits",ch="aero",cur=null;
const $=s=>document.querySelector(s);
function btn(label,on,fn){const b=document.createElement("button");b.textContent=label;if(on)b.className="on";b.onclick=fn;return b}
function head(){const t=$("#tabs");t.innerHTML="";TABS.forEach(x=>t.appendChild(btn(x,x==tab,()=>{tab=x;render()})));
 const c=$("#chars");c.innerHTML="";if(["Weapons","Gear"].includes(tab))return;
 D.chars.forEach(x=>{if(tab=="Gowns"&&x.sex!="F")return;if(tab=="Hair"&&!["aero","varon","rassira"].includes(x.id))return;
  c.appendChild(btn(x.name,x.id==ch,()=>{ch=x.id;render()}))})}
function fixch(){const ok=tab=="Gowns"?["rassira","togruta"]:tab=="Hair"?["aero","varon","rassira"]:D.chars.map(c=>c.id);if(!ok.includes(ch))ch=ok[0]}
function list(){if(tab=="Outfits")return D.outfits.filter(o=>o.group!="High-fantasy gowns"&&o.img[ch]);
 if(tab=="Gowns")return D.outfits.filter(o=>o.group=="High-fantasy gowns"&&o.img[ch]);
 if(tab=="Hair")return D.hair.filter(h=>h.img[ch]);if(tab=="Faces")return D.faces[ch]||[];
 return D.items.filter(i=>i.cat==(tab=="Weapons"?"weapons":"gear"))}
function render(){fixch();head();const m=$("#main");m.innerHTML="";const L=list();
 const n=document.createElement("div");n.className="note";
 n.textContent={Outfits:"Star Wars gear sets fitted by code (sets with dresses show on female characters only). Tap a look for front / side / back; swipe for next.",
  Gowns:"Rassira's high-fantasy gowns: female characters only.",Hair:"40 hairstyles (H-HUMAN heads; Togruta and Rhowarr have no hair layer).",
  Faces:"8 expressions per character.",Weapons:"Weapons: icons + tags (F! = female only).",Gear:"Carry gear and kits: icons + tags."}[tab];
 m.appendChild(n);const g=document.createElement("div");g.className="grid";
 L.forEach((o,i)=>{const d=document.createElement("div");d.className="card";const im=new Image();im.loading="lazy";
  im.src=o.img[ch]?o.img[ch][0]:(Array.isArray(o.img)?o.img[0]:o.img);d.appendChild(im);
  const t=document.createElement("div");t.className="t";t.textContent=o.title||o.name||o.id;d.appendChild(t);
  const s=document.createElement("div");s.className="s";s.innerHTML=badges(o);d.appendChild(s);
  d.onclick=()=>open_(i);g.appendChild(d)});m.appendChild(g)}
function badges(o){let h="";if(o.sex)h+=`<span class="b">${o.sex}</span>`;
 if(o.strict&&o.strict.length)h+=`<span class="b f">F only: ${o.strict.join(", ")}</span>`;
 if(o.strict===true)h+=`<span class="b f">F only</span>`;if(o.excl&&o.excl.length)h+=`<span class="b">not ${o.excl.join(",")}</span>`;
 if(o.len)h+=`<span class="b">~${o.len} cm</span>`;return h}
let vi=0;function open_(i){cur=i;vi=0;$("#big").style.display="flex";show()}
function show(){const L=list(),o=L[cur];const imgs=o.img[ch]||(Array.isArray(o.img)?o.img:[o.img]);
 $("#bt").textContent=(o.title||o.name||o.id)+"  ("+(cur+1)+"/"+L.length+")";$("#bimg").innerHTML=`<img src="${imgs[vi]}">`;
 const v=$("#bv");v.innerHTML="";const names=imgs.length==3?["Front","Side","Back"]:imgs.length==2?["Front","Side"]:[];
 names.forEach((x,k)=>v.appendChild(btn(x,k==vi,()=>{vi=k;show()})));
 let d=badges(o);if(o.pieces)d+="<div style='margin-top:4px;opacity:.85'>"+Object.entries(o.pieces).map(([k,x])=>`<b>${k}</b>: ${x}`).join("<br>")+"</div>";
 if(o.desc)d+="<div style='margin-top:4px'>"+o.desc+"</div>";if(o.elig)d+="<div style='margin-top:4px'>Eligible: "+o.elig.join(", ")+"</div>";
 $("#bd").innerHTML=d}
function step(k){const L=list();cur=(cur+k+L.length)%L.length;show()}
$("#bx").onclick=()=>$("#big").style.display="none";$("#bp").onclick=()=>step(-1);$("#bn").onclick=()=>step(1);
let sx=null;$("#bimg").addEventListener("touchstart",e=>sx=e.touches[0].clientX,{passive:true});
$("#bimg").addEventListener("touchend",e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)step(dx<0?1:-1);sx=null});
(function(){const h=new URLSearchParams(location.hash.slice(1));if(h.get("tab"))tab=h.get("tab");if(h.get("ch"))ch=h.get("ch");
 render();if(h.get("open")){open_(+h.get("open"));if(h.get("v"))vi=+h.get("v"),show()}})();
</script></body></html>"""

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    D = build()
    html = HTML.replace("__DATA__", json.dumps(D, separators=(",", ":")))
    p = OUT / "OPEN_ME_genesis-studio-phone.html"
    p.write_text(html, encoding="utf-8")
    print(p, round(p.stat().st_size / 1e6, 2), "MB")
