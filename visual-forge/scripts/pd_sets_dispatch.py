"""Run pd_sets_fit (cut + fit) for each gear set as soon as all its generations exist, a few sets in parallel."""
import os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_sets_gen as SG
R = Path("E:/StarWars/visual-forge/paperdoll"); LOG = R / "sets" / "logs"; LOG.mkdir(parents=True, exist_ok=True)
N = int(os.environ.get("DISPATCH_N", "6")); PY = sys.executable
todo = [s for s in SG.SETS if not (R / "sets" / "fit" / s / "fit_report.json").exists()]
run = {}
while todo or run:
    for s, p in list(run.items()):
        if p.poll() is not None: print(s, "exit", p.returncode, flush=True); del run[s]
    for s in list(todo):
        if len(run) >= N: break
        seed = SG.SEED0 + list(SG.SETS).index(s) + 1
        last = R / SG.STAGE / f"pd_{SG.STAGE}_{s}_gloves_claw_s{seed}_00.png"
        if last.exists():
            env = dict(os.environ, SETS_ONLY=s, SETS_STEP="all")
            run[s] = subprocess.Popen([PY, "pd_sets_fit.py"], env=env, stdout=open(LOG / f"fit_{s}.log", "w"), stderr=subprocess.STDOUT)
            todo.remove(s); print(s, "start", time.strftime("%H:%M:%S"), flush=True)
    time.sleep(5)
print("all done", flush=True)
