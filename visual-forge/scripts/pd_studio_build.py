"""Build the Paper-Doll Studio package (drag-and-drop equip viewer) from the paperdoll pipeline outputs.

review/paperdoll-studio/
  index.html, studio.css, studio.js   (static app, opens from file://, no server, no network)
  data.js                              (window.STUDIO: characters, views, items, sockets, anchors, compatibility)
  assets/...                           (lossless WebP; PNG kept for SVG geometry previews)
Runtime behaviour in studio.js:
  * pre-generated fitted layers (tunic, boots, hair, band, belt strap) are drawn as stored, per character & view;
  * rigid items (buckle, clips, holster, pauldron) are ATTACHED AT RUNTIME from socket/anchor data + fixed physical
    size (3.6 px/cm) + manufactured size variant - the same maths the application would run.
"""
import json, shutil
from pathlib import Path
import numpy as np
from PIL import Image

R = Path("E:/StarWars/visual-forge/paperdoll"); EQ = R / "equipment"
OUT = Path("E:/StarWars/visual-forge/review/paperdoll-studio"); A = OUT / "assets"
REG = json.load(open(R / "registration" / "registration_profile_GW1.json"))
CH = ["aero", "varon", "rassira", "togruta", "rhowarr"]
VIEWS = ["front", "profileL", "rear"]
import sys; sys.path.insert(0, str(Path(__file__).parent))
import pd_pauldron as PA  # noqa


def webp(src, rel):
    dst = A / rel; dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    im.save(dst.with_suffix(".webp"), "WEBP", lossless=True, method=4)
    return "assets/" + str(Path(rel).with_suffix(".webp")).replace("\\", "/")


def mask_webp(mask_bool, rel):
    dst = A / rel; dst.parent.mkdir(parents=True, exist_ok=True)
    a = np.zeros(mask_bool.shape + (4,), np.uint8); a[..., 3] = mask_bool * 255
    Image.fromarray(a, "RGBA").save(dst.with_suffix(".webp"), "WEBP", lossless=True)
    return "assets/" + str(Path(rel).with_suffix(".webp")).replace("\\", "/")


