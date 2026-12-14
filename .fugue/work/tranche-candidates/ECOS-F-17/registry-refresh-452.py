#!/usr/bin/env python3
"""Registry refresh 452 — ECOS-F:17 activation: insert ACTIVE-TRANCHE row, vacate INTER-TRANCHE row, prepend refresh-log entry.

Commission: AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01.
Derived-registry-view alignment only — no programme findings changed.
Preservation doctrine per refresh-451 precedent (registry-refresh-451.py).
"""
import io

INDEX = ".fugue/programmes/INDEX.md"
PRESERVE = ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/registry-ecos-row-refresh-451-preservation.md"
ROW_PREFIX = "| **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:16 CLOSED"

with io.open(INDEX, encoding="utf-8") as f:
    lines = f.readlines()

# --- 1. Locate and capture the pre-refresh ECOS inter-tranche row (verbatim, no trailing newline)
matches = [i for i, l in enumerate(lines) if l.startswith(ROW_PREFIX)]
assert len(matches) == 1, f"expected exactly one pre-refresh ECOS row, found {len(matches)}"
ri = matches[0]
row = lines[ri]
assert row.rstrip("\n").count("|") == 7, f"pipe count {row.rstrip(chr(10)).count('|')}"
with io.open(PRESERVE, "w", encoding="utf-8", newline="") as f:
    f.write(row.rstrip("\n"))

# --- 2. Replace inter-tranche row with refresh-452 vacate note (precedent wording)
vacate = (
    "_(ECOS vacated this section at the refresh-452 write point "
    "(2026-12-10 — AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01: ECOS-F:17 — Applications, "
    "Runtime Surfaces & Trust Foundations — OPEN · ACTIVE · AUTHORISED TO COMMENCE per "
    "AUTHORITY-ECOS-F-17-OPENING-01 §15; programme → OPEN · ACTIVE-TRANCHE, see that "
    "section). Its refresh-451 inter-tranche row is preserved verbatim at "
    "`ECOS-F/state/registry-ecos-row-refresh-451-preservation.md` — no content lost.)_\n"
)
lines[ri] = vacate

# --- 3. Insert ECOS active-tranche row in OPEN · ACTIVE-TRANCHE (immediately after separator)
ai = lines.index("## OPEN · ACTIVE-TRANCHE\n")
assert lines[ai + 1] == "\n"
sep = ai + 3
assert lines[sep].startswith("|---|"), lines[sep][:60]
active_row = (
    "| **ECOS** (ECOS-ecosystem-expansion) "
    "| **ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations — OPEN · ACTIVE · AUTHORISED TO COMMENCE (USABILITY & TRUST)** — lineage of record: Tranche-15 → LATTICE REALISED (Proof Of Existence) → Tranche-16 → UNDERSTANDING OPERATIONALISED (Proof Of Operational Utility) → **Tranche-17 → USABILITY & TRUST (Proof Of Usability · Proof Of Trust)**. **Workstreams ACTIVE (OPENING-01 §4/§15): T17-W1 WS-G — Applications & Runtime Surfaces — ACTIVE — Proof Of Usability** (owns Operational CLI · Developer CLI · Operator Tooling · Knowledge Import · Knowledge Export · Knowledge Query · Engram Operations · Administrative Surfaces · Governance Interfaces · Runtime APIs · User-Facing Applications); **T17-W2 WS-S — Security & Trust — ACTIVE — Proof Of Trust** (owns Trust Fabric · Identity · Authentication · Authorisation · RBAC · Service Trust · Secrets · Keys · Encryption · Federated Trust). Execution commissioned per workstream (R-17-4); first WS-G/WS-S charter/execution package must disposition CF-LRV2-1..3 (future-LRV2 scope) · CF-WSG-1..5 + DP-1..DP-6 (WS-G) · CF-WSS-1..2 + Observability Tooling + Deployment Model + X-8 + G16 (WS-S) — no item may silently disappear (R-17-6); lrv coexists permanently as Reference Instrument + Protected Programme Asset (RP-1..RP-5 · LC-1..LC-9 · AT-1..AT-5 — behavioural change only by explicit Authority act) "
    "| 2026-12-10 "
    "| AUTHORITY-ECOS-F-17-OPENING-01 §15 (\"ECOS-F:17 — OPEN · ACTIVE · AUTHORISED TO COMMENCE — with: WS-G ACTIVE, WS-S ACTIVE — under the governance boundaries already established by Tranche-15 and Tranche-16\") + AUTHORITY-ECOS-F-17-OPENING-01-ADDENDUM-01 (lrv Preservation, Authority Control & Clean-Room Runtime Protection) + AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01 (derived-registry-view alignment only — no programme findings changed) "
    "| TIER-1 charter: SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · NOT APPROVED; superseded where OPENING-01/ADDENDUM-01 differ); work units = WS-G / WS-S execution commissions (pending, R-17-4) "
    "| `.fugue/state/ecos/` (active-tranche.md = ECOS-F:17 · tranche-decor.md · tranche-open-report.md · tranche-map.md) · programme records at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust/` |\n"
)
assert active_row.count("|") == 7, f"active row pipe count {active_row.count('|')}"
lines.insert(sep + 1, active_row)

