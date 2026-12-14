"""VF-STYLE-02: build the review package with the Native Model Benchmark modes.

Reuses the VF-STYLE-01 package catalog verbatim (all prior modes and candidates kept) by importing
vf04a_r1j_review_package with its output paths redirected to a NEW package folder, then adds the 40
benchmark images, three benchmark modes and per-subject contact sheets. Never overwrites a package.
Aero/Varon appear only as labelled visual references; they were never generation inputs.
"""
import json, shutil, zipfile, datetime, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import vf04a_r1j_review_package as base  # noqa: E402
import vfs02_benchmark as bm             # noqa: E402

VF = base.VF
PKG = "genesis-review-2026-12-13-vfs02-r2"   # v1 vfs02-benchmark package kept unchanged
ROOT = VF / "review" / PKG
base.PKG, base.ROOT, base.A = PKG, ROOT, ROOT / "assets"
CAND = VF / "style-lock/vfs02/candidates"
LOG = VF / "style-lock/vfs02/VFS02_LOG.md"
SHEETS_OUT = VF / "style-lock/vfs02/sheets"

SUBJ_LABEL = {k: f"VFS02 {k} - {v}" for k, v in bm.SUBJECT_TITLE.items()}
MODEL_LABEL = {k: bm.MODELS[k]["label"] for k in bm.ORDER}
V2 = VF / "style-lock/vfs02"
ROUNDS = [  # (key, revision label, candidate dir, file prefix, id prefix, observations, timings, script, prompt note)
    dict(key="r1", revision="VF-STYLE-02 R1 - graphic-novel painterly prompt", cand=V2 / "candidates", prefix="vfs02",
         idp="VFS02", obs=V2 / "observations.json", tim=V2 / "timings.json", script="scripts/vfs02_benchmark.py",
         prompt_label="Common semantic prompt (Addendum sec. 9 + 10)"),
    dict(key="r2", revision="VF-STYLE-02 R2 - semi-realistic anime-influenced prompt", cand=V2 / "candidates_r2",
         prefix="vfs02r2", idp="VFS02R2", obs=V2 / "observations_r2.json", tim=V2 / "timings_r2.json",
         script="scripts/vfs02r2_benchmark.py",
         prompt_label="Common semantic prompt (R2 style text from the owner's reference direction + Addendum sec. 10 subject)"),
]
REVISION = ROUNDS[0]["revision"]


