"""Gear-sets studio: mix-and-match viewer for the mannequin-made, code-fitted gear sets (round 2).

Two builds from the same layers:
  * phone: ONE self-contained HTML file (all layers embedded as small lossy WebP, no network, no server), sized to fit a
    batch of sets in one file. Touch-first layout: character tabs, front/side/back, one row per slot, tap a set to wear
    its piece, "whole set" picker. Opens in a phone browser.
  * desk : the same page using full-resolution layers as separate lossless WebP files next to it, for the local
    Paper-Doll Studio folder (review/paperdoll-studio/sets/).
Draw order matches pd_sets_fit.compose: body (feet hidden when boots are worn) -> piece layers under the arms (z order)
-> body arms -> piece parts on the arms -> Togruta lekku/montrals -> Togruta montral head piece -> Rassira's band.
Env: STUDIO_SETS=sid,sid (default: every fitted set), STUDIO_MODE=phone|desk, STUDIO_NAME=output stem."""
import base64, io, json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_fit as F
import pd_sets_gen as SG
import pd_sets_fit as SF

R = Path("E:/StarWars/visual-forge/paperdoll"); FIT = R / "sets" / "fit"
CHARS = SF.CHARS; VIEWS = SF.VIEWS; Z = SF.Z
SLOTS = [("head", "Head"), ("torso", "Torso"), ("armor", "Armour"), ("outer", "Robe / coat"), ("belt", "Belt & kit"), ("gloves", "Hands"), ("trousers", "Legs"), ("boots", "Feet")]
NAMES = {"aero": "Aero", "varon": "Varon", "rassira": "Rassira", "togruta": "Togruta", "rhowarr": "Rhowarr"}
CROP = (252, 110, 772, 1000)


def enc(arr_or_img, mode, scale):
    im = arr_or_img if isinstance(arr_or_img, Image.Image) else Image.fromarray((np.clip(arr_or_img, 0, 1) * 255).astype(np.uint8), "RGBA")
    im = im.crop(CROP)
    if im.getchannel("A").getbbox() is None: return None
    if scale != 1: im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    b = io.BytesIO()
    if mode == "phone": im.save(b, "WEBP", quality=78, method=6, alpha_quality=80)
    else: im.save(b, "WEBP", lossless=True, method=4)
    return b.getvalue()


class Sink:
    def __init__(self, mode, outdir):
        self.mode, self.outdir, self.n, self.bytes = mode, outdir, 0, 0
    def put(self, data, rel):
        if data is None: return None
        self.n += 1; self.bytes += len(data)
        if self.mode == "phone": return "data:image/webp;base64," + base64.b64encode(data).decode()
        p = self.outdir / "layers" / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)
        return "layers/" + rel


def build(sids, mode, name):
    scale = 0.5 if mode == "phone" else 1.0
    outdir = Path("E:/StarWars/visual-forge/review/paperdoll-studio/sets") if mode == "desk" else R / "sets" / "studio"
    outdir.mkdir(parents=True, exist_ok=True); sink = Sink(mode, outdir)
    D = {"chars": {}, "sets": {}, "slots": SLOTS, "views": VIEWS, "crop": CROP, "scale": scale, "z": Z}
    for ch in CHARS:
        c = {"name": NAMES[ch], "views": {}}
        for v in VIEWS:
            T = F.Body(ch, v)
            nofeet = T.base.copy(); nofeet[..., 3] *= 1 - F.footwear_hide(T)
            arm = T.base.copy(); arm[..., 3] *= T.arm
            e = {"base": sink.put(enc(T.base, mode, scale), f"{ch}/{v}/base.webp"),
                 "baseNoFeet": sink.put(enc(nofeet, mode, scale), f"{ch}/{v}/base_nofeet.webp"),
                 "arm": sink.put(enc(arm, mode, scale), f"{ch}/{v}/arm.webp")}
            if T.lekku.any():
                lk = T.base.copy(); lk[..., 3] *= T.lekku; e["lekku"] = sink.put(enc(lk, mode, scale), f"{ch}/{v}/lekku.webp")
            if ch == "rassira":
                e["band"] = sink.put(enc(Image.open(R / "equipment" / "layers" / f"band_rassira_s82001_{v}_GW1.png").convert("RGBA"), mode, scale), f"{ch}/{v}/band.webp")
            c["views"][v] = e
        D["chars"][ch] = c
    for sid in sids:
        S = SG.SETS[sid]; rep = json.load(open(FIT / sid / "fit_report.json"))
        sd = {"title": S["title"], "sex": S.get("sex", "m"), "pieces": {}}
        for p, _ in SLOTS:
            if p not in S: continue
            pe = {"desc": S[p], "fits": {}}
            for ch in CHARS:
                info = rep["targets"][ch]["pieces"][p]
                fe = {"size": info["size"], "variant": info["variant"], "views": {}}
                for v in VIEWS:
                    d = FIT / sid / ch
                    lay = F.rgba(d / f"{p}_{v}_GW1.png"); ab = F.L8(d / f"{p}_armband_{v}_GW1.png")
                    rest = F.rgba(d / f"{p}_under_{v}_GW1.png")
                    armp = lay.copy(); armp[..., 3] *= ab
                    fe["views"][v] = {"rest": sink.put(enc(rest, mode, scale), f"{sid}/{ch}/{v}/{p}_rest.webp"),
                                      "arm": sink.put(enc(armp, mode, scale), f"{sid}/{ch}/{v}/{p}_arm.webp")}
                pe["fits"][ch] = fe
            sd["pieces"][p] = pe
        D["sets"][sid] = sd
        print(sid, sink.n, round(sink.bytes / 1e6, 2), "MB", flush=True)
    html = PAGE.replace("/*DATA*/", "window.GS = " + json.dumps(D, separators=(",", ":")) + ";").replace("{{TITLE}}", name)
    out = outdir / f"{name}.html"; out.write_text(html, encoding="utf-8")
    print(out, round(out.stat().st_size / 1e6, 2), "MB")
    return out


PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{{TITLE}}</title>
<style>
:root{--bg:#ecebe6;--ink:#1c1c1c;--mute:#6b6b66;--card:#f7f6f2;--acc:#2f5d8a;--line:#d6d4cc}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.35 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
header{position:sticky;top:0;z-index:3;background:var(--bg);padding:8px 10px 6px;border-bottom:1px solid var(--line)}
h1{font-size:15px;margin:0 0 6px;font-weight:600}
.tabs{display:flex;flex-wrap:wrap;gap:6px;scrollbar-width:none}.tabs::-webkit-scrollbar{display:none}
button{font:inherit;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:18px;padding:7px 12px;white-space:nowrap;min-height:36px}
button.on{background:var(--acc);border-color:var(--acc);color:#fff}
main{display:flex;flex-wrap:wrap;gap:10px;padding:10px;align-items:flex-start}
#stage{position:relative;flex:1 1 300px;max-width:520px;aspect-ratio:520/890;background:var(--card);border-radius:12px;overflow:hidden;touch-action:pan-y}
#stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;pointer-events:none}
#views{display:flex;gap:6px;margin:8px 0 0}
#panel{flex:1 1 320px;min-width:0}
.slot{margin:0 0 10px}.slot h2{font-size:13px;margin:0 0 4px;color:var(--mute);font-weight:600;display:flex;justify-content:space-between}
.row{display:flex;flex-wrap:wrap;gap:6px;padding-bottom:4px}
.row button{font-size:13px;padding:6px 10px;min-height:34px}
.note{font-size:12px;color:var(--mute);margin-top:2px}
select{font:inherit;padding:7px;border-radius:8px;border:1px solid var(--line);background:var(--card);max-width:100%}
.hint{font-size:12px;color:var(--mute);margin:6px 0}
#left{flex:1 1 300px;max-width:520px;min-width:0}.note,.hint{overflow-wrap:anywhere}.slot h2{flex-wrap:wrap;gap:6px}
html,body{max-width:100%;overflow-x:hidden}*{box-sizing:border-box}
@media (max-width:720px){main{display:block}#left{max-width:none}#stage{max-width:none;width:100%}#panel{margin-top:10px}}
</style></head><body>
<header><h1>{{TITLE}}</h1><div class="tabs" id="chars"></div></header>
<main>
 <div id="left">
  <div id="stage"></div>
  <div id="views"></div>
  <div class="hint">Swipe the figure left/right to turn it. Layers are fitted by code from mannequin-made gear; nothing is baked onto the character.</div>
 </div>
 <div id="panel">
  <div class="slot"><h2>Whole set</h2><select id="whole"><option value="">— pick a set —</option></select>
   <button id="clear" style="margin-left:6px">Undress</button></div>
  <div id="slots"></div>
 </div>
</main>
<script>/*DATA*/</script>
<script>
const G=window.GS, VN={front:"Front",profileL:"Side",rear:"Back"};
let ch="aero", view="front", worn={};
const $=s=>document.querySelector(s);
function el(t,a,txt){const e=document.createElement(t);Object.assign(e,a||{});if(txt!=null)e.textContent=txt;return e}
function tabs(){const c=$("#chars");c.innerHTML="";for(const k in G.chars){const b=el("button",{className:k==ch?"on":""},G.chars[k].name);b.onclick=()=>{ch=k;render()};c.appendChild(b)}
 const v=$("#views");v.innerHTML="";for(const k of G.views){const b=el("button",{className:k==view?"on":""},VN[k]);b.onclick=()=>{view=k;render()};v.appendChild(b)}}
function sizeTxt(f){if(!f)return"";if(f.variant)return f.variant==="montral"?"montral-cut variant":f.variant==="crest"?"crest-slot variant":"open-finger claw variant";return f.size==="fitted"?"tailored":"size "+f.size}
function slots(){const box=$("#slots");box.innerHTML="";
 for(const [p,label] of G.slots){const opts=Object.entries(G.sets).filter(([,s])=>s.pieces[p]);if(!opts.length)continue;
  const d=el("div",{className:"slot"}),h=el("h2");h.appendChild(el("span",{},label));
  const cur=worn[p]?G.sets[worn[p]].pieces[p].fits[ch]:null;h.appendChild(el("span",{},worn[p]?sizeTxt(cur):""));d.appendChild(h);
  const r=el("div",{className:"row"});const n=el("button",{className:worn[p]?"":"on"},"none");n.onclick=()=>{delete worn[p];render()};r.appendChild(n);
  for(const [sid,s] of opts){const b=el("button",{className:worn[p]===sid?"on":""},s.title+(s.sex==="f"?" ♀":" ♂"));b.onclick=()=>{worn[p]=sid;render()};r.appendChild(b)}
  d.appendChild(r);if(worn[p])d.appendChild(el("div",{className:"note"},G.sets[worn[p]].pieces[p].desc));box.appendChild(d)}}
function stage(){const st=$("#stage");st.innerHTML="";const cv=G.chars[ch].views[view];const L=[];
 const fit=p=>G.sets[worn[p]].pieces[p].fits[ch];
 L.push(worn.boots?cv.baseNoFeet:cv.base);
 const order=Object.keys(worn).sort((a,b)=>G.z[a]-G.z[b]);
 const late=ch==="togruta"&&worn.head;
 for(const p of order){if(late&&p==="head")continue;L.push(fit(p).views[view].rest)}
 L.push(cv.arm);for(const p of order)L.push(fit(p).views[view].arm);
 if(cv.lekku)L.push(cv.lekku);if(late)L.push(fit("head").views[view].rest);if(cv.band)L.push(cv.band);
 for(const s of L){if(!s)continue;st.appendChild(el("img",{src:s,alt:""}))}}
function wholeSel(){const s=$("#whole");for(const [sid,x] of Object.entries(G.sets))s.appendChild(el("option",{value:sid},x.title+(x.sex==="f"?" (female-made)":" (male-made)")));
 s.onchange=()=>{if(!s.value)return;worn={};for(const p in G.sets[s.value].pieces)worn[p]=s.value;render()};$("#clear").onclick=()=>{worn={};$("#whole").value="";render()}}
let x0=null;$("#stage").addEventListener("touchstart",e=>{x0=e.touches[0].clientX},{passive:true});
$("#stage").addEventListener("touchend",e=>{if(x0==null)return;const dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)<40)return;
 const i=G.views.indexOf(view);view=G.views[(i+(dx<0?1:G.views.length-1))%G.views.length];render()});
function render(){tabs();slots();stage()}
wholeSel();const H=Object.fromEntries(location.hash.slice(1).split("&").filter(Boolean).map(x=>x.split("=")));
if(H.ch&&G.chars[H.ch])ch=H.ch;if(H.view&&G.views.includes(H.view))view=H.view;
const first=H.set&&G.sets[H.set]?H.set:Object.keys(G.sets)[0];if(first){for(const p in G.sets[first].pieces)worn[p]=first;$("#whole").value=first}render();
</script></body></html>"""


if __name__ == "__main__":
    only = os.environ.get("STUDIO_SETS")
    sids = only.split(",") if only else [s for s in SG.SETS if (FIT / s / "fit_report.json").exists()]
    mode = os.environ.get("STUDIO_MODE", "phone")
    build(sids, mode, os.environ.get("STUDIO_NAME", f"gear-sets-studio-{mode}"))
