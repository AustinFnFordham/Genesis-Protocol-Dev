"""CC-011: processor integration of the gameplay contracts on throwaway sandbox campaigns (never a protected campaign)."""
import hashlib, json, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import contracts as C  # noqa: E402

REPO = HERE.parents[2]
FX = json.loads((REPO / "development/cc009/fixtures/hask_r2_round9_10.json").read_text())
PROTECT = ["campaigns/starwars_litrpg/runs/hask_meadow_r2/records/events.jsonl", "campaigns/starwars_litrpg/runs/hask_meadow_r2/hidden/events.jsonl",
           "campaigns/starwars_litrpg/runs/sandbox/records/events.jsonl", "api_bridge/gm/aero_character_runtime.yml"]
sha = lambda p: hashlib.sha256((REPO / p).read_bytes()).hexdigest()
BEFORE = [sha(p) for p in PROTECT]
fails = []
def ok(cond, msg, extra=""):
    print(("ok " if cond else "FAIL ") + msg + ("" if cond else " " + str(extra)[:400]))
    if not cond: fails.append(msg)

def campaign(root):
    root = Path(root); (root / "hidden").mkdir(); (root / "records").mkdir()
    (root / "hidden/dice_state.json").write_text(json.dumps({"seed": 1, "turn_no": 1, "draws_used": 0, "roll_count": 0}))
    (root / "records/roll_log.jsonl").write_text("")
    seed = {"event_id": "evt_0001", "session": 1, "turn_no": 1, "world_time": "t0", "actor": "gm", "kind": "scene_state", "summary": "sandbox start",
            "visibility": "player", "knowledge_type": "fact", "known_to": [], "caused_by": [], "roll_ids": [], "tags": [], "details": {}}
    (root / "records/events.jsonl").write_text(json.dumps(seed) + "\n")
    lease = root / "lease.json"; lease.write_text(json.dumps({"holder": "worker", "expires_ms": int(time.time() * 1000) + 600000}))
    return root, lease

def events(camp): return C.ledger.validate_all(camp)[0]
CTX = json.loads(json.dumps(FX["contexts"]["round10_start"]["ctx"])); CTX["contract_features"] = ["provisional_reservation"]
DECL = {"actor": "aero", "source": "composer", "freeform": "", "speech": None, "actions": [], "bonus_actions": [], "movement": None, "objects": [], "reactions": [],
        "unmapped": ["Step inside, check behind me, then close the door"]}
BASIS = "GM ruling citing ACTION_ECONOMY_RULING §1"

# ---------- 1. manifest ----------
m = C.build_manifest(CTX, "sandbox-b", True, "Hosted sandbox")
js = json.loads(subprocess.run(["node", "-e", "const T=require(process.argv[1]);const m=JSON.parse(process.argv[2]);process.stdout.write(JSON.stringify({d:T.manifestDigest(m),ok:!!T.manifestOf({capability_manifest:m})}))",
                                str(C.UI / "turn_contract.js"), json.dumps(m)], capture_output=True, text=True).stdout)
ok(js["d"] == m["digest"] and js["ok"], "1. the server manifest's digest equals the JS contract's, and the contract accepts it", js)
ok(C.build_manifest(CTX, "sandbox-b", True, "Hosted sandbox")["digest"] == m["digest"], "1b. the digest is stable across builds")
uni = dict(CTX, options=CTX["options"] + [{"id": "écho_ß_☆", "slot": "action", "label": "x"}])
mu = C.build_manifest(uni, "sandbox-b", True)
ju = subprocess.run(["node", "-e", "const T=require(process.argv[1]);process.stdout.write(T.manifestDigest(JSON.parse(process.argv[2])))", str(C.UI / "turn_contract.js"), json.dumps(mu)], capture_output=True, text=True).stdout
ok(ju == mu["digest"], "1c. digest parity holds for non-ASCII ids (UTF-16 FNV)", (ju, mu["digest"]))
ok(m["rules"]["extra_object_interaction"] == "action" and "ACTION_ECONOMY_RULING" in m["rules"]["basis"] and "test limit" in m["fixture"]["meaning"], "1d. rules restrictions and fixture limits are separate sections")
resp = C.gateway_manifest_response("sandbox-b", {"revision": 7, "ledger_head": "evt_0007", "turn_context": CTX}, "sandbox-b", True)
ok(resp["context_id"] == CTX["context_id"] and resp["capability_manifest"]["authored_by"] == "server", "1e. gateway response carries the manifest for the current context")

