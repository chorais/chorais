#!/usr/bin/env python3
"""Regenerate WSG-P3REAL01-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "P3-D1-REGISTRYHUB-SURFACE-ASSESSMENT.md",
    "P3-D2-PATHFINDER-SURFACE-ASSESSMENT.md",
    "P3-D3-SYNTHESIS-SURFACE-ASSESSMENT.md",
    "P3-D4-SYNAPTIC-SURFACE-ASSESSMENT.md",
    "P3-D5-TENSION-SURFACE-ASSESSMENT.md",
    "P3-D6-CLI-SDK-PARITY-REVIEW.md",
    "P3-D7-SURFACE-CONSISTENCY-MATRIX.md",
    "P3-D8-GAP-CLOSURE-REALISATION-REPORT.md",
    "P3-D9-EVIDENCE-CORPUS.md",
    "P3-D10-ACCEPTANCE-REPORT.md",
]

HEADER = (
    "# WSG-P3REAL01 - P3 Operator Surface Completion Programme - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01\n"
    "Byte-faithful concatenation of P3-D1..P3-D10. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-P3REAL01-ALL_DELIVERABLES.md"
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
