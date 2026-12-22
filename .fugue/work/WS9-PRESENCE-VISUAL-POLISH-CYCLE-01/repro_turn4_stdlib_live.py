"""Live reproduction of ws6d_cluster_cce_live_stdlib.chord (v2 — real RuntimeResult fields)."""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from chord.bootstrap.run_chord import run_chord_file  # noqa: E402

QUERY = "Is Democracy more preferred over technocracy?"
FIXTURE = REPO / "tests/fixtures/cluster/ws6d_cluster_cce_live_stdlib.chord"
OUT = Path(__file__).resolve().parent / "turn4-stdlib-live-output.json"

result = run_chord_file(str(FIXTURE), query=QUERY)

payload = {
    "status": result.status,
    "final_stage_id": result.final_stage_id,
    "termination_reason": result.termination_reason,
    "canonical_errors": [
        {"code": getattr(e, "code", None), "message": getattr(e, "message", None)}
        for e in (result.canonical_errors or [])
    ],
    "accumulated_outputs": json.loads(
        json.dumps(result.accumulated_outputs, default=lambda o: getattr(o, "__dict__", str(o)), sort_keys=True)
    ),
}
OUT.write_text(json.dumps(payload, indent=2, sort_keys=True, default=str), encoding="utf-8")
print(f"full dump -> {OUT}")

print("status:", result.status, "| final stage:", result.final_stage_id, "| termination:", result.termination_reason)
for e in payload["canonical_errors"]:
    print("CANONICAL ERROR:", e)

acc = result.accumulated_outputs or {}
print("top-level keys:", sorted(acc.keys()))
stage = acc.get("stage_Deliberate")
if isinstance(stage, dict):
    co = stage.get("collective_outcome")
    print("\n=== collective_outcome ===")
    print(json.dumps(co, indent=2, sort_keys=True, default=str)[:5000])
    members = stage.get("members")
    if isinstance(members, dict):
        print("\n=== members ===")
        for name, m in members.items():
            md = m if isinstance(m, dict) else {}
            print(f"--- {name}: status={md.get('status')}")
            print(json.dumps(md.get("outputs"), indent=2, sort_keys=True, default=str)[:2000])
join = acc.get("__ws3b_join_results__")
if isinstance(join, dict):
    print("\n=== join_results ===")
    for jname, j in join.items():
        if isinstance(j, dict):
            sel = j.get("selected") or {}
            print(f"--- {jname}: decision_kind={j.get('decision_kind')}")
            print(json.dumps(sel, indent=2, sort_keys=True, default=str)[:2500])
