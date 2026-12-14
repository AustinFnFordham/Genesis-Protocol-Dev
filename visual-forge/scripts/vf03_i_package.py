"""VF-03 package for Codex's comparison studio and later runtime integration (local only).
Builds vf03/package/ with runtime-frame (480x900) assets, coverage masks, anatomy foreground overlays,
fitting metadata and provenance; writes manifest.json, plus the generalized EQUIPMENT-DRIVEN, VIEW-SPECIFIC
ANATOMICAL COVERAGE spec (coverage_spec.json). This is visual production metadata only. No game
schema, equipment definition or character record is touched."""
import hashlib, json, shutil
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

VF = Path("E:/StarWars/visual-forge")
PK = VF / "vf03/package"
ST = VF / "refs/aero/starter"
KIT = Path("E:/StarWars/ui/01a256a8-d39c-78a0-ba1b-a86cebe22e6e/genesis-art-review/varon-vis08/production/layers")
RT = (480, 900)
for sub in ("design-master", "fitted-previews", "layers", "coverage", "foreground", "comparisons", "provenance"):
    (PK / sub).mkdir(parents=True, exist_ok=True)


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def put(src, rel, resize=None, mode=None):
    dst = PK / rel
    if resize:
        im = Image.open(src)
        im = im.convert(mode) if mode else im
        im.resize(resize, Image.NEAREST if mode == "L" else Image.LANCZOS).save(dst)
    else:
        shutil.copy2(src, dst)
    return {"path": rel, "sha256": sha(dst), "source": str(Path(src).relative_to(VF)) if str(src).startswith(str(VF)) else str(src)}


assets = []
M = VF / "vf03/garment-master/selected"
for n in ("3view", "front", "left_profile_mirrored", "rear"):
    f = M / ("vf03_shirt_master_s31004_3view.png" if n == "3view" else f"vf03_shirt_master_{n}.png")
    a = put(f, f"design-master/{f.name}"); a.update(kind="design_master_view", status="artistically_approved_2026-12-12")
    assets.append(a)
for n in ("front", "left_profile_mirrored", "rear"):
    f = VF / f"vf03/equipment/master/vf03_shirt_master_{n}_rgba.png"
    a = put(f, f"design-master/{f.name}"); a.update(kind="design_master_cutout", status="technical_extraction")
    assets.append(a)

BASES = {"aero": {v: VF / f"aero/selected/aero_{v}_lowerbody_v02.png" for v in ("front", "profile", "rear")},
         "varon": {"front": VF / "refs/varon/prepped/varon-front-ref-512x960.png",
                   "profile": VF / "varon/selected/varon_profile_shoulders_v01.png",
                   "rear": VF / "refs/varon/prepped/varon-rear-ref-512x960.png"}}
for ch in ("aero", "varon"):
    for v in ("front", "profile", "rear"):
        f = VF / f"vf03/fitting/selected/vf03_shirt_fitted_{ch}_{v}_cand.png"
        a = put(f, f"fitted-previews/{f.name}"); a.update(kind="fitted_representation", character=ch, view=v,
                                                         frame="512x960 working", status="artistically_approved_2026-12-12")
        assets.append(a)
        f = VF / f"vf03/equipment/vf03_shirt_{ch}_{v}_v01cand_rgba_480x900.png"
        a = put(f, f"layers/vf03_shirt_{ch}_{v}_rgba_480x900.png"); a.update(kind="equipment_layer", item="vf03_fitted_shirt",
                                                                           character=ch, view=v, status="technical_extraction")
        assets.append(a)

