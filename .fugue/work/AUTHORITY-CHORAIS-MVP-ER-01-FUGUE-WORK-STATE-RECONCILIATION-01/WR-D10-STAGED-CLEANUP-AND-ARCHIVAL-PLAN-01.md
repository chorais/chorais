# WR-D10 — Proposed Staged Cleanup and Archival Plan

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§13)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Status:** proposed **assessment waves only** — this plan authorises no execution. Every wave's execution requires the corresponding act from WR-D11.

## 1. Consolidated placement matrix (single matrix, per the Authority's preference)

| Population (top-level) | Class | Proposed action (§16 category) | Authorising act | Mapping required |
|---|---|---|---|---|
| 34 MVP commission dirs (WR-D3 §2, W-B/W-C) | W-B/W-C | **PRESERVE IN HISTORY** (archive with reference mapping; working copies may be retired only after authoritative preservation is verified) | D-ACT-1 | Yes — additive mapping |
| `adr-candidates/` | W-D | **RETAIN IN WORK / FOLLOW SPECIALISED LIFECYCLE** | none — no act needed to retain | No move proposed |
| CAND-0162 evidence dirs (2) | W-D/W-C | **PRESERVE IN HISTORY** via ADR-lifecycle-compatible mapping | D-ACT-1 (with ADR-reference rider) | Yes |
| ECOS-J documentation concern dir | W-D | **PRESERVE IN HISTORY** via FCQR-compatible mapping | D-ACT-1 (with FCQR-reference rider) | Yes |
| MVP residual register commission dir | W-G | **PRESERVE IN HISTORY** (authoritative register stays in state) | D-ACT-1 | Yes |
| `WS3-COMMISSIONING-INPUTS/`, destination-assessment dir | W-G | **ARCHIVE WITH REFERENCE MAPPING** | D-ACT-1 | Yes |
| `REGISTRY-ARCHITECTURE/` (49 files) | W-E | **TRANSFER TO EXISTING OWNER** (closed programme's records) | D-ACT-2 | Yes — 195 citations |
| `adr-extraction/`, `tranche-candidates/ECOS-F-15/16/`, `semantic-matrix-capture.txt` | W-E/W-F | **TRANSFER TO EXISTING OWNER** (ECOS) | D-ACT-2 | Yes |
| `tranche-candidates/ECOS-F-17/` | W-A/W-E | **RETAIN IN WORK** — active ECOS material; ECOS owner governs final disposition | none by this programme | n/a |
| `DEMO-AL-MINI-1` candidate | W-E/W-I | **HOLD FOR CLARIFICATION** (owner confirmation) | D-ACT-2 rider | n/a |
| `__pycache__/` ×2, `.DS_Store` | W-H | **RETIRE SUBJECT TO AUTHORITY** | D-ACT-3 | n/a |
| `tmp-wsb5-preserve/` | W-H | **RETIRE SUBJECT TO AUTHORITY** (ECOS notified) | D-ACT-3 | single-citation mapping |
| `README.md`, `.fugue/work.txt` | W-C | **RETAIN** | none | n/a |

## 2. Staged assessment waves (§13)

| Wave | Population | Key assessment outputs | Gating act |
|---|---|---|---|
| 1 — Closed MVP workstreams | WS-1, WS-3, WS-4 dirs (19 dirs) | Evidence-corpus preservation; citation mapping | D-ACT-1 |
| 2 — Completed corrective commissions | RC-FCP-1, C-7a, XM8 populations, fixture corpora, standing-pauses, CAND-0162, register-commission, ECOS-J-concern dirs (15 dirs) | Same as Wave 1 + XM8/ADR/FCQR riders | D-ACT-1 |
| 3 — ADR and future-concern reconciliation | `adr-candidates/` + CAND-0162 + ECOS-J concern dirs | Lifecycle reconciliation (WR-D6); ADR surface untouched | D-ACT-1 riders |
| 4 — Cross-programme material | REGISTRY-ARCHITECTURE, adr-extraction, tranche-candidates (15/16), semantic corpus, DEMO candidate | Owner-governance transfer with mapping | D-ACT-2 |
| 5 — Reproducibility & temporary material | W-H candidates + retention confirmation of the reproducibility spine | Retirement checklist; retention verification | D-ACT-3 |

Sequencing principle: **Wave 3's reconciliation is complete as assessment** (WR-D6); Waves 1–2 may be consolidated into a single execution order under D-ACT-1; Wave 4 must not begin until owner approvals are recorded; Wave 5 is independent and smallest.

## 3. Execution-safety rails (for any future executing act)

1. Every execution wave begins by re-verifying WR-D2 digests (WR-18 repeatability).
2. No wave deletes before its destination preservation is verified (Commission §7 principle).
3. Mapping files are additive and attributable; no historical document is rewritten (Commission §12).
4. ECOS-F-17 material is excluded from every wave's actionable set while ECOS-F:17 is live.
5. Each wave produces an execution record analogous to the XM8 re-freeze record (pre/post digests, mapping, deviations).
