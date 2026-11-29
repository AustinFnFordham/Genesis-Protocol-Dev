#!/usr/bin/env python3
"""CC-011 gameplay-contract integration for the sandbox processor and gateway (NONCANONICAL until adopted).

No second rules engine: every judgement (reservation, cost reconciliation, substep shape, mode transition, rules,
manifest digest) comes from campaigns/starwars_litrpg/ui/turn_contract.js through its `contract` CLI. This module only:
  * builds the server-authored capability manifest (digest identical to the JS contract's),
  * turns contract results into ledger event drafts, and
  * commits them with the existing atomic, idempotent ledger batch (litrpg-ledger/batch.py).

Idempotency and replay: every write has a deterministic batch id. The exact request is persisted before it is applied, so a
retry after a crash finishes the identical bytes and a retry after success returns the stored receipt. Reservation
settlement (reconcile or release) shares ONE batch id per action, so exactly one of them can ever commit.

CLI:
  contracts.py manifest <ctx.json> --fixture-id ID [--limited] [--note TEXT]
  contracts.py fold <campaign_dir>
  contracts.py commit <campaign_dir> <drafts.json> --batch-id ID --lease LEASE.json [--run worker]
"""
import argparse, hashlib, json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
UI = REPO / "campaigns/starwars_litrpg/ui"
sys.path.insert(0, str(REPO / ".claude/skills/litrpg-ledger"))
import ledger  # noqa: E402
import batch   # noqa: E402

MANIFEST_SCHEMA = "genesis-capability-manifest/0.1"
MANIFEST_VERSION = "1"


class Refused(Exception):
    def __init__(self, code, message, **extra):
        super().__init__(message); self.code = code; self.extra = extra


# ---------------- the contract (single source of rules) ----------------
def contract(fn, ctx, args):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as c:
        json.dump(ctx or {}, c)
    p = subprocess.run(["node", str(UI / "turn_contract.js"), "contract", fn, c.name, "-"], input=json.dumps(args or {}), capture_output=True, text=True)
    Path(c.name).unlink(missing_ok=True)
    if p.returncode != 0:
        raise Refused("CONTRACT_ERROR", p.stderr.strip() or "contract call failed")
    return json.loads(p.stdout)


# ---------------- capability manifest (server-authored) ----------------
def _fnv(text):
    """FNV-1a 32-bit over UTF-16 code units, exactly as turn_contract.js fnv()."""
    h = 2166136261
    units = text.encode("utf-16-le")
    for i in range(0, len(units), 2):
        h ^= units[i] | (units[i + 1] << 8)
        h = (h * 16777619) & 0xFFFFFFFF
    return format(h, "08x")


def _js(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)


def build_manifest(ctx, fixture_id, limited, note=None):
    """What THIS hosted fixture can do (fixture limits) — kept apart from what the rules forbid (`rules`)."""
    ids = lambda key: sorted({x.get("id") for x in (ctx.get(key) or []) if isinstance(x, dict) and x.get("id")})
    supported = {"options": ids("options"), "objects": ids("objects"), "movement": ids("movement"), "reactions": ids("reactions")}
    m = {"schema": MANIFEST_SCHEMA, "version": MANIFEST_VERSION, "fixture_id": fixture_id, "limited": bool(limited), "authored_by": "server",
         "generated_from": {"context_id": ctx.get("context_id"), "mode": ctx.get("mode")},
         "fixture": {"meaning": "capabilities this hosted test includes; absence here is a test limit, not a rules judgment"},
         "rules": dict(contract("rules", ctx, {}), meaning="restrictions the active ruleset imposes; these are real rules"),
         "supported": supported}
    if note:
        m["note"] = note
    m["digest"] = _fnv(_js([m["fixture_id"], m["limited"], m["supported"]]))
    return m


def gateway_manifest_response(campaign_id, public_state, fixture_id, limited, note=None):
    """The response a gateway returns for GET /v1/campaigns/{id}/capabilities (and embeds in /state)."""
    ctx = public_state.get("turn_context") or {}
    return {"campaign_id": campaign_id, "revision": public_state.get("revision"), "ledger_head": public_state.get("ledger_head"),
            "context_id": ctx.get("context_id"), "capability_manifest": build_manifest(ctx, fixture_id, limited, note)}


# ---------------- atomic, idempotent ledger writes ----------------
def _receipt_result(camp, batch_id):
    r = camp / "hidden/ledger_batch_receipts" / (batch.digest(batch_id.encode()) + ".json")
    return json.loads(r.read_text())["result"] if r.exists() and not (camp / "hidden/ledger_batch_pending.json").exists() else None