def build():
    if A.exists(): shutil.rmtree(A)
    data = {"profile": {k: REG[k] for k in ("profile", "canvas", "floorY", "pxPerCm", "originX")}, "views": VIEWS,
            "characters": {}, "items": {}, "art": {}}
    for ch in CH:
        c = REG["characters"][ch]; seed = c["seed"]
        cd = {"seed": seed, "heightCm": c["heightCm"], "status": c.get("status"), "views": {}}
        for v in VIEWS:
            arms = PA.gw1_mask(ch, v, "arms")
            vd = {"base": webp(R / "selected" / f"{ch}_s{seed}_{v}_GW1.png", f"{ch}/{v}/base.png"),
                  "armMask": mask_webp(arms, f"{ch}/{v}/arm_mask.png")}
            cd["views"][v] = vd
        data["characters"][ch] = cd

    # ---------- pre-generated fitted layers
    def layer_item(item, seeds, label, slot, compat, note):
        it = {"label": label, "slot": slot, "kind": "pregenerated", "note": note, "variants": {}, "compat": compat}
        for s in seeds:
            for ch in CH:
                if compat.get(ch, "fit") != "fit": continue
                for v in VIEWS:
                    p = EQ / "layers" / f"{item}_{ch}_s{s}_{v}_GW1.png"
                    if p.exists():
                        it["variants"].setdefault(str(s), {}).setdefault(ch, {})[v] = webp(p, f"{ch}/{v}/{item}_s{s}.png")
        return it
    NA = "character-specific (not offered)"
    data["items"]["tunic"] = layer_item("tunic", (82001, 82002), "Jedi tunic", "body", {"rhowarr": "missing art"},
                                         "s82001 tabard (primary) / s82002 wrap (alternative). Pre-generated character-conditioned fit.")
    data["items"]["boots"] = layer_item("boots", (82001,), "Practical boots", "feet", {"rhowarr": "incompatible: clawed feet"},
                                         "Pre-generated character-conditioned fit.")
    data["items"]["hair"] = layer_item("hair", (82001,), "Silver swept hair", "hair",
                                        {"togruta": "incompatible: montrals/lekku", "rhowarr": "incompatible: crest"},
                                        "Hairstyle compatibility proof (geometry); hair colour is a separate channel.")
    data["items"]["band"] = layer_item("band", (82001,), "Sensory band", "face",
                                        {c: NA for c in CH if c != "rassira"}, "Rassira-specific accessory.")

    # ---------- belt: strap (programmatic, pre-rendered per character) + runtime hardware
    belt = {"label": "Adjustable belt", "slot": "waist", "kind": "programmatic", "variants": {}, "compat": {},
            "note": "Strap: programmatic waist-ring fit (pre-rendered offline). Buckle/clips/holster: attached at runtime to sockets."}
    for ch in CH:
        belt["variants"][ch] = {}
        for tag in ("", "_overtunic", "_overtunic2"):
            g = EQ / "belt" / "geometry" / f"{ch}{tag}_belt_fit.json"
            if not g.exists(): continue
            gj = json.load(open(g))
            belt["variants"][ch][tag or "bare"] = {
                "strap": {v: webp(EQ / "belt" / "fit" / f"{ch}{tag}_{v}_strap.png", f"{ch}/{v}/belt_strap{tag}.png") for v in VIEWS},
                "sockets": {v: gj["views"][v]["sockets"] for v in VIEWS},
                "sizeVariant": gj["variant"], "strapLengthCm": gj["strapLengthCm"], "hardwareCm": gj["hardware_cm"]}
    data["items"]["belt"] = belt
    for k in ("buckle", "clip", "holster"):
        data["art"][k] = webp(EQ / "belt" / "art" / f"belt_{k}.png", f"art/belt_{k}.png")
    data["items"]["clip_L"] = {"label": "Belt clip (L)", "slot": "belt.clip_L", "kind": "runtime-rigid", "parent": "belt", "socket": "clip_L"}
    data["items"]["clip_R"] = {"label": "Belt clip (R)", "slot": "belt.clip_R", "kind": "runtime-rigid", "parent": "belt", "socket": "clip_R"}
    data["items"]["holster"] = {"label": "Holster", "slot": "belt.holster", "kind": "runtime-rigid", "parent": "belt",
                                "socket": "holster_L", "sockets": ["holster_L", "holster_R"]}

    # ---------- pauldron: rigid art per view + anchors, attached at runtime
    pm = json.load(open(EQ / "pauldron" / "pauldron_item.json"))
    pa = {"label": "Pauldron (rigid, L shoulder)", "slot": "shoulder_L", "kind": "runtime-rigid", "variantsScale": pm["variants"],
          "art": {}, "fits": {}}
    for v in VIEWS:
        pa["art"][v] = {"src": webp(EQ / "pauldron" / "art" / f"pauldron_{v}.png", f"art/pauldron_{v}.png"),
                        "offset": pm["art"][v]["offset_from_anchor"]}
    for ch in CH:
        f = pm["fits"][ch]
        pa["fits"][ch] = {"variant": f["variant"], "anchor": {v: f["views"][v]["anchor"] for v in VIEWS}}
    data["items"]["pauldron"] = pa
    lek = {v: mask_webp(PA.gw1_mask("togruta", v, "lekku"), f"togruta/{v}/lekku_mask.png") for v in VIEWS}
    data["characters"]["togruta"]["anatomyFront"] = lek

    (OUT / "data.js").write_text("window.STUDIO = " + json.dumps(data, indent=1) + ";\n", encoding="utf-8")
    print("assets:", sum(1 for _ in A.rglob("*.webp")), "files,", round(sum(p.stat().st_size for p in A.rglob("*")) / 1e6, 1), "MB")


if __name__ == "__main__":
    build()
