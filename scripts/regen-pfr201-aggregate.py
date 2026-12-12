#!/usr/bin/env python3
"""Regenerate WSG-PFR201-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "PFR2-D1-DISCOVERY-INFLUENCE-HYPOTHESIS.md",
    "PFR2-D2-EXPERIMENTAL-DESIGN.md",
    "PFR2-D3-ISOLATION-MATRIX.md",
    "PFR2-D4-DISCOVERY-DIFFERENTIAL-EVIDENCE.md",
    "PFR2-D5-UNDERSTANDING-DIFFERENTIAL-EVIDENCE.md",
    "PFR2-D6-REPLAY-ASSESSMENT.md",
    "PFR2-D7-ALTERNATIVE-EXPLANATIONS-REVIEW.md",
    "PFR2-D8-OPERATIONAL-DETERMINATION.md",
]

HEADER = (
    "# WSG-PFR201 - CF-PFR-2 Discovery Influence Investigation - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01\n"
    "Byte-faithful concatenation of PFR2-D1..PFR2-D8. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-PFR201-ALL_DELIVERABLES.md"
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
