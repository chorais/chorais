#!/usr/bin/env python3
"""Regenerate WSG-IPD01-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "IPD-D1-PRESERVATION-TAXONOMY.md",
    "IPD-D2-ARCHIVAL-TRIGGER-ASSESSMENT.md",
    "IPD-D3-ARCHIVAL-POLICY-MODEL.md",
    "IPD-D4-REHYDRATION-MODEL.md",
    "IPD-D5-HISTORICAL-RECONSTRUCTION-MODEL.md",
    "IPD-D6-CURRENT-VS-HISTORICAL-TRUTH-ASSESSMENT.md",
    "IPD-D7-REPLAY-PRESERVATION-ASSESSMENT.md",
    "IPD-D8-PRESERVATION-SCOPE-MATRIX.md",
    "IPD-D9-DISTRIBUTED-REGISTRY-PRESERVATION-REQUIREMENTS.md",
    "IPD-D10-ICEBERG-SECURITY-WS-S-REQUIREMENTS.md",
    "IPD-D11-IMPLEMENTATION-READINESS-ASSESSMENT.md",
]

HEADER = (
    "# WSG-IPD01 - Iceberg Preservation Stewardship Design, Retention and Rehydration Assessment - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01\n"
    "Byte-faithful concatenation of IPD-D1..IPD-D11. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-IPD01-ALL_DELIVERABLES.md"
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