# --- 4. Prepend refresh-452 entry at top of Refresh log (newest-first)
rl = lines.index("## Refresh log\n")
log_entry = (
    "- **2026-12-10 (refresh 452 — ECOS-F:17 ACTIVATION REGISTRY REFRESH (UNCOMMITTED))**: "
    "**AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01** executed — alignment of the **derived registry "
    "view** with the accepted and already-recorded programme reality; **no programme findings "
    "changed; no accepted artefact modified; no commits** (G-11/G-12). ECOS row moved OPEN · "
    "INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE** reflecting the opening of **ECOS-F:17 — "
    "Applications, Runtime Surfaces & Trust Foundations** (`fugue-tranche-open` v1.9 executed "
    "2026-12-10 under AUTHORITY-ECOS-F-17-OPENING-01 + ADDENDUM-01; A1 none required · A2 §15 "
    "verbatim · A3 EP-11 resolved by A2; confidence 85 HIGH; thirteen standing pauses UNLIFTED). "
    "**Opening records filed** at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-"
    "Applications-Trust/`: session-log.md · DECOR.md (DECOR-ECOS.F-17; five sections per "
    "decor-model §3; routed CF/DP table) · TRANCHE_OPEN_SUMMARY.md (FM-M1); tranche-map "
    "`:17-opening-01` appended; results directory `tests/results/ECOS/ECOS-F/Tranche-17-"
    "Applications-Trust/` created. **Workstreams of record: T17-W1 WS-G — ACTIVE — Proof Of "
    "Usability; T17-W2 WS-S — ACTIVE — Proof Of Trust** (OPENING-01 §4/§15/§6/§7/§8/§9); "
    "execution items require per-workstream authority commissions (R-17-4); first WS-G/WS-S "
    "charter/execution package must disposition CF/DP items (R-17-6); lrv behavioural changes "
    "require explicit Authority acts (R-17-3; LC-1..LC-9; AT-1..AT-5). **Lineage preserved:** "
    "Tranche-15 → LATTICE REALISED → Tranche-16 → UNDERSTANDING OPERATIONALISED → Tranche-17 → "
    "USABILITY & TRUST. **Registry maintenance at this write point:** refresh-451 inter-tranche "
    "row preserved verbatim (single line, byte-identical) at "
    "`ECOS-F/state/registry-ecos-row-refresh-451-preservation.md` (RR-D1); refresh-451 vacate "
    "note in OPEN · ACTIVE-TRANCHE and all historical vacate notes preserved unmodified; "
    "refresh-451 log entry preserved unmodified (no historical refresh mutation). Assertions "
    "passed: exactly one live ECOS row in OPEN · ACTIVE-TRANCHE · exactly one OPEN · "
    "ACTIVE-TRANCHE ECOS entry · no pipe-count drift (7 pipes per row) · no registry row "
    "duplication in live sections · no preservation loss. **Posture: ECOS-F:17 OPEN · ACTIVE — "
    "Applications, Runtime Surfaces & Trust Foundations — USABILITY & TRUST — WS-G · WS-S "
    "ACTIVE — AUTHORISED TO COMMENCE.** Source: session-log §5/§6; "
    "AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01; tranche-open-report.md.\n"
)
lines.insert(rl + 1, log_entry)

with io.open(INDEX, "w", encoding="utf-8", newline="") as f:
    f.writelines(lines)

# --- 5. Post-write assertions (scoped to live sections; refresh log embeds historical rows)
with io.open(INDEX, encoding="utf-8") as f:
    out = f.readlines()

def section(start_marker, end_marker):
    a = out.index(start_marker)
    b = out.index(end_marker)
    return out[a:b]

active_sec = section("## OPEN · ACTIVE-TRANCHE\n", "## OPEN · INTER-TRANCHE\n")
inter_sec = section("## OPEN · INTER-TRANCHE\n", "## OPEN · DORMANT\n")

act = [l for l in active_sec if l.startswith("| **ECOS**")]
assert len(act) == 1, f"active-section ECOS rows: {len(act)}"
assert act[0].rstrip("\n").count("|") == 7, f"active row pipes {act[0].rstrip(chr(10)).count('|')}"
assert "ECOS-F:17" in act[0] and "Proof Of Usability" in act[0] and "Proof Of Trust" in act[0]
assert "LATTICE REALISED" in act[0] and "UNDERSTANDING OPERATIONALISED" in act[0] and "USABILITY & TRUST" in act[0]
assert act[0].rstrip("\n").endswith("Tranche-17-Applications-Trust/` |")

itc = [l for l in inter_sec if l.startswith("| **ECOS**")]
assert len(itc) == 0, f"inter-tranche ECOS rows remaining: {len(itc)}"
assert any("vacated this section at the refresh-452 write point" in l for l in inter_sec)
assert any("refresh-451 inter-tranche row is preserved verbatim" in l for l in inter_sec)

# No historical refresh mutation: refresh-451 vacate note + refresh-451 log entry intact
whole = "".join(out)
assert whole.count("_(ECOS vacated this section at the refresh-451 write point") == 1
idx451 = [i for i, l in enumerate(out) if "refresh 451 — TRANCHE-16 CLOSURE EXECUTED" in l]
assert len(idx451) == 1 and idx451[0] > 0
# refresh-451 entry text unchanged: verify a distinctive verbatim fragment survives
assert "LRV2-ASSESSMENT-01-DISPOSITION-02 + PRESERVATION-01 captured verbatim" in whole

rl2 = [i for i, l in enumerate(out) if l.startswith("## Refresh log\n")][0]
assert "refresh 452" in out[rl2 + 1]
assert "refresh 451" in out[rl2 + 2]  # newest-first ordering preserved

# No duplication: exactly one refresh-452 vacate note in the whole file
assert whole.count("vacated this section at the refresh-452 write point") == 1

print("OK: refresh-451 row preserved verbatim; active row inserted; inter-tranche vacated; refresh 452 logged; all assertions passed")
