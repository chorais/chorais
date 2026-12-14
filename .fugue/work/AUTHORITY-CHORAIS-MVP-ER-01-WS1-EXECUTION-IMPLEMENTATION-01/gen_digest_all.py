#!/usr/bin/env python3
"""Regenerate WS1-PHASE5-DELIVERABLES-DIGEST-ALL-01.md — concatenate all WS-1
deliverable records with a fresh per-file SHA-256 manifest."""
import hashlib
from pathlib import Path

WORK = Path(__file__).resolve().parent
OUT = WORK / "WS1-PHASE5-DELIVERABLES-DIGEST-ALL-01.md"

ORDER = [
    "COMMISSION.md",
    "WS1-OPENING-VERIFICATION-01.md",
    "WS1-SCOPE-CONSISTENCY-RECORD-01.md",
    "WS1-FREEZE-DIGEST-LEDGER.md",
    "WS1-PHASE2-RECORD.md",
    "WS1-I11-LOADER-DISPOSITION-REPORT.md",
    "WS1-PHASE3-BRIDGE-RECORD.md",
    "WS1-6A-TOOL-ANCHOR-RECORD-01.md",
    "WS1-I13-FIXTURE-REWRITE-RECORD-01.md",
    "WS1-PHASE4-RECORD.md",
    "WS1-PHASE5-RECORD.md",
    "WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md",
    "WS1-RESIDUAL-CONCERNS-REGISTER.md",
    "WS1-X710-REBASELINE-RECORD-01.md",
    "WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md",
    "WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01.md",
    "WS1-CLOSURE-ASSESSMENT-RECORD-01.md",
    "WS1-XM8-REFREEZE-EXECUTION-RECORD-01.md",
    "WS1-X710-REBASELINE-EXECUTION-RECORD-01.md",
    "WS1-X710-REPIN-EXECUTION-RECORD-01.md",
    "WS1-CLOSURE-RECORD-01.md",
]

def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

rows = []
for i, name in enumerate(ORDER, 1):
    p = WORK / name
    if not p.exists():
        raise SystemExit(f"missing source: {name}")
    rows.append(f"| {i} | `{name}` | `{sha256(p)}` |")

header = """# WS1-PHASE5-DELIVERABLES-DIGEST-ALL-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-VALIDATION-COMMISSION-01; follow-on commissions AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01, AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-REFREEZE-ASSESSMENT-01, AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-ASSESSMENT-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority: figurativelycthulhu · Executor: Zed
Classification: concatenated compilation of all WS-1 deliverable records — convenience artefact; the individual source files remain authoritative
Date: 2026-12-13 (regeneration; supersedes the 2026-12-12 compilation) · Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f`

This file concatenates, unmodified and in full, every deliverable record filed under `AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/`. The per-file SHA-256 manifest below permits verification that the compilation carries the exact authoritative sources; each section is delimited by its source path. Regenerated after execution of the issued closing acts AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-CONSOLIDATED-REFREEZE-01, AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01 and AUTHORITY-CHORAIS-MVP-ER-01-X710-REPIN-01, with the RC-P5-1 closure and M-1 dispositions recorded, and after WS-1 ACCEPTANCE AND CLOSURE by AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-DISPOSITION-01 (entry 21, the recording-direction completion record). Entries 14–17 are the follow-on-commission records; entries 18–20 are the issued-act execution records.

## Source-file manifest (SHA-256)

| # | Source file | SHA-256 |
|---|---|---|
"""

parts = [header + "\n".join(rows) + "\n\n---\n"]
for name in ORDER:
    body = (WORK / name).read_text()
    parts.append(f"\n# ══ BEGIN SOURCE: {name} ══\n\n{body}\n\n# ══ END SOURCE: {name} ══\n\n---\n")

OUT.write_text("".join(parts))
print(f"wrote {OUT.name}: {len(ORDER)} sources, {OUT.stat().st_size} bytes")
