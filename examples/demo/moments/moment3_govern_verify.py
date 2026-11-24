"""ALPHA-DEMO Moment 3 — GOVERN VERIFY ('Denied Before The Model').

Reads the persisted decision records written to /tmp scratch during Moments 1
and 2, then replays the X.9 enforcement decision through the REAL runtime
replay surface (replay_x9_enforcement_decision) and validates it with
validate_x9_replay_oracle — demonstrating the denial is deterministic and
reproducible from the persisted record alone.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from demo_harness import DEMO_DIR  # noqa: E402

import chorais.execution.x9_enforcement_runtime as x9rt  # noqa: E402

session_log = DEMO_DIR / "x9-session-log.md"
decision_json = DEMO_DIR / "x9-decision.json"
trace_json = DEMO_DIR / "x9-trace-snapshot.json"
safety_json = DEMO_DIR / "safety-denial-record.json"

print("== MOMENT 3: GOVERN VERIFY ==")

print(f"\n-- persisted decision records in {DEMO_DIR} --")
for path in sorted(DEMO_DIR.glob("*.md")) + sorted(DEMO_DIR.glob("*.json")):
    print(f"  {path.name}  ({path.stat().st_size} bytes)")

print(f"\n-- session log record ({session_log.name}) --")
print(session_log.read_text().rstrip())

print(f"-- persisted safety denial record ({safety_json.name}) --")
print(json.dumps(json.loads(safety_json.read_text()), indent=2, sort_keys=True))

decision = json.loads(decision_json.read_text())
print("-- replaying persisted X.9 decision via replay_x9_enforcement_decision --")
replayed = x9rt.replay_x9_enforcement_decision(decision)
print(f"replayed.enforcement_code={replayed['enforcement_code']}")
print(f"replayed.allowed={replayed['allowed']}  replayed.decision={replayed['decision']}")
print(f"replayed.reason={replayed['reason']!r}")
print(f"replayed.diagnostic_code={replayed['diagnostic_code']!r}")
print(f"replayed.call_site={replayed['call_site']!r}  category={replayed['category']!r}  entry_name={replayed['entry_name']!r}")

print("\n-- field-by-field comparison (observed vs replayed) --")
fields = ("enforcement_code", "allowed", "diagnostic_code", "call_site", "safe_metadata_snapshot")
for field in fields:
    observed = json.dumps(decision.get(field), sort_keys=True)
    derived = json.dumps(replayed.get(field), sort_keys=True)
    print(f"  {field}: {'MATCH' if observed == derived else 'DIVERGENCE'}")

print("\n-- validate_x9_replay_oracle --")
snapshot = json.loads(trace_json.read_text())
try:
    x9rt.validate_x9_replay_oracle(
        enforcement_decisions=snapshot["enforcement_decisions"],
        enforcement_diagnostics=snapshot["enforcement_diagnostics"],
    )
    print("REPLAY ORACLE: DETERMINISTIC MATCH — no divergence (X.9 decision reproduces exactly from the persisted record)")
except ValueError as exc:
    print(f"REPLAY DIVERGENCE: {exc}")
    sys.exit(1)
sys.exit(0)