def bench_candidates(R):
    out = []
    CAND, OBS, TIM, REVISION = R["cand"], json.loads(R["obs"].read_text(encoding="utf-8")), \
        json.loads(R["tim"].read_text(encoding="utf-8")), R["revision"]
    d = base.A / R["key"]; d.mkdir(parents=True, exist_ok=True)
    for mk in bm.ORDER:
        for s in "ABCD":
            for seed in bm.SEEDS:
                job = f"{R['prefix']}_{mk}_{s}_s{seed}"
                png, side = CAND / f"{job}_00.png", CAND / f"{job}.json"
                if not png.exists():
                    continue
                sc = json.loads(side.read_text(encoding="utf-8"))
                p = d / png.name; shutil.copy2(png, p)
                f = {"file": p.relative_to(ROOT).as_posix()}
                views = {"native": f}
                if s in "AB": views["portrait"] = f
                if s == "C": views["front"] = f
                smp = sc["sampling"]
                settings = ", ".join(f"{k}={v}" for k, v in smp.items()) + f", {sc['width']}x{sc['height']}, seed {seed}"
                ex = TIM[job]["server_execution_seconds"]
                t = (f"{ex} s ComfyUI execution" + (" (includes cold model load from disk)" if sc["includes_model_load"] else "")
                     + f"; client wall {sc['elapsed_seconds']} s (2 s poll)")
                limits = ["Native text-to-image output: no upscaling, inpainting, refinement or reference conditioning.",
                          "Same seed number across architectures does not mean equivalent latent conditions."]
                if mk == "qwen21turbo":
                    limits.append("Run on side-by-side ComfyUI 0.48.0 (production 0.22.2 lacks Qwen-Image 2.1 nodes). "
                                  "Negative prompt not applicable at the official CFG 1.")
                else:
                    limits.append("SDXL CLIP reads 77-token windows, so this model received the condensed structured "
                                  "version of the same subject (Addendum sec. 13).")
                if "ASSUMPTION" in sc["settings_source"]:
                    limits.append("Author publishes no complete settings; documented standard settings used (see record).")
                limits += OBS.get(job, {}).get("limitations", [])
                details = [
                    {"label": "Model", "text": f"{sc['model_label']} - {sc['model_family']}"},
                    {"label": "Model files", "text": ", ".join(f"{k}: {v}" for k, v in sc["model_files"].items())},
                    {"label": "Settings", "text": settings},
                    {"label": "Settings source", "text": sc["settings_source"]},
                    {"label": "Generation time", "text": t},
                    {"label": "Peak whole-GPU memory during job", "text": f"{sc.get('gpu_peak_mib')} MiB of {sc['gpu_total_mib']} MiB "
                     f"(baseline before model {sc['gpu_baseline_mib_before_model']} MiB; nvidia-smi 0.5 s sampling)"},
                    {"label": "Executed positive prompt", "text": sc["executed_positive"], "pre": True},
                    {"label": "Executed negative prompt", "text": sc["executed_negative"] or sc["negative_note"], "pre": True},
                    {"label": R["prompt_label"],
                     "text": sc["common_semantic_prompt"]["shared_rendering"] + "\n\n" + sc["common_semantic_prompt"]["subject"], "pre": True},
                ]
                out.append({
                    "id": f"{R['idp']}-{mk}-{s}-s{seed}",
                    "dims": {"character": SUBJ_LABEL[s], "revision": REVISION, "render": MODEL_LABEL[mk], "hair": "n/a",
                             "complexion": "n/a", "band": "n/a", "accessories": "n/a", "variant": f"s{seed}"},
                    "views": views, "status": "pending",
                    "summary": OBS.get(job, {}).get("note", f"{MODEL_LABEL[mk]} - {bm.SUBJECT_TITLE[s]}, seed {seed}."),
                    "caption": f"{MODEL_LABEL[mk]} | s{seed} | {ex} s",
                    "limitations": limits, "source": base.rel(png), "sha256": base.sha(png),
                    "workflow": f"{R['script']}; graph JSON in sidecar {base.rel(side)} and workflows/{job}.json",
                    "details": details})
    return out


