"""Select the round-2/3 asset-library deliverables for the owner-requested GitHub push (2026-12-14).
Excludes: Rowan's Rhowarr originals and anything depicting Rhowarr (bases, composites, expressions, his mannequin and
species-variant generations on it), the style references (ref01-ref15) and every JPEG, refs/ and anatomy-reference/,
debug diagnostics, and zips/upload staging. Prints the list (relative to visual-forge/) and the total size."""
import sys, re
from pathlib import Path
VF = Path("E:/StarWars/visual-forge"); P = VF / "paperdoll"
sel = []
def add(p):
    if p.is_file(): sel.append(p)
for p in (VF / "scripts").glob("*"):
    if p.suffix in (".py", ".sh", ".md"): add(p)
for n in ("PAPERDOLL_LOG.md", "PAPERDOLL_SPEC.md", "PAPERDOLL_SPEC_r1_2026-12-13.md", "HASHES_PAPERDOLL.txt"): add(P / n)
A = P / "assets"
for p in A.rglob("*"):
    rel = p.relative_to(A).parts
    if rel[0] in ("upload",) or p.suffix in (".log",): continue
    add(p)
for sid_dir in (P / "sets" / "fit").iterdir():
    if not (sid_dir.name.startswith("sw_") or re.match(r"g\d\d_", sid_dir.name)): continue
    for p in sid_dir.rglob("*"):
        parts = p.relative_to(sid_dir).parts
        if p.name.startswith(("diag_", "stretch_")): continue
        if parts[0] == "rhowarr" and not p.name.endswith("_GW1.png"): continue   # garment layers only, no Rhowarr images
        add(p)
for p in (P / "hair" / "fit").rglob("*"): add(p)
for p in (P / "hair").glob("pd_hair_*"): add(p)
for p in (P / "expr" / "layers").rglob("*"):
    if "rhowarr" not in p.parts: add(p)
for p in (P / "expr").glob("pd_expr_*"):
    if "rhowarr" not in p.name: add(p)
for p in (P / "selected").glob("*_GW1.png"):
    if not p.name.startswith("rhowarr"): add(p)
for p in (P / "sets" / "review").glob("GS*_g*.webp"): add(p)                      # gown sheets: Rassira + Togruta only
for p in (P / "sets" / "key").glob("*.png"):
    if "rhowarr" not in p.name: add(p)
for st in ([] if "--no-raw" in sys.argv else ["setsw", "setsg"]):
    for p in (P / st).glob("*"):
        if re.search(r"_(crest|claw)_s\d+", p.name): continue                     # generated on Rhowarr's mannequin
        add(p)
bad = [p for p in sel if p.suffix.lower() in (".jpg", ".jpeg") or "rhowarr" in str(p).lower() and not p.name.endswith("_GW1.png")]
bad += [p for p in sel if p.stat().st_size > 95e6]
tot = sum(p.stat().st_size for p in sel)
Path(sys.argv[1]).write_text("\n".join(str(p.relative_to(VF)).replace("\\", "/") for p in sel), encoding="utf-8")
print(len(sel), "files", round(tot / 1e6), "MB; flagged:", [str(b) for b in bad][:10])