def _apply(camp, batch_id, drafts, lease, run, after_stream=None):
    camp = Path(camp)
    store = camp / "hidden/contract_requests"; store.mkdir(parents=True, exist_ok=True)
    saved = store / (batch.digest(batch_id.encode()) + ".json")
    if saved.exists():
        request = json.loads(saved.read_text())        # retry: finish exactly the accepted request
        done = _receipt_result(camp, batch_id)
        if done:
            return done
    else:
        events, problems = ledger.validate_all(camp)
        if problems:
            raise Refused("LEDGER_INVALID", "the ledger must validate before a contract write", problems=problems[:3])
        request = {"batch_id": batch_id, "expected_revision": len(events), "expected_head": events[-1]["event_id"] if events else None, "events": drafts}
        batch.durable_json(saved, request)
    return batch.apply(camp, request, lease, run, ledger, after_stream=after_stream)


def recover(camp, lease, run):
    """Finish an accepted contract batch left pending by a crash, from its persisted request. Safe to call any time."""
    camp = Path(camp); pending = camp / "hidden/ledger_batch_pending.json"
    if not pending.exists():
        return None
    bid = json.loads(pending.read_text())["batch_id"]
    saved = camp / "hidden/contract_requests" / (batch.digest(bid.encode()) + ".json")
    if not saved.exists():
        raise Refused("FOREIGN_PENDING_BATCH", "another writer's batch is pending; recover it through its own owner first", batch_id=bid)
    return batch.apply(camp, json.loads(saved.read_text()), lease, run, ledger)


def _draft(kind, summary, details, *, world_time, turn_no=0, session=1, actor="gm", visibility="player", causes=None):
    return {"session": session, "turn_no": turn_no, "world_time": world_time, "actor": actor, "kind": kind, "summary": summary, "visibility": visibility,
            "knowledge_type": "fact", "known_to": [], "caused_by": list(causes or []), "roll_ids": [], "tags": ["cc011"], "details": details}


def _events(camp):
    events, problems = ledger.validate_all(Path(camp))
    if problems:
        raise Refused("LEDGER_INVALID", "ledger invalid", problems=problems[:3])
    return events


# ---------------- 1. provisional reservations ----------------
def fold_reservations(events):
    """Replay: the reservation state of every action, from committed events only."""
    out = {}
    for e in events:
        d = e.get("details") or {}
        if e["kind"] == "reservation_held":
            out[d["action_id"]] = {"state": "held", "event": e["event_id"], "reserved": d["reserved"], "budget": d["budget_at_reservation"], "context_id": d["context_id"]}
        elif e["kind"] in ("reservation_reconciled", "reservation_released") and d.get("action_id") in out:
            out[d["action_id"]].update(state="reconciled" if e["kind"] == "reservation_reconciled" else "released", settled_by=e["event_id"],
                                       charged=d.get("charged"), released=d.get("released"), why=d.get("why"))
    return out


def reserve(camp, action, ctx, lease, run, world_time):
    recover(camp, lease, run)
    v = contract("validate_reserve", ctx, {"declaration": action["declaration"]})
    if not v["legal"]:
        raise Refused("NOT_LEGAL", "the declaration is not legal; nothing reserved", preflight=v["preflight"])
    reserved = (v["used"] or {}).get("reserved")
    if not reserved:
        return {"held": False, "info": [i["code"] for i in v["info"]]}
    d = {"action_id": action["action_id"], "context_id": ctx.get("context_id"), "reserved": reserved, "budget_at_reservation": ctx.get("budget") or {}}
    res = _apply(camp, "rsv-hold:" + action["action_id"], [_draft("reservation_held", f"Main Action held for {action['action_id']} until the GM rules its cost", d, world_time=world_time)], lease, run)
    return {"held": True, "batch": res}


def _settle(camp, action_id, draft, lease, run, after_stream=None):
    try:   # one settlement per action: reconcile and release share this batch id
        return _apply(camp, "rsv-final:" + action_id, [draft], lease, run, after_stream=after_stream)
    except ValueError as error:
        raise Refused("ALREADY_SETTLED", str(error))


def reconcile(camp, action_id, ruling, lease, run, world_time, after_stream=None):
    recover(camp, lease, run)
    st = fold_reservations(_events(camp)).get(action_id)
    if not st or st["state"] != "held":
        done = _receipt_result(Path(camp), "rsv-final:" + action_id)
        if done:
            return {"status": "duplicate", "batch": done}
        raise Refused("NO_HELD_RESERVATION", "nothing is held for this action", state=st and st["state"])
    out = contract("reconcile", {}, {"budget": st["budget"], "reserved": st["reserved"], "ruling": ruling})
    if not out.get("ok"):
        raise Refused(out.get("code", "RECONCILE_FAILED"), "the ruled cost cannot be charged; nothing changed")
    d = {"action_id": action_id, "ruling": ruling, "charged": out["charged"], "released": out["released"], "budget_after": out["budget"], "reservation": st["event"]}
    return {"status": "committed", "batch": _settle(camp, action_id, _draft("reservation_reconciled", f"Cost ruled for {action_id}: {ruling.get('cost')}", d, world_time=world_time, causes=[st["event"]]), lease, run, after_stream)}


