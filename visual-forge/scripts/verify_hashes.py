"""Verify refs/HASHES.txt (bare names under refs/aero|varon), DERIVATIVE_HASHES.txt and refs/HASHES_VF03.txt."""
import hashlib, sys
from pathlib import Path
VF = Path("E:/StarWars/visual-forge")
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(listfile, resolver):
    bad = n = 0
    for line in listfile.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        dig, name = line.split(None, 1); name = name.lstrip("*")
        p = resolver(name); n += 1
        if p is None or not p.exists() or h(p) != dig:
            bad += 1; print("MISMATCH", listfile.name, name)
    print(f"{listfile.name}: {n-bad}/{n} OK"); return bad
def ref_res(name):
    for sub in ("aero", "varon"):
        p = VF / "refs" / sub / name
        if p.exists(): return p
bad = check(VF/"refs/HASHES.txt", ref_res)
bad += check(VF/"DERIVATIVE_HASHES.txt", lambda n: VF/n)
if (VF/"refs/HASHES_VF03.txt").exists(): bad += check(VF/"refs/HASHES_VF03.txt", lambda n: VF/"refs"/n)
if (VF/"vf03/VF03_HASHES.txt").exists(): bad += check(VF/"vf03/VF03_HASHES.txt", lambda n: VF/n)
sys.exit(1 if bad else 0)
