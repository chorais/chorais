#!/usr/bin/env python3
"""Regenerate WSG-IR01-ALL_DELIVERABLES.md as a byte-faithful aggregate."""
import hashlib
import sys

BASE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust"
FILES = [
    "IR-D1-PRESERVATION-CATALOGUE-REALISATION.md",
    "IR-D2-TRIGGER-ENGINE-REALISATION.md",
    "IR-D3-ARCHIVAL-POLICY-REALISATION.md",
    "IR-D4-REHYDRATION-REALISATION.md",
    "IR-D5-HISTORICAL-RECONSTRUCTION-REALISATION.md",
    "IR-D6-REPLAY-PRESERVATION-REALISATION.md",
    "IR-D7-CURRENT-VS-HISTORICAL-TRUTH-VERIFICATION.md",
    "IR-D8-DISTRIBUTED-REGISTRY-READINESS-EVIDENCE.md",
    "IR-D9-SECURITY-INTEGRATION-READINESS.md",
    "IR-D10-ACCEPTANCE-REPORT.md",
    "IR-D11-EVIDENCE-CORPUS.md",
]

HEADER = (
    "# WSG-IR01 - Iceberg Preservation Stewardship Realisation - All Deliverables (Aggregate)\n"
    "\n"
    "Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 (+ Addendum A1)\n"
    "Byte-faithful concatenation of IR-D1..IR-D11. Verification hash recorded in session-log, not here.\n"
    "\n"
    "---\n"
    "\n"
)

bodies = []
for name in FILES:
    with open(f"{BASE}/{name}", "rb") as f:
        bodies.append(f.read().decode("utf-8"))

aggregate = HEADER + "\n".join(bodies)
out = f"{BASE}/WSG-IR01-ALL_DELIVERABLES.md"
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
