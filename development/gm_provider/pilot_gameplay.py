"""Hosted pilot glue for the existing CC-011 turn contract.

The contract creates gameplay drafts. The gateway still validates, atomically
commits and publishes those drafts within the original action's fenced batch.
"""
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "campaigns/starwars_litrpg/ui/turn_contract.js"
GATEWAY_KINDS = frozenset({
    "substep_resolved", "reservation_held", "reservation_reconciled", "reservation_released",
    "mode_transition",
})


def contract(operation, context, payload):
    with tempfile.TemporaryDirectory(prefix="genesis-contract-") as directory:
        source = Path(directory) / "context.json"
        source.write_text(json.dumps(context), encoding="utf-8")
        result = subprocess.run(
            ["node", str(CONTRACT), "contract", operation, str(source), "-"],
            input=json.dumps(payload), capture_output=True, text=True, timeout=8,
        )
    if result.returncode:
        raise ValueError("The hosted turn contract did not accept this request")
    return json.loads(result.stdout)


def capabilities(campaign_id, state):
    context = state.get("turn_context")
    if context is None:
        return None
    return contract("manifest", context, {"fixture_id": campaign_id})


def preflight(state, declaration):
    """Dry-run the same public-context validator the GM sees at claim."""
    try:
        verdict = contract("validate_reserve", state["turn_context"], {"declaration": declaration})
    except subprocess.TimeoutExpired:
        raise ValueError("The hosted turn contract timed out") from None
    return {**verdict["preflight"], "projected_cost": verdict["used"]}


def substep_events(row, state, groups, step_order):
    if not isinstance(groups, list) or len(groups) > 12:
        raise ValueError("substeps must be an ordered list of at most 12 groups")
    previous = -1
    adjudications = []
    for group in groups:
        if not isinstance(group, dict) or set(group) != {"step_id", "substeps"}:
            raise ValueError("Each substep group needs a declared step_id and its substeps")
        step_id = group["step_id"]
        if step_id not in step_order or step_order.index(step_id) <= previous:
            raise ValueError("Substep groups must cite distinct declared steps in declaration order")
        previous = step_order.index(step_id)
        entries = group["substeps"]
        if not isinstance(entries, list) or not 1 <= len(entries) <= 16:
            raise ValueError("Each group needs one to sixteen substeps")
        for entry in entries:
            if (not isinstance(entry, dict) or set(entry) - {"text", "status", "reason"}
                    or not isinstance(entry.get("text"), str) or len(entry["text"]) > 1000
                    or not isinstance(entry.get("status"), str)
                    or ("reason" in entry and entry["reason"] is not None
                        and (not isinstance(entry["reason"], str) or len(entry["reason"]) > 1000))):
                raise ValueError("Substeps accept only bounded player-visible text, status and reason")
        adjudications.append({
            "action_id": row["action_id"], "actor": row["actor"],
            "step_id": step_id, "substeps": entries,
        })
    if sum(len(group["substeps"]) for group in adjudications) > 24 or len(
        json.dumps(adjudications, ensure_ascii=False).encode("utf-8")
    ) > 6000:
        raise ValueError("Compound evidence exceeds the public projection limit")
    responses = contract("substep_groups", state["turn_context"], adjudications)
    if any(not response["ok"] for response in responses):
        raise ValueError("Substep text and status must satisfy the turn contract")
    return [
        dict(event, visibility="player", summary=event["details"]["text"])
        for response in responses for event in response["events"]
    ]