def release(camp, action_id, action, ctx, lease, run, world_time, why=None):
    recover(camp, lease, run)
    st = fold_reservations(_events(camp)).get(action_id)
    if not st or st["state"] != "held":
        done = _receipt_result(Path(camp), "rsv-final:" + action_id)
        if done:
            return {"status": "duplicate", "batch": done}
        raise Refused("NO_HELD_RESERVATION", "nothing is held for this action")
    state = contract("reservation_state", ctx, {"reservation": st["reserved"], "action": action})
    if state["held"] and why != "interrupted":
        raise Refused("STILL_ADJUDICATING", "the action is still being adjudicated; it keeps its reservation")
    d = {"action_id": action_id, "why": why or state["why"], "released": st["reserved"], "reservation": st["event"]}
    return {"status": "committed", "batch": _settle(camp, action_id, _draft("reservation_released", f"Held action released for {action_id} ({d['why']})", d, world_time=world_time, causes=[st["event"]]), lease, run)}


# ---------------- 3. structured compound substeps ----------------
def commit_substeps(camp, adjudication, lease, run, world_time):
    recover(camp, lease, run)
    out = contract("substeps", {}, adjudication)
    if not out.get("ok"):
        raise Refused(out.get("code", "BAD_SUBSTEPS"), "substeps refused; nothing written")
    drafts = [_draft("substep_resolved", f"{e['details']['text']}: {e['details']['status']}", dict(e["details"]), world_time=world_time,
                     actor=adjudication.get("actor", "gm")) for e in out["events"]]
    return _apply(camp, f"substeps:{adjudication['action_id']}:{adjudication['step_id']}", drafts, lease, run)


# ---------------- 4. structured hand state ----------------
HAND_KINDS = ("inventory", "held_object")


def record_hands(camp, actor, hands, key, lease, run, world_time, causes=None):
    recover(camp, lease, run)
    for side in ("left", "right"):
        h = hands.get(side)
        if h is None:
            continue
        if not isinstance(h, dict) or not h.get("item") or h.get("kind", "inventory") not in HAND_KINDS:
            raise Refused("BAD_HANDS", f"{side} hand must be null or {{item, kind: inventory|held_object}}")
        if h.get("kind") == "held_object" and not h.get("label"):
            raise Refused("BAD_HANDS", "a held world object needs a label (what is being held)")
    d = {"actor": actor, "hands": {"left": hands.get("left"), "right": hands.get("right")}}
    return _apply(camp, "hands:" + key, [_draft("hand_state", f"{actor}'s hands", d, world_time=world_time, causes=causes)], lease, run)


# ---------------- 6. mode transitions ----------------
def record_transition(camp, prev_ctx, next_ctx, pending, key, lease, run, world_time):
    recover(camp, lease, run)
    t = contract("transition", next_ctx, {"prev_ctx": prev_ctx, "pending": pending})
    if t["executed"] or t["charged"]:
        raise Refused("TRANSITION_EXECUTED", "a mode transition never executes or charges anything")
    carried = [{"step_id": c["step"].get("id"), "text": c["step"].get("text") or c["step"].get("option"), "status": c["status"], "reasons": c["reasons"]} for c in t["carried"]]
    d = {"from": t["from"], "to": t["to"], "changed": t["changed"], "carried": carried, "executed": [], "charged": {}, "by": "encounter_controller"}
    return _apply(camp, "mode:" + key, [_draft("mode_transition", f"Mode {t['from']} → {t['to']}", d, world_time=world_time)], lease, run), t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifest"); m.add_argument("ctx"); m.add_argument("--fixture-id", required=True); m.add_argument("--limited", action="store_true"); m.add_argument("--note")
    f = sub.add_parser("fold"); f.add_argument("campaign")
    c = sub.add_parser("commit"); c.add_argument("campaign"); c.add_argument("drafts"); c.add_argument("--batch-id", required=True); c.add_argument("--lease", required=True); c.add_argument("--run", default="worker")
    a = ap.parse_args(argv)
    if a.cmd == "manifest":
        print(json.dumps(build_manifest(json.loads(Path(a.ctx).read_text()), a.fixture_id, a.limited, a.note), indent=1))
    elif a.cmd == "commit":   # sandbox harnesses: commit prepared drafts through the same atomic, idempotent path
        recover(a.campaign, Path(a.lease), a.run)
        print(json.dumps(_apply(Path(a.campaign), a.batch_id, json.loads(Path(a.drafts).read_text()), Path(a.lease), a.run)))
    elif a.cmd == "fold":
        print(json.dumps(fold_reservations(_events(a.campaign)), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