# profile forearm foreground overlays (base pixels drawn ABOVE the shirt in profile)
W = VF / "vf03/fitting/workflows"
for ch, tag in (("aero", "k32042"), ("varon", "k32042")):
    harm = np.asarray(Image.open(W / f"vf03_fit4_{ch}_profile_{tag}_harm_mask.png").convert("L")).astype(float)
    full = np.asarray(Image.open(W / f"vf03_fit2_{ch}_profile_fulltorso_mask.png").convert("L")).astype(float)
    fg = np.clip(full - harm, 0, 255)                       # = restored-arm zone inside the shirt mask
    base = np.asarray(Image.open(BASES[ch]["profile"]).convert("RGB"))
    rgba = Image.fromarray(np.dstack([base, fg]).astype(np.uint8), "RGBA").resize(RT, Image.LANCZOS)
    p = PK / f"foreground/{ch}_profile_forearm_foreground_rgba_480x900.png"; rgba.save(p)
    assets.append({"path": str(p.relative_to(PK)).replace("\\", "/"), "sha256": sha(p), "kind": "anatomy_foreground",
                   "character": ch, "view": "profile", "applies_when": ["vf03_fitted_shirt"],
                   "source": str(BASES[ch]["profile"].relative_to(VF)), "status": "technical_extraction"})


# coverage masks + plausibility metric (hidden body must be enclosed by the equipment)
def enclosure_stats(clip, equip_alpha):
    d = ndi.distance_transform_edt(equip_alpha < 128)
    v = d[clip > 0]
    return {"hidden_px": int((clip > 0).sum()), "max_dist_to_equipment_px": float(v.max()) if v.size else 0.0,
            "p95_dist_to_equipment_px": float(np.percentile(v, 95)) if v.size else 0.0}


coverage = []
for v in ("front", "profile", "rear"):
    src = VF / f"vf03/aero-boots-v02fit/clip/aero_{v}_boots_anatomy_clip_480x900.png"
    a = put(src, f"coverage/aero_{v}_boots_anatomy_coverage_480x900.png")
    clip = np.asarray(Image.open(src).convert("L"))
    boot = np.maximum(np.asarray(Image.open(ST / f"{v}-boots.webp").convert("RGBA"))[..., 3],
                      np.asarray(Image.open(ST / f"{v}-trousers.webp").convert("RGBA"))[..., 3])
    st = enclosure_stats(clip, boot)
    a.update(kind="anatomical_coverage_mask", character="aero", view=v, equipment="aero_starter_boots", co_enclosing_equipment=["aero_starter_trousers"],
             equipment_source=f"refs/aero/starter/{v}-boots.webp", body_source=f"aero/selected/aero_{v}_lowerbody_v02.png",
             status="approach_owner_accepted_2026-12-12", enclosure=st)
    assets.append(a); coverage.append(a)

# Varon weave profile refit candidate
f = VF / "vf03/varon-weave-refit/varon_profile_combat_weave_refit_v01anat_cand_480x900.png"
a = put(f, "layers/varon_profile_combat_weave_refit_v01anat_cand_480x900.png")
a.update(kind="equipment_layer_refit", character="varon", view="profile", item="republic_weave_combat_weave",
         replaces_for_anatomy="varon/selected/varon_profile_shoulders_v01.png",
         original_layer=str(KIT / "profile-combat-weave.webp"), status="candidate")
assets.append(a)

for f in sorted((VF / "comparisons/vf03").glob("*.png")) + \
         [VF / "comparisons/aero/AERO_vf03_shirt_before_after.png", VF / "comparisons/varon/VARON_vf03_shirt_before_after.png",
          VF / "comparisons/aero/AERO_jedi_trousers_vs_v02_inspection.png",
          VF / "comparisons/aero/AERO_jedi_boots_v02_anatomy_clip_before_after.png",
          VF / "comparisons/varon/VARON_republic_weave_kit_vs_selected_inspection.png",
          VF / "comparisons/varon/VARON_profile_weave_refit_before_after.png"]:
    a = put(f, f"comparisons/{f.name}"); a.update(kind="comparison"); assets.append(a)
for f in [VF / "vf03/VF03_LOG.md", VF / "vf03/VF03_HASHES.txt", VF / "refs/HASHES_VF03.txt"]:
    a = put(f, f"provenance/{f.name}"); a.update(kind="provenance"); assets.append(a)

