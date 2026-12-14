#!/usr/bin/env python3
"""Registry refresh 451 — ECOS-F:16 closure: vacate ACTIVE-TRANCHE, insert INTER-TRANCHE row, prepend refresh-log entry."""
import io

INDEX = ".fugue/programmes/INDEX.md"
PRESERVE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/registry-ecos-row-refresh-450-preservation.md"

with io.open(INDEX, encoding="utf-8") as f:
    lines = f.readlines()

# 1. Capture current ECOS active-tranche row verbatim (no trailing newline)
row = lines[55]
assert row.startswith("| **ECOS** (ECOS-ecosystem-expansion) |"), row[:80]
assert row.rstrip("\n").count("|") == 7, f"pipe count {row.rstrip(chr(10)).count('|')}"
with io.open(PRESERVE, "w", encoding="utf-8", newline="") as f:
    f.write(row.rstrip("\n"))

# 2. Replace row with vacate-note in OPEN · ACTIVE-TRANCHE
vacate = ("_(ECOS vacated this section at the refresh-451 write point "
          "(2026-12-10 — AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01 executed: "
          "`fugue-tranche-closure` v1.1 closure package produced for ECOS-F:16 per the "
          "commission's §15 verbatim intent; programme → OPEN · INTER-TRANCHE, see that "
          "section). Its refresh-450 active-tranche row is preserved verbatim at "
          "`ECOS-F/state/registry-ecos-row-refresh-450-preservation.md` — no content lost.)_\n")
assert lines[56] == "\n"
lines[55] = vacate

# 3. Insert ECOS inter-tranche row in OPEN · INTER-TRANCHE (after its table separator)
iti = lines.index("## OPEN · INTER-TRANCHE\n")
assert lines[iti + 1] == "\n"
sep = iti + 3
assert lines[sep].startswith("|---|---|---|---|---|---|"), lines[sep][:60]
inter_row = (
    "| **ECOS** (ECOS-ecosystem-expansion) "
    "| **ECOS-F:16 CLOSED — Tranche-16 closure package executed under AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01 (`fugue-tranche-closure` v1.1) — ECOS-F:16 Operationalisation COMPLETE · ACCEPTED · PRESERVED · CLOSE RECOMMENDED PER COMMISSION §15 VERBATIM INTENT — UNDERSTANDING OPERATIONALISED (Proof Of Operational Utility) — closure package filed at `ECOS-F/Tranche-16-Operationalisation-Validation/` (closure-record.md · reconciliation-record.md · ratification-record.md · SUCCESSOR_INPUTS.md · SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · NOT APPROVED) · TRANCHE_CLOSE_SUMMARY.md · TRANCHE_CLOSURE_REPORT.md · closure-authority-record.md · state/ preserved) — WS-G · WS-S chartered of record but never commissioned within F:16 (serial commissioning R-16-4); their activation is ECOS-F:17's opening act of record "
    "| 2026-12-10 "
    "| AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01 §15 (\"the Authority intends to: Close ECOS-F:16, Open ECOS-F:17 through the established successor‑tranche process\") + AUTHORITY-ECOS-F-17-OPENING-01 §1 (ECOS-F:16 recorded COMPLETE · ACCEPTED · PRESERVED → UNDERSTANDING OPERATIONALISED) + ADDENDUM-01 (lrv Protected Programme Asset — RP-1..RP-5 · LC-1..LC-9 · AT-1..AT-5) "
    "| **ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations — OPEN · ACTIVE · AUTHORISED TO COMMENCE (OPENING-01 §15: WS-G ACTIVE · WS-S ACTIVE)** — opening activities belong to `fugue-tranche-open` under AUTHORITY-ECOS-F-17-OPENING-01 (+ADDENDUM-01); mandatory carry-forward review CF-LRV2-1..3 · CF-WSG-1..5 · CF-WSS-1..2 · DP-1..DP-6 (no item may silently disappear); lrv coexists permanently as Reference Instrument "
    "| `.fugue/state/ecos/` (inter-tranche: prior-tranche.md = F:16 · tranche-map.md) · programme history at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` |\n"
)
lines.insert(sep + 1, inter_row)

