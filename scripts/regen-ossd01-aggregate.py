#!/usr/bin/env python3
"""Regenerate WSG-OSSD01-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "OSSD-D1-RUNTIME-EXPOSURE-ANALYSIS.md",
    "OSSD-D2-SERVICE-BOUNDARY-ASSESSMENT.md",
    "OSSD-D3-CLIENT-INVENTORY.md",
    "OSSD-D4-P3-P5-CLASSIFICATION-MATRIX.md",
    "OSSD-D5-TRUST-DEPENDENCY-MATRIX.md",
    "OSSD-D6-SERVICE-CONTRACT-CATALOGUE.md",
    "OSSD-D7-NETWORK-RUNTIME-ASSESSMENT.md",
    "OSSD-D8-GOVERNANCE-TRUST-INTERACTION.md",
    "OSSD-D9-OPERATIONAL-READINESS-ASSESSMENT.md",
    "OSSD-D10-RECOMMENDED-REALISATION-STRATEGY.md",
    "OSSD-D11-RUNTIME-EXPOSURE-DECISION-MATRIX.md",
]

HEADER = (
    "# WSG-OSSD01 - Operator Surfaces, Service Boundaries and Runtime Exposure Assessment - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01\n"
    "Byte-faithful concatenation of OSSD-D1..OSSD-D11. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-OSSD01-ALL_DELIVERABLES.md"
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