def bench_sheets(cands, R):
    S = ROOT / "sheets"; S.mkdir(parents=True, exist_ok=True); SHEETS_OUT.mkdir(parents=True, exist_ok=True)
    try:
        F = ImageFont.truetype("arial.ttf", 20); FB = ImageFont.truetype("arialbd.ttf", 28)
    except Exception:
        F = FB = ImageFont.load_default()
    for s in "ABCD":
        tw, th = (360, 526) if s == "C" else (400, 400)
        W = 5 * (tw + 10) + 140; H = 70 + 2 * (th + 40)
        sh = Image.new("RGB", (W, H), (232, 228, 222)); d = ImageDraw.Draw(sh)
        d.text((14, 12), f"{R['revision']} - {bm.SUBJECT_TITLE[s]}", fill=(20, 20, 20), font=FB)
        for r, seed in enumerate(bm.SEEDS):
            y = 60 + r * (th + 40); d.text((14, y + th // 2), f"seed {seed}", fill=(20, 20, 20), font=F)
            for i, mk in enumerate(bm.ORDER):
                c = next((c for c in cands if c["id"] == f"{R['idp']}-{mk}-{s}-s{seed}"), None)
                x = 130 + i * (tw + 10)
                if r == 0: d.text((x, y + 4), MODEL_LABEL[mk][:34], fill=(20, 20, 20), font=F)
                if c:
                    sh.paste(Image.open(ROOT / c["views"]["native"]["file"]).convert("RGB").resize((tw, th), Image.LANCZOS), (x, y + 30))
        name = f"{R['idp']}_subject_{s}_overview.png"
        sh.save(S / name)
        if not (SHEETS_OUT / name).exists():
            shutil.copy2(S / name, SHEETS_OUT / name)


def main():
    if ROOT.exists():
        raise SystemExit(f"{ROOT} exists; never overwritten. Bump PKG.")
    ROOT.mkdir(parents=True)
    for f in ("index.html", "review.css", "review.js"):
        shutil.copy2(base.APP / f, ROOT / f)
    cat = base.build_catalog()
    benches = {R["key"]: bench_candidates(R) for R in ROUNDS}
    bench = [c for b in benches.values() for c in b]
    cat["candidates"] += bench
    cat["views"].append({"key": "native", "label": "Native generated image (full frame)"})
    cat["dimensions"] = [{"key": "character", "label": "Character / benchmark subject"},
                         {"key": "revision", "label": "Artwork revision / milestone"},
                         {"key": "render", "label": "Rendering profile / model"}] + cat["dimensions"][3:]
    cat["statuses"]["pending"]["label"] = "Candidate - pending owner review"
    REV2 = ROUNDS[1]["revision"]
    first2 = dict(revision=REV2, hair="n/a", complexion="n/a", band="n/a", accessories="n/a", variant=f"s{bm.SEEDS[0]}")
    first = dict(revision=REVISION, hair="n/a", complexion="n/a", band="n/a", accessories="n/a", variant=f"s{bm.SEEDS[0]}")
    refs = [{"id": "AERO-REF", "view": "portrait", "label": "Aero - approved avatar"},
            {"id": "VARON-REF", "view": "portrait", "label": "Varon - approved avatar"}]
    rubric = ("Rubric (owner judges): Genesis similarity 25% | facial construction & appeal 15% | abstraction 15% | "
              "anatomy 15% | material & clothing 10% | prompt adherence 10% | seed variation 5% | efficiency 5%. "
              "Do not pick on lighting, background or palette alone.")
    grid_common = {"type": "grid", "selectDims": ["character"], "colDim": "render", "rowDim": "variant",
                   "colOrder": [MODEL_LABEL[k] for k in bm.ORDER], "view": "native", "refs": refs,
                   "refsLabel": "Approved Aero / Varon artwork - VISUAL REFERENCE ONLY. Not generation inputs: "
                                "no benchmark graph contains any reference image."}
    bench_modes = [
        {"key": "bench-grid-r2", "label": "B0. Round 2 (semi-realistic anime-influenced) - overview grid",
         "filter": {"revision": REV2}, **grid_common,
         "note": "Round 2: same models, subjects, seeds and settings as Round 1; only the rendering language and negatives "
                 "changed, following the owner's style references (described in words; never generation inputs). " + rubric},
        {"key": "bench-r1r2", "label": "B0b. Round 1 vs Round 2 (same model / subject / seed)", "view": "native",
         "left": dict(character=SUBJ_LABEL["A"], render=MODEL_LABEL["qwen21turbo"], **first),
         "right": dict(character=SUBJ_LABEL["A"], render=MODEL_LABEL["qwen21turbo"], **first2),
         "note": "Left: Round 1 graphic-novel prompt. Right: Round 2 semi-real anime-influenced prompt. Change model, subject "
                 "or seed on both panels; synchronized zoom."},
        {"key": "bench-grid", "type": "grid", "label": "B1. Round 1 (graphic-novel prompt) - overview grid (all models, one subject)",
         "filter": {"revision": REVISION}, "selectDims": ["character"], "colDim": "render", "rowDim": "variant",
         "colOrder": [MODEL_LABEL[k] for k in bm.ORDER], "view": "native",
         "refs": refs, "refsLabel": "Approved Aero / Varon artwork - VISUAL REFERENCE ONLY. Not generation inputs: "
                                    "no benchmark graph contains any reference image.",
         "note": "Every model's native text-to-image result for the chosen subject, both seeds. Click a tile for full resolution. " + rubric},
        {"key": "bench-pair", "label": "B2. Native Model Benchmark - side by side (model / subject / seed)", "view": "native",
         "left": dict(character=SUBJ_LABEL["A"], render=MODEL_LABEL["qwen21turbo"], **first2),
         "right": dict(character=SUBJ_LABEL["A"], render=MODEL_LABEL["noobai11eps"], **first2),
         "note": "Choose subject, model and seed independently per panel; synchronized zoom/pan for detail. Open "
                 "'Generation record' for the exact executed prompts, settings, timing and GPU memory. " + rubric},
        {"key": "bench-ref", "label": "B3. Benchmark result vs approved reference (reference NOT an input)", "syncView": False,
         "leftView": "native", "rightView": "portrait",
         "left": dict(character=SUBJ_LABEL["A"], render=MODEL_LABEL["qwen21turbo"], **first2),
         "right": dict(character="Aero", revision="approved reference", render="Genesis Kinetic Realism (approved)",
                       hair="approved", complexion="approved", band="n/a", accessories="n/a", variant="-"),
         "note": "A benchmark image beside the approved Aero/Varon artwork for human judgement of rendering similarity. "
                 "Aero/Varon were never given to any model in VF-STYLE-02."},
    ]
    # keep the reference's variant key as stored in the base catalog
    bench_modes[4]["right"]["variant"] = next(c for c in cat["candidates"] if c["id"] == "AERO-REF")["dims"]["variant"]
    cat["modes"] = bench_modes + cat["modes"]
    cat["title"] = "Genesis Visual Forge - review"
    cat["subtitle"] = ("VF-STYLE-02 Native Model Benchmark - Genesis Style Lock - Rassira appearance - local, private")
    cat["generated"] = datetime.datetime.now().isoformat(timespec="seconds")
    (ROOT / "catalog.json").write_text(json.dumps(cat, indent=2), encoding="utf-8")
    (ROOT / "catalog.js").write_text("window.REVIEW_CATALOG = " + json.dumps(cat, indent=1) + ";\n", encoding="utf-8")
    base.sheets(cat)
    for R in ROUNDS:
        bench_sheets(benches[R["key"]], R)
    wf = ROOT / "workflows"; wf.mkdir()
    for p in sorted(list((V2 / "candidates").glob("vfs02_*.json")) + list((V2 / "candidates_r2").glob("vfs02r2_*.json"))):
        sc = json.loads(p.read_text(encoding="utf-8"))
        (wf / p.name).write_text(json.dumps(sc["workflow_graph"], indent=2), encoding="utf-8")
        shutil.copy2(p, wf / p.name.replace(".json", ".sidecar.json"))
    shutil.copy2(VF / "vf04a/R1G_R1_1_LOG.md", ROOT / "PROVENANCE_AND_LIMITATIONS.md")
    shutil.copy2(VF / "style-lock/VFS01_LOG.md", ROOT / "VFS01_STYLE_LOCK_LOG.md")
    if LOG.exists():
        shutil.copy2(LOG, ROOT / "VFS02_BENCHMARK_LOG.md")
    for extra in ("model_verification.json", "timings.json", "observations.json", "HASHES_VFS02.txt",
                  "timings_r2.json", "observations_r2.json", "HASHES_VFS02_R2.txt"):
        if (VF / "style-lock/vfs02" / extra).exists():
            shutil.copy2(VF / "style-lock/vfs02" / extra, ROOT / extra)
    files = sorted(p for p in ROOT.rglob("*") if p.is_file())
    manifest = {"package": PKG, "generated": cat["generated"], "open": "index.html",
                "files": [{"path": p.relative_to(ROOT).as_posix(), "sha256": base.sha(p), "bytes": p.stat().st_size} for p in files]}
    (ROOT / "MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    z = VF / "review" / f"{PKG}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(ROOT.rglob("*")):
            if p.is_file():
                zf.write(p, f"{PKG}/{p.relative_to(ROOT).as_posix()}")
    print(len(bench), "benchmark candidates;", len(files) + 1, "files;", z, z.stat().st_size // 1024, "KiB; zip sha256", base.sha(z))


if __name__ == "__main__":
    main()