spec = {
    "concept": "equipment-driven, view-specific anatomical coverage",
    "version": "0.1-candidate",
    "scope": "visual compositing metadata only; no gameplay, schema or equipment-definition changes",
    "rules": [
        "Coverage is owned by an equipment piece and a view: (equipment_id, character_id, view) -> coverage mask.",
        "The mask hides BODY pixels only while that equipment is equipped; it is never baked into the anatomy master. "
        "Unequipping restores the full underlying anatomy (reversible by construction).",
        "Coverage represents body volume physically enclosed by the equipment (a foot inside a boot, a torso inside a shirt). "
        "It must not hide genuine physical incompatibility. Hidden pixels must lie within max_enclosure_px of the "
        "equipment's own alpha; otherwise the fit fails and the equipment needs refitting (as Varon's weave did).",
        "Anatomy foreground overlays are the inverse case: body parts that pass IN FRONT of equipment in a given view "
        "(the near forearm in profile) are drawn above it, scoped to the equipment that needs them.",
        "Masks are in the runtime frame (480x900, floor y=864), white = hide body (coverage) or draw body (foreground).",
        "Several equipped items combine by union of coverage; foreground overlays are applied after all equipment "
        "layers that list them.",
    ],
    "draw_order_per_view": ["rear-equipment rims", "body (with union of active coverage masks applied)",
                            "equipment layers in their declared order", "anatomy foreground overlays", "hair/face overlays"],
    "max_enclosure_px": 16,
    "entries": [{"equipment": c["equipment"], "character": c["character"], "view": c["view"], "mask": c["path"],
                 "enclosure": c["enclosure"], "within_tolerance": c["enclosure"]["max_dist_to_equipment_px"] <= 16,
                 **({"flag": "Toe tips of the v02 profile foot sit up to 17.7 px ahead of / above the approved boot vamp. "
                             "The foot is fully hidden as the owner required, but this exceeds the enclosure tolerance; "
                             "root cause is the v02 profile foot position/height, not the boot. Boot toe refit E4 "
                             "(row registration) rejected: it produced an instep hump. Owner decision pending: "
                             "accept, or a localized v02 profile foot correction."} if c["view"] == "profile" else {})}
                for c in coverage] +
               [{"equipment": "vf03_fitted_shirt", "character": ch, "view": "profile",
                 "anatomy_foreground": f"foreground/{ch}_profile_forearm_foreground_rgba_480x900.png"}
                for ch in ("aero", "varon")],
}
(PK / "coverage_spec.json").write_text(json.dumps(spec, indent=2))

manifest = {
    "package": "VF-03 fitted shirt + starter-kit fit corrections", "date": "2026-12-12",
    "frame": {"runtime_px": [480, 900], "working_px": [512, 960], "floor_y": 864,
              "scale": "normalized fitting; actual height stored separately (owner decision #3)",
              "actual_height_cm": {"aero": None, "varon": None}},
    "status_vocabulary": {"artistically_approved_2026-12-12": "owner approved VF-03 shirt results for the current sprint",
                          "technical_extraction": "derived layer; alpha-audited",
                          "approach_owner_accepted_2026-12-12": "E3 coverage approach accepted; foot must not be visible",
                          "candidate": "awaiting owner review"},
    "anatomy_status": "Aero and Varon anatomy are inspected and approved individually by the owner (decision #2)",
    "limitations": [
        "Profile shirt layers have a hole where the near forearm passes in front; the runtime must draw the forearm foreground overlay above the shirt.",
        "Warm rim light from the upper-left key is baked into the shirt contour (matches the bases); a runtime relight needs a re-render.",
        "Varon front shirt: a 1-2 px rim tail runs a few px past the hem on screen-left.",
        "Profile shirts were generated with FLUX.2 Klein and then harmonized with FLUX.1 Fill: slightly more ink hatching than front/rear.",
        "Varon weave refit: deterministic edge registration; 156 px (480 frame) of scattered body pixels remain uncovered, under 1 px wide, at plate/belt edges.",
        "Master cut-outs retain faint sketch lines below the hem.",
        "Aero profile boot coverage exceeds the 16 px enclosure tolerance at the toe tips (17.7 px); flagged in coverage_spec.json, not hidden.",
        "Fixed pose only; no motion or cloth simulation validation.",
    ],
    "assets": assets,
}
(PK / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(len(assets), "assets packaged;", [(e["view"], e.get("within_tolerance"), e.get("enclosure", {}).get("max_dist_to_equipment_px"))
                                        for e in spec["entries"] if "enclosure" in e])
