#!/usr/bin/env python3
"""Regenerate WSG-OSSDRA01-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "OSSD-RA-D1-REANALYSIS-SCOPE-AND-REVIEW.md",
    "OSSD-RA-D2-CROSS-RUNTIME-INTEGRATION-ANALYSIS.md",
    "OSSD-RA-D3-RM-F-DUAL-LAYER-ASSESSMENT.md",
    "OSSD-RA-D4-DOORWAY-ANALYSIS.md",
    "OSSD-RA-D5-TRUST-INTERFACE-ASSESSMENT.md",
    "OSSD-RA-D6-RETROFIT-RISK-AND-REQUIRED-DETERMINATIONS.md",
]

HEADER = (
    "# WSG-OSSDRA01 - OSSD-01 Reanalysis: Cross-Runtime Integration, Trust Entry Points and Service Boundary Reconsideration - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 (Reanalysis, with binding Addendum: Dual-Layer Runtime Exposure, Cross-Runtime Integration and Deferred Trust Hardening)\n"
    "Byte-faithful concatenation of OSSD-RA-D1..OSSD-RA-D6. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-OSSDRA01-ALL_DELIVERABLES.md"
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
