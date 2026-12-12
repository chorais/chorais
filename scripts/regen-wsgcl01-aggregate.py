#!/usr/bin/env python3
"""Regenerate WSG-CL01-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "WSG-C1-CAPABILITY-ACCEPTANCE-REGISTER.md",
    "WSG-C2-WORKSTREAM-EXIT-CRITERIA-MATRIX.md",
    "WSG-C3-OPERATOR-AND-SDK-ACCEPTANCE-REVIEW.md",
    "WSG-C4-REPLAY-AND-LINEAGE-PRESERVATION-REVIEW.md",
    "WSG-C5-GOVERNANCE-AND-BOUNDARY-COMPLIANCE-REVIEW.md",
    "WSG-C6-DP-ACCEPTANCE-RECONCILIATION.md",
    "WSG-C7-CARRY-FORWARD-AND-FUTURE-CONCERNS-REGISTER.md",
    "WSG-C8-DECOR-RECONCILIATION-REPORT.md",
    "WSG-C9-PRESERVATION-AND-COMMIT-POSTURE-ASSESSMENT.md",
    "WSG-C10-RESIDUAL-RISK-AND-NEGATIVE-CHECKS.md",
    "WSG-C11-FINAL-CLOSURE-RECOMMENDATION.md",
    "WSG-C12-CORRECTIVE-DIRECTION-VERIFICATION.md",
]

HEADER = (
    "# WSG-CL01 - WS-G Closure Assessment - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01\n"
    "Byte-faithful concatenation of WSG-C1..WSG-C12. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-CL01-ALL_DELIVERABLES.md"
with open(out, "wb") as f:
    f.write(aggregate.encode("utf-8"))

# Byte verification: every body must appear byte-for-byte in the aggregate.
with open(out, "rb") as f:
    written = f.read()
pos = len(HEADER.encode("utf-8"))
ok = True
for i, (name, body) in enumerate(zip(FILES, bodies)):
    b = body.encode("utf-8")
    idx = written.find(b, pos)
    if idx != pos:
        print(f"VERIFY FAIL: {name} not byte-faithful at position {pos} (found {idx})", file=sys.stderr)
        ok = False
    # join separator ('\n' between bodies) — last body runs to end of file
    pos = idx + len(b) + (1 if i < len(FILES) - 1 else 0)
if pos != len(written):
    print(f"VERIFY FAIL: aggregate length mismatch ({pos} != {len(written)})", file=sys.stderr)
    ok = False
if not ok:
    sys.exit(1)
print(f"OK: {len(FILES)} deliverables byte-verified in order")
print(f"aggregate bytes: {len(written)}")
print(f"sha256: {hashlib.sha256(written).hexdigest()}")
