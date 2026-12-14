"""Starter-outfit gear cut, step 3: bind every cut item to the fixed rig.

Binding classes (per item):
  cloth_full  - bodysuit / undersuit: torso -> pelvis, sleeves (arm band) -> arm chains, legs -> leg chains
  legwear     - trousers / leggings / boots: leg chains (pelvis above the hip)
  torso_cloth - tunic / bodice / skirt / cape / sleeves: pelvis; hem below the hip blends pelvis + both thighs (flexes);
                sleeves (arm band) -> arm chains
  rigid       - belt / hipchain / harness / chest plates / pauldrons / hair: one rigid piece on one bone
  rigid_seg   - segmented armour (leg armour, armoured feet, gauntlets, bracers): every pixel goes to its dominant bone
                and moves rigidly with it (plates keep their shape; gaps open at joints)
Writes gear/{ch}/bind_{ch}.json and, for rigid_seg items, gear/{ch}/{item}_bones_{view}_GW1.png (bone index map)."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import pd_gear_cut as C

R = Path("E:/StarWars/visual-forge/paperdoll"); G = R / "gear"
VIEWS = ("front", "profileL", "rear")
CLASS = {"bodysuit": "cloth_full", "undersuit": "cloth_full", "trousers": "legwear", "leggings": "legwear",
         "boots": "legwear", "tunic": "torso_cloth", "bodice": "torso_cloth", "skirt": "torso_cloth", "cape": "torso_cloth",
         "sleeves": "torso_cloth", "belt": "rigid", "hipchain": "rigid", "harness": "rigid", "chestplate": "rigid",
         "chest": "rigid", "pauldrons": "rigid_seg", "hair": "rigid", "legarmour": "rigid_seg", "feet": "rigid_seg",
         "gauntlets": "rigid_seg", "bracers": "rigid_seg"}
RIGID_BONE = {"belt": "pelvis", "hipchain": "pelvis", "harness": "spine", "chestplate": "spine", "chest": "spine", "hair": "head"}
SEG_BONES = {"legarmour": ["thigh_L", "shin_L", "thigh_R", "shin_R"], "feet": ["foot_L", "foot_R", "shin_L", "shin_R"],
             "gauntlets": ["forearm_L", "hand_L", "forearm_R", "hand_R"], "bracers": ["forearm_L", "forearm_R"],
             "pauldrons": ["spine", "upperarm_L", "upperarm_R"]}


def seg_dist(P, a, b):
    a, b = np.asarray(a, np.float32), np.asarray(b, np.float32); ab = b - a
    t = np.clip(((P - a) @ ab) / max(1e-6, ab @ ab), 0, 1)
    return np.linalg.norm(P - (a + t[..., None] * ab), axis=-1)


def bone_map(alpha, rig_view, bones, bone_def):
    ys, xs = np.where(alpha)
    P = np.stack([xs, ys], 1).astype(np.float32)
    J = rig_view["joints"]
    d = np.stack([seg_dist(P, J[bone_def[b][0]], J[bone_def[b][1]]) for b in bones], 1)
    if rig_view.get("_profile"):   # profile: left/right chains coincide in the bind; the near (L) chain owns the pixels
        d[:, [k for k, b in enumerate(bones) if b.endswith("_R")]] += 1e6
    idx = np.full(alpha.shape, 255, np.uint8); idx[ys, xs] = d.argmin(1).astype(np.uint8)
    return idx


def run(ch):
    rig = json.load(open(R / "rig" / f"rig_{ch}.json"))
    bone_def = {b["name"]: (b["from"], b["to"]) for b in rig["bones"]}
    meta = json.load(open(G / ch / f"gear_{ch}.json"))
    out = {"character": ch, "rig": f"rig/rig_{ch}.json", "space": "GW1",
           "render_order_profile": ["far arm (body, then far arm-band gear, darkened)", "far leg (body, then far legwear, darkened)",
                                    "torso (body, then cloth_full/legwear torso parts)", "near leg (body, then legwear by z)",
                                    "torso_cloth by z (hem flexes with thighs)", "rigid / rigid_seg by z", "near arm (body, then arm-band gear)"],
           "items": {}}
    for it, m in sorted(meta["items"].items(), key=lambda kv: kv[1]["z"]):
        cls = CLASS[it]
        e = {"z": m["z"], "class": cls, "layers": {v: f"gear/{ch}/{it}_{v}_GW1.png" for v in VIEWS},
             "armband": {v: f"gear/{ch}/{it}_armband_{v}_GW1.png" for v in VIEWS},
             "hide": {v: f"gear/{ch}/{it}_hide_{v}_GW1.png" for v in VIEWS}}
        if cls == "rigid": e["bone"] = RIGID_BONE[it]
        e["armband_rides"] = "torso" if it in ("cape", "chest", "chestplate", "harness", "hair") else "arm"
        if cls == "rigid_seg":
            e["bones"] = SEG_BONES[it]; e["bone_maps"] = {}; e["piece_px"] = {}
            for v in VIEWS:
                a = np.asarray(Image.open(G / ch / f"{it}_{v}_GW1.png"))[..., 3] > 127
                rv = dict(rig["views"][v]); rv["_profile"] = v == "profileL"
                idx = bone_map(a, rv, SEG_BONES[it], bone_def)
                Image.fromarray(idx, "L").save(G / ch / f"{it}_bones_{v}_GW1.png")
                e["bone_maps"][v] = f"gear/{ch}/{it}_bones_{v}_GW1.png"
                e["piece_px"][v] = {b: int((idx == k).sum()) for k, b in enumerate(SEG_BONES[it])}
        if cls in ("cloth_full", "torso_cloth"):
            e["weights"] = "pelvis; below hip: pelvis 1-0.75r + thigh_L 0.45r + thigh_R 0.30r (r = 0 at hip -> 1 at hem)" if cls == "torso_cloth" \
                else "torso: pelvis; arm band: upperarm/forearm chain; legs: thigh/shin/foot chain"
        if cls == "legwear": e["weights"] = "pelvis above hip-30px; thigh -> shin (knee blend +-22px) -> foot (ankle blend)"
        out["items"][it] = e
    (G / ch / f"bind_{ch}.json").write_text(json.dumps(out, indent=1))
    print(ch, {k: v["class"] for k, v in out["items"].items()})


if __name__ == "__main__":
    for ch in (sys.argv[1:] or C.ITEMS): run(ch)