with tempfile.TemporaryDirectory() as tmp:
    camp, lease = campaign(tmp)
    act = {"action_id": "amw_c11_a", "declaration": DECL}
    # ---------- 2. reservation lifecycle ----------
    r = C.reserve(camp, act, CTX, lease, "worker", "t1")
    ok(r["held"] and events(camp)[-1]["kind"] == "reservation_held", "2. reserving a custom combat note commits reservation_held")
    r2 = C.reserve(camp, act, CTX, lease, "worker", "t1")
    ok(r2["batch"] == r["batch"] and sum(e["kind"] == "reservation_held" for e in events(camp)) == 1, "2b. a retried reservation is idempotent (one event)")
    st = C.fold_reservations(events(camp))["amw_c11_a"]
    ok(st["state"] == "held" and st["reserved"] == {"action": 1}, "2c. replay of committed events shows the action held, not spent", st)
    n_before = len(events(camp))
    try:
        C.reconcile(camp, "amw_c11_a", {"cost": "bonus_action", "basis": BASIS}, lease, "worker", "t2") if False else C.reconcile(camp, "amw_c11_a", {"cost": "reaction", "amount": 2, "basis": BASIS}, lease, "worker", "t2")
        ok(False, "2d. an unaffordable ruling must be refused")
    except C.Refused as e:
        ok(e.code == "RULED_COST_UNAVAILABLE" and len(events(camp)) == n_before, "2d. an unaffordable ruling is refused and writes nothing", e.code)
    crashed = []
    def crash(rel): crashed.append(rel); raise RuntimeError("injected")
    try:
        C.reconcile(camp, "amw_c11_a", {"cost": "object_interaction", "basis": BASIS}, lease, "worker", "t2", after_stream=crash)
    except RuntimeError:
        pass
    try:
        C.ledger.load_all(camp); ok(False, "2e. a half-written settlement must not be readable")
    except ValueError:
        ok(crashed != [], "2e. a crash mid-settlement leaves the ledger gated (unreadable) until recovery")
    rec = C.reconcile(camp, "amw_c11_a", {"cost": "object_interaction", "basis": BASIS}, lease, "worker", "t2")
    d = events(camp)[-1]["details"]
    ok(rec["status"] in ("committed", "duplicate") and sum(x["kind"] == "reservation_reconciled" for x in events(camp)) == 1 and d["charged"] == {"object_interaction": 1} and d["released"] == {"action": 1} and d["budget_after"]["action"] == CTX["budget"].get("action", 1),
       "2f. recovery finishes the accepted settlement exactly once: OI charged, held action returned, no double charge", d)
    ok(C.reconcile(camp, "amw_c11_a", {"cost": "object_interaction", "basis": BASIS}, lease, "worker", "t2")["status"] == "duplicate", "2g. a repeated ruling is a duplicate, not a second charge")
    try:
        C.release(camp, "amw_c11_a", {"status": "cancelled", "context_id": CTX["context_id"]}, CTX, lease, "worker", "t3")
        ok(sum(e["kind"] in ("reservation_reconciled", "reservation_released") for e in events(camp)) == 1, "2h. release after settlement does not add a second outcome")
    except C.Refused as e:
        ok(e.code in ("ALREADY_SETTLED", "NO_HELD_RESERVATION"), "2h. release after settlement is refused", e.code)
    ok(C.fold_reservations(events(camp))["amw_c11_a"]["state"] == "reconciled", "2i. replay: reconciled exactly once")
    # release paths
    for aid, action, why in [("amw_c11_b", {"status": "cancelled", "context_id": CTX["context_id"]}, None), ("amw_c11_c", {"status": "processing", "context_id": "evt_9999"}, None),
                             ("amw_c11_d", {"status": "processing", "context_id": CTX["context_id"]}, "interrupted")]:
        C.reserve(camp, {"action_id": aid, "declaration": DECL}, CTX, lease, "worker", "t4")
        C.release(camp, aid, action, CTX, lease, "worker", "t4", why=why)
    f = C.fold_reservations(events(camp))
    ok(f["amw_c11_b"]["why"].startswith("abandoned") and f["amw_c11_c"]["why"] == "stale" and f["amw_c11_d"]["why"] == "interrupted" and all(f[a]["state"] == "released" for a in ("amw_c11_b", "amw_c11_c", "amw_c11_d")),
       "2j. abandoned, stale and interrupted actions release their reservation", {k: (v["state"], v.get("why")) for k, v in f.items()})
    C.reserve(camp, {"action_id": "amw_c11_e", "declaration": DECL}, CTX, lease, "worker", "t5")
    try:
        C.release(camp, "amw_c11_e", {"status": "adjudicating", "context_id": CTX["context_id"]}, CTX, lease, "worker", "t5"); ok(False, "2k. must refuse")
    except C.Refused as e:
        ok(e.code == "STILL_ADJUDICATING", "2k. an action still being adjudicated keeps its reservation", e.code)
    try:
        C.reconcile(camp, "amw_c11_e", {"cost": "action"}, lease, "worker", "t5"); ok(False, "2l. must refuse")
    except C.Refused as e:
        ok(e.code == "COST_WITHOUT_BASIS", "2l. a ruling without a rule basis charges nothing", e.code)
    live = json.loads(json.dumps(FX["contexts"]["round10_start"]["ctx"]))
    ok(not C.reserve(camp, {"action_id": "amw_c11_f", "declaration": DECL}, live, lease, "worker", "t6")["held"], "2m. without the sandbox feature nothing is reserved (live behaviour unchanged)")
    # ---------- 3. substeps ----------
    adj = {"action_id": "amw_c11_a", "step_id": "u1", "actor": "aero", "substeps": [{"text": "Enter shed", "status": "completed"}, {"text": "Check behind", "status": "completed"},
                                                                                 {"text": "Close door", "status": "pending", "reason": "both hands were occupied"}]}
    s1 = C.commit_substeps(camp, adj, lease, "worker", "t7")
    ok(len(s1["events"]) == 3 and all(events(camp)[-1 - i]["kind"] == "substep_resolved" for i in range(3)), "3. adjudicated substeps commit as three events")
    ok(C.commit_substeps(camp, adj, lease, "worker", "t7") == s1, "3b. a retried substep commit is idempotent")
    try:
        C.commit_substeps(camp, dict(adj, step_id="u2", substeps=[{"text": "Fly", "status": "probably"}]), lease, "worker", "t7"); ok(False, "3c")
    except C.Refused as e:
        ok(e.code == "BAD_SUBSTEP", "3c. an invalid substep status is refused before anything is written", e.code)
    # ---------- 4. hand state ----------
    try:
        C.record_hands(camp, "aero", {"left": {"item": "hatch", "kind": "held_object"}, "right": None}, "h0", lease, "worker", "t8"); ok(False, "4")
    except C.Refused as e:
        ok(e.code == "BAD_HANDS", "4. a held world object needs a label", e.code)
    h = C.record_hands(camp, "aero", {"left": {"item": "hatch", "kind": "held_object", "label": "holding the hatch open"}, "right": {"item": "lightsaber", "kind": "inventory"}}, "h1", lease, "worker", "t8")
    ok(events(camp)[-1]["kind"] == "hand_state" and events(camp)[-1]["details"]["hands"]["left"]["kind"] == "held_object", "4b. held non-inventory objects commit as structured hand_state")
    # ---------- 6. transitions ----------
    scene = json.loads((C.UI / "fixtures/hask_r2_sequencer.json").read_text())
    pending = [{"id": "p1", "type": "action", "option": "push_cart", "text": "Push the cart"}, {"id": "p2", "type": "speech", "text": "Wick, low light."}]
    tr, t = C.record_transition(camp, scene, CTX, pending, "scene-to-combat-1", lease, "worker", "t9")
    e = events(camp)[-1]
    ok(e["kind"] == "mode_transition" and e["details"]["from"] == "scene" and e["details"]["to"] == "combat" and e["details"]["executed"] == [] and e["details"]["charged"] == {},
       "6. entering combat is committed as a mode_transition that runs and charges nothing", e["details"])
    ok({c["status"] for c in e["details"]["carried"]} <= {"needs_reauthorization", "invalid_in_mode"} and len(e["details"]["carried"]) == 2, "6b. pending intentions are carried and revalidated")
    tr2, _ = C.record_transition(camp, CTX, scene, pending, "combat-to-scene-1", lease, "worker", "t10")
    ok(events(camp)[-1]["details"]["to"] == "scene" and C.record_transition(camp, CTX, scene, pending, "combat-to-scene-1", lease, "worker", "t10")[0] == tr2, "6c. back to the scene; idempotent on retry")
    final = events(camp)
    ok(not C.ledger.validate_all(camp)[1] and [x["event_id"] for x in final] == [f"evt_{n:04d}" for n in range(1, len(final) + 1)], "R. the sandbox ledger validates, with contiguous ids", C.ledger.validate_all(camp)[1][:2])
    (Path(__file__).resolve().parents[3] / "development/cc011/evidence").mkdir(parents=True, exist_ok=True)
    (Path(__file__).resolve().parents[3] / "development/cc011/evidence/sandbox_events.json").write_text(json.dumps([x for x in final if "cc011" in x.get("tags", [])], indent=1) + "\n")

ok([sha(p) for p in PROTECT] == BEFORE, "no protected campaign or sheet changed")
print(f"{len(fails)} FAILED" if fails else "all passed")
sys.exit(1 if fails else 0)