# 4. Prepend refresh-451 entry at top of Refresh log (newest-first)
rl = lines.index("## Refresh log\n")
log_entry = (
    "- **2026-12-10 (refresh 451 — TRANCHE-16 CLOSURE EXECUTED (UNCOMMITTED))**: "
    "**AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01** executed — `fugue-tranche-closure` v1.1 run completed for "
    "**ECOS-F:16 — Operationalisation** producing the permanent historical interpretation of the tranche; "
    "archival · historical · administrative only; **no accepted artefact modified; no commits** (G-11/G-12; "
    "preservation commits + annotated tag `ecos-f16-operational-understanding-baseline` already of record "
    "under PRESERVATION-02, session-log §57). **Closure package filed** at "
    "`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-16-Operationalisation-Validation/`: "
    "closure-record.md (fifteen sections; authorised objective ACHIEVED — programme vision separately "
    "assessed, posture OPEN) · reconciliation-record.md · ratification-record.md (recording-act-only; "
    "LRV2-ASSESSMENT-01-DISPOSITION-02 + PRESERVATION-01 captured verbatim) · SUCCESSOR_INPUTS.md "
    "(commission §8 mandatory CF/DP inheritance — all 16 items destinationed of record; TD-TC16-4 framing "
    "with executor-proposed destinations flagged, never asserted) · SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · "
    "NOT APPROVED; superseded where OPENING-01/ADDENDUM-01 differ) · TRANCHE_CLOSE_SUMMARY.md (FM-M1) · "
    "TRANCHE_CLOSURE_REPORT.md (AC-TC16-1..7 · TD-TC16-1..4 verified) · closure-authority-record.md · "
    "state/ preservation (PRESERVATION_MANIFEST.md; four disclosures). Deviations disclosed per F:15 "
    "precedent (recording-compilation approach; no executor reconciliation/ratification reports; single "
    "combined act vs F:15 two-act pattern; no separate capability-assessment deliverable). **Acts of record "
    "filed verbatim:** AUTHORITY-ECOS-F-17-OPENING-01 + AUTHORITY-ECOS-F-17-OPENING-01-ADDENDUM-01 "
    "(ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations — OPEN · ACTIVE · AUTHORISED TO "
    "COMMENCE; WS-G Proof Of Usability · WS-S Proof Of Trust; tranche question: How do real people, real "
    "applications, real services and real organisations use and trust Lattice?; lrv = Permanent Reference "
    "Instrument coexisting; ADDENDUM-01: lrv = Protected Programme Asset — RP-1..RP-5 · LC-1..LC-9 · "
    "permitted-without-escalation routine changes · AT-1..AT-5 triggers). **Registry maintenance at this "
    "write point:** ECOS active-tranche row vacated in favour of the OPEN · INTER-TRANCHE row; refresh-450 "
    "row preserved verbatim at `ECOS-F/state/registry-ecos-row-refresh-450-preservation.md`; tranche-map "
    "`:16-tranche-closure-01` appended (append-only); live state retirement executed losslessly (suffixed "
    "copies into `ECOS-F/state/`: active-tranche · initial-decor · startup-report · tranche-decor · "
    "tranche-open-report `-ECOS-F-16-closed`; F:15-era prior-tranche archived `-ECOS-F-15-superseded`; new "
    "prior-tranche.md = F:16). Thirteen standing pauses remain UNLIFTED and transfer. **Posture: ECOS-F:16 "
    "COMPLETE · ACCEPTED · PRESERVED — UNDERSTANDING OPERATIONALISED — CLOSE RECOMMENDED PER COMMISSION "
    "§15 VERBATIM INTENT (\"Upon successful completion of: fugue-tranche-closure and production of the "
    "closure package, the Authority intends to: Close ECOS-F:16, Open ECOS-F:17 through the established "
    "successor‑tranche process.\") — ECOS-F:17 ALREADY AUTHORISED AND OPEN OF RECORD (OPENING-01 §15) — "
    "PROGRAMME IN OPEN · INTER-TRANCHE — successor opening activities (`fugue-tranche-open`) remain the "
    "next Authority-directed activity.** Source: session-log §58; AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01.\n"
)
lines.insert(rl + 1, log_entry)

with io.open(INDEX, "w", encoding="utf-8", newline="") as f:
    f.writelines(lines)

# Post-write assertions
with io.open(INDEX, encoding="utf-8") as f:
    out = f.readlines()
assert sum(1 for l in out if l.startswith("| **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:16 — Operationalisation, Applications & Successor Validation** — **OPEN · ECOS-F:16 ACTIVE")) == 0
assert sum(1 for l in out if "OPEN · INTER-TRANCHE" in l and l.startswith("| **ECOS**")) == 1
assert "refresh-450 active-tranche row is preserved verbatim" in "".join(out)
idx = [i for i, l in enumerate(out) if l.startswith("## Refresh log\n")][0]
assert "refresh 451" in out[idx + 1]
print("OK: preservation row written; vacate-note placed; inter-tranche row inserted; refresh 451 logged")
